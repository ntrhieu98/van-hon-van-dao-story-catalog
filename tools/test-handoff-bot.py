#!/usr/bin/env python3
"""python3 tools/test-handoff-bot.py: runs the bot in a throwaway repo with stand-ins for orca, gh and node."""
import json, os, shutil, subprocess, tempfile, time
from pathlib import Path

box = Path(tempfile.mkdtemp()).resolve()
repo, bin_ = box / 'repo', box / 'bin'
git = lambda *a: subprocess.run(['git', '-C', str(repo), *a], check=True, capture_output=True, text=True).stdout
agents = lambda state: (box / 'agents.json').write_text(json.dumps(
    {'result': {'agents': [{'agent': 'claude', 'state': state, 'worktreeId': f'id::{repo}'},
                           {'agent': 'codex', 'state': 'working', 'worktreeId': 'id::/elsewhere'}]}}))


def accounts(first, second, resets=3600):
    """Percent used of the selected Codex account and of the other one."""
    limits = lambda used: {'status': 'ok' if used is not None else 'error', 'weekly': {'usedPercent': 9, 'resetsAt': None},
                           'session': {'usedPercent': used, 'resetsAt': (time.time() + resets) * 1000}}
    (box / 'accounts.json').write_text(json.dumps({'result': {
        'codex': {'activeAccountId': 'one', 'accounts': [{'id': 'two'}, {'id': 'one'}]},
        'rateLimits': {'codex': limits(first), 'inactiveCodexAccounts': [{'accountId': 'two', 'rateLimits': limits(second)}]}}}))


def bot(*a):
    env = {**os.environ, 'PATH': f"{bin_}:{os.environ['PATH']}"}
    done = subprocess.run(['python3', str(repo / 'tools/handoff-bot.py'), *a], capture_output=True, text=True, env=env)
    return done.returncode, done.stdout + done.stderr


def later():
    file = repo / '.git/handoff-bot.json'
    file.write_text(json.dumps({**json.loads(file.read_text()), 'last': 0}))
    return True


def handoff(line):
    (repo / 'handoff/now.md').write_text(f'# Title\n\n{line}\n', 'utf-8')


