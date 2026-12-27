#!/usr/bin/env python3
"""Keeps Claude and Codex passing the handoff without a person in between.

Two Orca automations, one per agent, run "due <agent>" as their precheck: exit 0 starts that agent.
  due claude|codex            is the newest handoff for this agent, and is nobody else working here?
  status [STATE]              who has the handoff, and the tasks in handoff/README.md, all or in one state
  reset                       forget the start counts, after a person has looked at why the bot stopped
  ship MESSAGE_FILE PATH...   commit the paths, open a pull request, merge it, return to main
"""
import fnmatch, hashlib, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / '.git' / 'handoff-bot.json'
TRIES = 2    # starts for one version of a handoff: more means the agent ends without passing it on
PAUSE = 600  # seconds before a second try: a new agent takes a while to show up as working
SPARE = 5    # percent of a Codex limit that must be left to start: a run that dies at once helps nobody
STARTS = 24  # starts in a row without reaching the owner
OWNER = 'Chủ dự án'
HOLD = ('Bị chặn', 'Chờ duyệt', 'Xong')  # states of a handoff that start nobody
IMAGE = re.compile(r'\.(png|gif|webp|jpe?g|avif|psd|zip)$', re.I)
# The brackets keep these patterns from matching this file.
PRIVATE = re.compile(r'/User[s]/|/private/tm[p]|/home/\w|gh[pousr]_\w{20}|github_pa[t]_|sk-[\w-]{20}|-----BEGI[N]|'
                     r'(?!noreply@)\b[\w.+-]+@[\w-]+\.[a-z]{2,}', re.I)


def run(*command):
    done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=300)
    if done.returncode:
        raise SystemExit(f"{' '.join(command[:3])} failed: {(done.stderr or done.stdout).strip()}")
    return done.stdout


def orca(*arguments):
    binary = shutil.which('orca') or '/Applications/Orca.app/Contents/Resources/bin/orca'
    return json.loads(run(binary, *arguments, '--json'))['result']


def newest():
    link = re.search(r'\*\*\[Mở bản mới nhất[^\]]*\]\(([^)]+)\)', (ROOT / 'handoff/README.md').read_text('utf-8'))
    text = (ROOT / 'handoff' / link[1]).read_text('utf-8') if link else ''
    receiver = re.search(r'Người nhận\W+(?:là\W+)?(Codex|Claude|Chủ dự án|Không ai)', text)
    return text, receiver[1] if receiver else None


def tasks(state=None):
    """Rows of the task table in handoff/README.md, without the link targets."""
    part = (ROOT / 'handoff/README.md').read_text('utf-8').partition('## Việc và trạng thái')[2].partition('\n## ')[0]
    table = re.search(r'^\| Trạng thái .*\n\|[-|]+\n((?:\|.*\n?)*)', part, re.M)
    rows = [[c.strip() for c in re.sub(r'\]\([^)]*\)|\[', '', r).strip('|').split('|')] for r in (table[1] if table else '').splitlines()]
    return [r for r in rows if not state or r[0].casefold() == state.casefold()]


def load():
    return json.loads(STATE.read_text()) if STATE.exists() else {'starts': 0, 'tries': {}, 'told': None}


def save(state):
    STATE.write_text(json.dumps(state))


def busy():
    here = [a for a in orca('agent', 'list')['agents'] if a['worktreeId'].endswith(f'::{ROOT}')]
    return [a['agent'] for a in here if a['state'] != 'done']


def tell(state, key, message):
    """Mark the workspace in Orca once per handoff, not on every check."""
    if state['told'] != key:
        orca('worktree', 'set', '--worktree', f'path:{ROOT}', '--unread', '--comment', message)
        state['told'] = key
        save(state)
    return message


def codex_accounts():
    """[(id, percent left, when it is usable again)] for Orca's Codex accounts, the selected one first."""
    data = orca('account', 'list')
    active = data['codex']['activeAccountId']
    read = {a['accountId']: a['rateLimits'] for a in data['rateLimits'].get('inactiveCodexAccounts') or []}
    read[active] = data['rateLimits'].get('codex')
    rows = []
    for account in [active] + [a['id'] for a in data['codex']['accounts'] if a['id'] != active]:  # None: the system sign-in
        limits = read.get(account) or {}
        windows = [w for w in (limits.get(n) for n in ('session', 'weekly', 'monthly')) if w]
        if limits.get('status') != 'ok' or not windows:
            rows.append((account, None, 0))  # Orca could not read it
            continue
        left = [(100 if w['resetsAt'] and w['resetsAt'] / 1000 < time.time() else 100 - w['usedPercent'], w['resetsAt'] or 0)
                for w in windows]
        rows.append((account, min(l for l, _ in left), max([r / 1000 for l, r in left if l < SPARE], default=0)))
    return rows


def codex_ready(state, key):
    """None when Codex can start, after moving to another account if the selected one is used up."""
    rows = codex_accounts()
    if not rows or rows[0][1] is None or rows[0][1] >= SPARE:
        return None  # an unreadable selected account is tried as it is
    state['tries'].pop(key, None)  # the last run ended because of the limit, not because of the work
    others = [r for r in rows[1:] if r[1] is not None and r[1] >= SPARE]
    if others:
        orca('account', 'select', '--agent', 'codex', '--account', max(others, key=lambda r: r[1])[0])
        return None
    known = [r[2] for r in rows if r[1] is not None]
    save(state)
    return tell(state, key + ':limit', 'Bot bàn giao: mọi tài khoản Codex đã hết hạn mức, tự chạy tiếp lúc '
                + time.strftime('%H:%M ngày %d/%m', time.localtime(min(known))))


