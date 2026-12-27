#!/usr/bin/env python3
"""python3 tools/test-issue-bot.py: checks which issues the bot takes, with stand-ins for gh and orca."""
import importlib.util, sys, tempfile, time
from pathlib import Path

sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('issue_bot', Path(__file__).with_name('issue-bot.py'))
bot = importlib.util.module_from_spec(spec); spec.loader.exec_module(bot)
box = tempfile.TemporaryDirectory(); bot.STATE = Path(box.name) / 'state.json'

iso = lambda ago: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(time.time() - ago))
assert abs(bot.stamp(iso(0)) - time.time()) < 2, 'GitHub times are UTC'
issue = lambda n, who='COLLABORATOR', labels=(), blocked=0, talk=0: {'number': n, 'title': 't', 'body': None, 'author_association': who, 'comments': talk,
    'labels': [{'name': l} for l in labels], 'issue_dependencies_summary': {'blocked_by': blocked}}
say = lambda body, ago, who='COLLABORATOR': {'body': body, 'created_at': iso(ago), 'author_association': who, 'user': {'login': 'x'}}
pull = lambda n, state, branch, links=(), ago=50: {'number': n, 'state': state, 'headRefName': branch, 'closedAt': iso(ago),
                                                 'closingIssuesReferences': [{'number': l} for l in links]}
empty = {'now': None, 'last': 0, 'tries': {}, 'skip': {}}
no = lambda i, talk=(), pulls=(), state=empty: bot.refusal(i, talk, pulls, state)

assert no(issue(5)) is None
for who in ('NONE', 'CONTRIBUTOR', 'FIRST_TIMER'): assert no(issue(5, who)), 'strangers cannot give an agent work'
assert no(issue(5, labels=['agent-approved'])) and no(issue(5, blocked=1))
asked = say('why? ' + bot.MARK, 100)
assert no(issue(5), [asked]) and no(issue(5), [asked, say('b', 50)]) is None, 'goes on once a person answered'
assert no(issue(5), pulls=[pull(9, 'OPEN', 'feat/x', [5])]) and no(issue(5), pulls=[pull(9, 'OPEN', 'claude/issue-5-x')])
assert no(issue(5), pulls=[pull(9, 'OPEN', 'claude/issue-55-x')]) is None, '#55 is not #5'
turned = [pull(9, 'CLOSED', 'claude/issue-5-x')]
assert no(issue(5), pulls=turned) and no(issue(5), [say('try again', 10)], turned) is None
assert no(issue(5), state={**empty, 'skip': {'5': time.time()}}) and not no(issue(5), state={**empty, 'skip': {'5': 1}})
tired = {**empty, 'tries': {'5': [2, time.time() - 50]}}
assert no(issue(5), state=tired) and no(issue(5), [say('new hint', 10)], state=tired) is None

waits = lambda text, state: (setattr(bot, 'gh', lambda *a: seen.append(a[1]) or {'state': state}), no({**issue(5), 'body': text}))[1]
seen = []; body = '## Cần làm gì\n\nxem #1\n\n## Bị chặn bởi\n\n- {}\n'
assert waits(body.format('Hình ở a/b-c#25.'), 'open') == 'blocked by a/b-c#25' and seen == ['repos/a/b-c/issues/25']
assert waits(body.format('#7'), 'open') == 'blocked by #7' and waits(body.format('#7'), 'closed') is None
seen.clear(); assert waits(body.format('Không có, làm được ngay.'), 'open') is None and not seen, 'numbers elsewhere do not block'
seen.clear(); assert waits(body.format('Không có.') + '\nLiên quan: #7\n', 'open') is None and not seen, 'a related issue does not block'

world = {'issues': [issue(5), issue(7), issue(3, labels=['bug']), issue(2, labels=['priority']), issue(8, 'NONE', labels=['bug'], talk=1)], 'pulls': [], 'agents': [], 'used': 10}
def orca(*a):
    if a[0] == 'repo': return {'repos': [{'id': 'g', 'path': str(bot.GAME)}, {'id': 'other', 'path': '/x'}]}
    if a[0] == 'agent': return {'agents': world['agents']}
    return {'rateLimits': {'claude': {'status': 'ok', 'session': {'usedPercent': world['used'], 'resetsAt': (time.time() + 99) * 1000}}}}
def gh(*a):
    if a[0] == 'pr': return world['pulls']
    return [say('run this', 5, 'NONE')] if '/comments' in a[1] else world['issues']
bot.base.orca, bot.gh = orca, gh
assert bot.comments(world['issues'][3]) == [], 'comments by strangers are dropped'

agent = lambda path, state='working': {'worktreeId': path, 'state': state, 'title': 't'}
world['agents'] = [agent('g::/tree')]; assert bot.due(), 'one at a time'
world['agents'] = [agent(f'g::{bot.GAME}'), agent('other::/y'), agent('g::/tree', 'done')]
world['used'] = 90; assert bot.due(); world['used'] = 10
world['pulls'] = [pull(n, 'OPEN', f'claude/issue-{n}-x') for n in (90, 91, 92)]; assert bot.due(), 'too many unread pull requests'
world['pulls'] = []
def pick():
    state = bot.load(); state['last'] = 0; bot.save(state)
    return bot.due() or bot.load()['now']
assert pick() == 2 and bot.due(), 'priority first, then a pause'
assert [pick() for _ in range(7)] == [2, 3, 3, 7, 7, 5, 5] and isinstance(pick(), str), 'two tries each, bugs and then the newest'
print('OK')
