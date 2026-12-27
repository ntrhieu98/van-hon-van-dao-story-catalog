#!/usr/bin/env python3
"""Hands open issues of the game repo to a coding agent, one at a time.

An Orca automation runs "due" as its precheck: exit 0 starts an agent in a new worktree of the game.
  due        is there an issue to work on, and is no earlier run still going?
  next       print the chosen issue and the rules (docs/agents/issue-bot.md)
  skip N     leave issue N alone for a day, for example because its blocker is still open
  status     what happens to each open issue, and why
"""
import importlib.util, json, os, re, sys, time
from datetime import datetime
from pathlib import Path

os.environ['PATH'] += ':/opt/homebrew/bin:/usr/local/bin'  # Orca starts prechecks with a short PATH
spec = importlib.util.spec_from_file_location('handoff_bot', Path(__file__).with_name('handoff-bot.py'))
base = importlib.util.module_from_spec(spec)
sys.dont_write_bytecode = True
spec.loader.exec_module(base)

REPO = 'giathanh/van-hon-van-dao'
GAME = Path(os.environ.get('GAME_DIR') or base.ROOT.parent / 'van-hon-van-dao')
STATE = base.ROOT / '.git' / 'issue-bot.json'
MARK = '<!-- issue-bot -->'  # ends every comment of the bot: a person answers before it looks again
# The repo is public and an agent runs what it reads: only text by people who can push there counts.
TRUSTED = {'OWNER', 'MEMBER', 'COLLABORATOR'}
LABELS = {'agent-approved', 'wontfix', 'duplicate', 'invalid', 'question'}  # agent-approved starts the owner's own agent
TRIES = 2
OPEN = 3      # pull requests of the bot waiting for a person
PAUSE = 600   # seconds a new run may take to show up as working
CLAUDE = 85   # percent of a Claude limit: the handoff bot needs the rest
DAY = 86400
BLOCKER = re.compile(r'(?<![\w/])([\w.-]+/[\w.-]+)?#(\d+)\b')


def gh(*arguments):
    return json.loads(base.run('gh', *arguments))


def stamp(text):
    return datetime.strptime(text, '%Y-%m-%dT%H:%M:%SZ').timestamp() - time.timezone


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {'now': None, 'last': 0, 'tries': {}, 'skip': {}}


def save(state):
    STATE.write_text(json.dumps(state))


def comments(issue):
    if not issue['comments']:
        return []
    found = gh('api', f"repos/{REPO}/issues/{issue['number']}/comments?per_page=100")
    return [c for c in found if c['author_association'] in TRUSTED]


def blocker(issue):
    """The first issue named under "Bị chặn bởi" that is still open, in this repo or another one. A "Liên quan" line only points."""
    part = re.search(r'^#+ *Bị chặn bởi(.*?)(?=^#|^\W*Liên quan|\Z)', issue['body'] or '', re.M | re.S)
    for repo, number in BLOCKER.findall(part[1] if part else ''):
        if gh('api', f'repos/{repo or REPO}/issues/{number}')['state'] == 'open':
            return f'{repo}#{number}'
    return None


def refusal(issue, talk, pulls, state):
    """Why this issue is not for the bot now, or None."""
    number = str(issue['number'])
    if issue['author_association'] not in TRUSTED:
        return 'written by someone without write access'
    labels = LABELS & {l['name'] for l in issue['labels']}
    if labels:
        return 'label ' + ', '.join(labels)
    if (issue.get('issue_dependencies_summary') or {}).get('blocked_by'):
        return 'blocked by an open issue'
    waits = blocker(issue)
    if waits:
        return f'blocked by {waits}'
    mine = [stamp(c['created_at']) for c in talk if MARK in c['body']]
    answered = max([stamp(c['created_at']) for c in talk if MARK not in c['body']], default=0)
    if mine and max(mine) > answered:
        return 'the bot asked, waiting for an answer'
    for pull in pulls:
        linked = [i['number'] for i in pull['closingIssuesReferences']]
        ours = f'issue-{number}-' in pull['headRefName']
        if pull['state'] == 'OPEN' and (ours or issue['number'] in linked):
            return f"pull request #{pull['number']} is open"
        if pull['state'] == 'CLOSED' and ours and stamp(pull['closedAt']) > answered:
            return f"pull request #{pull['number']} was turned down"
    if time.time() - state['skip'].get(number, 0) < DAY:
        return 'skipped for a day'
    tries, last = state['tries'].get(number, [0, 0])
    if tries >= TRIES and last > answered:
        return f'{tries} runs without a result'
    return None