def due(agent):
    text, receiver = newest()
    state, key = load(), hashlib.sha256(text.encode()).hexdigest()[:16]
    if receiver == 'Không ai':
        return tell(state, key, 'Bot bàn giao: đã xong hết')
    if receiver == OWNER:
        state['starts'] = 0
        return tell(state, key, 'Bot bàn giao: chờ bạn, xem handoff mới nhất')
    if not receiver:
        return tell(state, key, 'Bot bàn giao dừng: handoff mới nhất không ghi người nhận')
    held = re.search(rf"Trạng thái\W+({'|'.join(HOLD)})", text.split('\n## ')[0])
    if held:
        return tell(state, key, f'Bot bàn giao: handoff mới nhất đang ở trạng thái {held[1]}')
    if receiver.lower() != agent:
        return f'the handoff is for {receiver}'
    working = busy()
    if working:
        return f"{', '.join(working)} still open or working here"
    if state['tries'].get(key) and time.time() - state.get('last', 0) < PAUSE:
        return f'{receiver} was started for this handoff moments ago'
    waiting = codex_ready(state, key) if agent == 'codex' else None
    if waiting:
        return waiting
    tries = state['tries'].get(key, 0)
    if tries >= TRIES:
        return tell(state, key, f'Bot bàn giao dừng: {receiver} chạy {tries} lần mà chưa giao tiếp')
    if state['starts'] >= STARTS:
        return tell(state, key, f'Bot bàn giao dừng: đã chạy {STARTS} lượt liên tiếp')
    state['tries'] = {key: tries + 1}
    state['starts'] += 1
    state['last'] = time.time()
    if state['told']:
        tell(state, None, f'Bot bàn giao: {receiver} đang làm')
    save(state)


def problems(staged):
    """This repo is public and its history is permanent, so look before anything leaves the computer."""
    approved = ROOT / 'handoff/duyet.md'
    prefixes = re.findall(r'^- `([^`]+)`', approved.read_text('utf-8'), re.M) if approved.exists() else []
    found = [f'{p}: picture not listed in handoff/duyet.md' for p in staged
             if IMAGE.search(p) and not any(fnmatch.fnmatchcase(p, x) or p.startswith(x.rstrip('/') + '/') for x in prefixes)]
    added = [l for l in run('git', 'diff', '--cached', '-U0').splitlines() if l.startswith('+') and not l.startswith('+++')]
    return found + [f'private data: {l[:120]}' for l in added if PRIVATE.search(l)]


def ship(message_file, *paths):
    message = Path(message_file).read_text('utf-8').strip()
    title, _, body = message.partition('\n')
    if PRIVATE.search(message):
        raise SystemExit('the message holds private data')
    if run('git', 'branch', '--show-current').strip() != 'main' or run('git', 'diff', '--cached', '--name-only'):
        raise SystemExit('ship starts from main with nothing staged')
    run('git', 'pull', '--ff-only')
    run('node', 'tools/build-catalog.mjs')
    try:
        run('git', 'add', '--', *paths)
    except SystemExit:  # a path that .gitignore blocks: git has staged the others already
        run('git', 'reset', '--quiet')
        raise
    staged = run('git', '-c', 'core.quotePath=false', 'diff', '--cached', '--name-only', '--diff-filter=d').splitlines()
    wrong = problems(staged)
    if wrong or not run('git', 'diff', '--cached', '--name-only'):
        run('git', 'reset', '--quiet')
        raise SystemExit('nothing sent:\n' + '\n'.join(wrong or ['no change in these paths']))
    branch = time.strftime('claude/handoff-%Y%m%d-%H%M%S')
    run('git', 'switch', '--quiet', '-c', branch)
    run('git', 'commit', '--quiet', '-m', message)
    run('git', 'push', '--quiet', '-u', 'origin', branch)
    body = re.sub(r'^Co-Authored-By:.*$', '', body, flags=re.M).strip()
    link = run('gh', 'pr', 'create', '--base', 'main', '--head', branch, '--title', title, '--body',
               f'{body}\n\n🤖 Generated with [Claude Code](https://claude.com/claude-code)'.strip()).strip()
    run('gh', 'pr', 'merge', link, '--merge')
    run('git', 'switch', '--quiet', 'main')
    run('git', 'pull', '--ff-only')
    return link


if __name__ == '__main__':
    command, *rest = sys.argv[1:] or ['help']
    if command == 'due' and rest in (['claude'], ['codex']):
        reason = due(rest[0])
        print(reason or f'start {rest[0]}')
        sys.exit(1 if reason else 0)
    elif command == 'status' and rest:
        print('\n'.join(' | '.join(r) for r in tasks(' '.join(rest))) or 'none')
    elif command == 'status':
        print('receiver:', newest()[1], '| working here:', busy() or 'nobody', '|', load())
        for account, left, _ in codex_accounts():
            print('codex account', (account or 'system')[:8], 'unknown' if left is None else f'{left}% left')
        print('\n'.join(' | '.join(r) for r in tasks()))
    elif command == 'reset':
        STATE.unlink(missing_ok=True)
    elif command == 'ship' and len(rest) > 1:
        print(ship(*rest))
    else:
        sys.exit(__doc__)