try:
    (repo / 'tools').mkdir(parents=True); (repo / 'handoff').mkdir(); bin_.mkdir()
    shutil.copy(Path(__file__).with_name('handoff-bot.py'), repo / 'tools')
    (bin_ / 'orca').write_text(f'#!/bin/sh\necho "$@" >> {box}/orca.log\n[ "$1" = account ] && cat {box}/accounts.json || cat {box}/agents.json\n')
    accounts(10, 10)
    # The stand-in for "gh pr merge" merges the pushed branch into main on the remote.
    (bin_ / 'gh').write_text(f'#!/bin/sh\n[ "$2" = create ] && echo https://example.test/pull/1 && exit\n'
                             f'cd {repo} && git push -q origin HEAD:main\n')
    (bin_ / 'node').write_text('#!/bin/sh\n')
    for f in bin_.iterdir(): f.chmod(0o755)
    (repo / 'handoff/README.md').write_text('**[Mở bản mới nhất · x](now.md)**\n', 'utf-8')
    (repo / '.gitignore').write_text('trial/\n')
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(box / 'remote')], check=True)
    git('init', '-q', '-b', 'main'); git('config', 'user.name', 't'); git('config', 'user.email', 't')
    git('config', 'commit.gpgsign', 'false')
    git('remote', 'add', 'origin', str(box / 'remote'))
    handoff('**Người nhận: Codex.**'); git('add', '.'); git('commit', '-qm', 'x'); git('push', '-qu', 'origin', 'main')

    agents('working'); assert bot('due', 'codex')[0] == 1, 'waits for the agent that is still working'
    agents('done')
    assert bot('due', 'claude')[0] == 1, 'not for Claude'
    assert [bot('due', 'codex')[0] for _ in range(2)] == [0, 1], 'no second start right after the first'
    assert [later() and bot('due', 'codex')[0] for _ in range(3)] == [0, 1, 1], 'two tries, then stop'
    assert (box / 'orca.log').read_text().count('--unread') == 1, 'the owner is told once'
    handoff('**Người nhận là Claude.** Check.'); assert bot('due', 'claude')[0] == 0, 'a new handoff starts again'

    log = lambda: (box / 'orca.log').read_text()
    handoff('**Người nhận: Codex.** limits'); accounts(99, 98)
    assert [bot('due', 'codex')[0] for _ in range(3)] == [1, 1, 1] and bot('due', 'claude')[0] == 1, 'all used up: everyone waits'
    assert log().count('hết hạn mức') == 1 and 'account select' not in log(), 'told once, nothing to switch to'
    accounts(99, 98, resets=-1); assert bot('due', 'codex')[0] == 0 and 'account select' not in log(), 'goes on after the reset'
    later(); accounts(99, 40); assert bot('due', 'codex')[0] == 0 and 'account select --agent codex --account two' in log()
    later(); assert bot('due', 'codex')[0] == 0, 'a run that hit the limit is not counted as a failed try'
    later(); accounts(99, None); assert bot('due', 'codex')[0] == 1, 'never moves to an account it cannot read'
    later(); accounts(None, 10); assert bot('due', 'codex')[0] == 0, 'an unreadable selected account is tried'

    for state in ('Bị chặn', 'Chờ duyệt', 'Xong'):
        handoff(f'**Người nhận: Codex.** **Trạng thái: {state}.**'); assert bot('due', 'codex')[0] == 1, 'a held handoff starts nobody'
    handoff('**Người nhận: Codex.** **Trạng thái: Sẵn sàng.**\n\n## Old\n\nTrạng thái: Bị chặn'); assert bot('due', 'codex')[0] == 0
    readme = repo / 'handoff/README.md'; before = readme.read_text('utf-8')
    readme.write_text(before + '\n## Việc và trạng thái\n\nText.\n\n| Trạng thái | Việc |\n|---|---|\n| Chờ duyệt | [A](a.md) |\n| Xong | B |\n\n## X\n', 'utf-8')
    assert bot('status', 'chờ duyệt')[1] == 'Chờ duyệt | A\n' and bot('status', 'Bị chặn')[1] == 'none\n'
    readme.write_text(before, 'utf-8')
    handoff('**Người nhận: Chủ dự án.**'); assert bot('due', 'claude')[0] == bot('due', 'codex')[0] == 1, 'the owner decides'
    assert json.loads((repo / '.git/handoff-bot.json').read_text())['starts'] == 0
    handoff('Nothing here'); assert bot('due', 'codex')[0] == 1, 'no receiver, no start'
    for n in range(24): handoff(f'**Người nhận: Codex.** {n}'); assert bot('due', 'codex')[0] == 0
    handoff('**Người nhận: Codex.** last'); assert bot('due', 'codex')[0] == 1, 'the limit of starts in a row'

    message = box / 'message'; message.write_text('docs(handoff): x\n\nBody.')
    ship = lambda *p: bot('ship', str(message), *p)
    (repo / 'art').mkdir(); (repo / 'art/a.png').write_bytes(b'x'); (repo / 'trial').mkdir(); (repo / 'trial/b.md').write_text('x')
    for path, why in (('art', 'not listed'), ('trial', 'ignored')):
        code, out = ship('handoff', path); assert code == 1 and why in out, out
        assert not git('diff', '--cached', '--name-only') and git('branch', '--show-current') == 'main\n'
    handoff('see /User' + 's/someone/x'); code, out = ship('handoff'); assert code == 1 and 'private data' in out, out
    handoff('fine'); (repo / 'pics').mkdir(); (repo / 'pics/c.png').write_bytes(b'x')
    (repo / 'handoff/duyet.md').write_text('- `art/b*.png` yes\n- `pics/` yes\n'); assert ship('handoff', 'art')[0] == 1, 'the pattern is for another picture'
    (repo / 'handoff/duyet.md').write_text('- `art/a*.png` yes\n- `pics/` yes\n'); (repo / 'other.txt').write_text('mine')
    code, out = ship('handoff', 'art', 'pics'); assert code == 0 and 'pull/1' in out, out
    assert git('branch', '--show-current') == 'main\n' and git('status', '--short') == '?? other.txt\n'
    assert 'art/a.png' in git('ls-tree', '-r', '--name-only', 'origin/main')
    print('OK')
finally:
    shutil.rmtree(box)