def look(state):
    """[(issue, comments, refusal)]: label "priority" first, then bugs, then the newest."""
    issues = [i for i in gh('api', f'repos/{REPO}/issues?state=open&per_page=100') if 'pull_request' not in i]
    pulls = gh('pr', 'list', '-R', REPO, '--state', 'all', '--limit', '200', '--json',
               'number,state,headRefName,closedAt,closingIssuesReferences')
    def rank(issue):
        labels = {l['name'] for l in issue['labels']}
        return 'priority' not in labels, 'bug' not in labels, -issue['number']
    issues.sort(key=rank)
    rows = []
    for issue in issues:
        talk = comments(issue)
        rows.append((issue, talk, refusal(issue, talk, pulls, state)))
    waiting = [p for p in pulls if p['state'] == 'OPEN' and p['headRefName'].startswith('claude/issue-')]
    return rows, len(waiting)


def running():
    """Agents in worktrees of the game, not in the checkout a person uses."""
    repos = [r['id'] for r in base.orca('repo', 'list')['repos'] if Path(r['path']) == GAME]
    return [a for a in base.orca('agent', 'list')['agents'] if a['state'] != 'done'
            and a['worktreeId'].split('::')[0] in repos and a['worktreeId'].split('::')[1] != str(GAME)]


def claude_used():
    limits = base.orca('account', 'list')['rateLimits'].get('claude') or {}
    if limits.get('status') != 'ok':
        return 0
    return max((w['usedPercent'] for w in (limits.get('session'), limits.get('weekly'))
                if w and (w['resetsAt'] or 0) / 1000 > time.time()), default=0)


def due():
    state = load()
    if time.time() - state['last'] < PAUSE:
        return 'a run was started moments ago'
    if running():
        return 'an earlier run is still working'
    if claude_used() >= CLAUDE:
        return 'the Claude limit is nearly used up'
    rows, waiting = look(state)
    if waiting >= OPEN:
        return f'{waiting} pull requests wait for a person'
    ready = [(i, talk) for i, talk, no in rows if not no]
    if not ready:
        return 'no issue to work on'
    number = str(ready[0][0]['number'])
    answered = max([stamp(c['created_at']) for c in ready[0][1] if MARK not in c['body']], default=0)
    tries, last = state['tries'].get(number, [0, 0])
    state['tries'][number] = [1 if answered > last else tries + 1, time.time()]
    state.update(now=ready[0][0]['number'], last=time.time())
    save(state)
    return None


def show():
    number = load()['now']
    if not number:
        raise SystemExit('no issue was chosen: run "due" first')
    issue = gh('api', f'repos/{REPO}/issues/{number}')
    if issue['state'] != 'open' or issue['author_association'] not in TRUSTED:
        raise SystemExit(f'#{number} is closed or not from someone who can push')
    print((base.ROOT / 'docs/agents/issue-bot.md').read_text('utf-8'))
    print(f"\n# Issue #{number}: {issue['title']}\n\n{issue['html_url']}\n\n{issue['body'] or ''}")
    for c in comments(issue):
        print(f"\n## {c['user']['login']}, {c['created_at']}\n\n{c['body']}")


if __name__ == '__main__':
    command, *rest = sys.argv[1:] or ['help']
    if command == 'due':
        reason = due()
        print(reason or f"start #{load()['now']}")
        sys.exit(1 if reason else 0)
    elif command == 'next':
        show()
    elif command == 'skip' and len(rest) == 1 and rest[0].isdigit():
        state = load()
        state['skip'][rest[0]] = time.time()
        save(state)
    elif command == 'status':
        state = load()
        rows, waiting = look(state)
        print('running:', [a['title'] for a in running()] or 'nobody', '| last issue:', state['now'],
              '| open pull requests of the bot:', waiting, '| Claude used:', f'{claude_used()}%')
        for issue, _, no in rows:
            print(f"#{issue['number']} {no or 'READY'} · {issue['title']}")
    else:
        sys.exit(__doc__)
