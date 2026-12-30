"""Build whole 3D fighting poses from a few numbers, for tools/build-mau.py.

Axes in px of the 444 cell: r = his right, f = forward, u = up from the ground.
don-danh-3d.csv gives hips, lean, turn, palms, feet and the weapon direction; knees, elbows and in-betweens are solved here.
"""
import math

# hand that holds it, length in px; the standing height is 400
WEAPONS = {'kiem': ('P', 276), 'dao': ('P', 272), 'thuong': ('P', 448), 'truong': ('P', 432), 'cung': ('T', 240),
           'quat': ('P', 72), 'but': ('P', 276), 'quyen': ('', 0)}
# ms of wind-up, hit and recovery, 420 in all to fit the game's 450 ms cooldown
TIMING = {'kiem': (100, 85, 235), 'dao': (150, 75, 195), 'thuong': (105, 85, 230), 'truong': (170, 85, 165),
          'cung': (170, 40, 210), 'quat': (85, 125, 210), 'but': (110, 85, 225), 'quyen': (100, 85, 235)}
UPPER, FOREARM, HAND, THIGH, SHIN = 62, 54, 14, 114, 84


def add(a, b, k=1): return tuple(x + y * k for x, y in zip(a, b))
def size(a): return math.sqrt(sum(x * x for x in a))
def unit(a): return tuple(x / size(a) for x in a)
def mix(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b))


def bend(start, end, hint, first, second, name):
    """Where the elbow or knee goes. An end out of reach is an error in the table, not something to stretch."""
    way = add(end, start, -1)
    gap = size(way)
    assert abs(first - second) < gap <= first + second, f'{name}: {gap:.0f} px away, reach is {first + second}'
    along, near = unit(way), (first ** 2 - second ** 2 + gap ** 2) / (2 * gap)
    side = unit(add(hint, along, -sum(x * y for x, y in zip(hint, along))))
    return add(add(start, along, near), side, math.sqrt(max(0, first ** 2 - near ** 2)))


def controls(row):
    """One line of the table: numbers and vectors, with the weapon as two vectors from the grip."""
    get = lambda *names: tuple(float(row[n]) for n in names)
    pose = {'hong': (0, *get('hong-f', 'hong-u')), 'cui': get('cui'), 'xoay': get('xoay')}
    for side in 'PT':
        pose[side + '-chan'] = (*get(side + '-chan-r', side + '-chan-f'), 30)
        if row[side + '-r']:
            pose[side] = get(side + '-r', side + '-f', side + '-u')
    hand, length = WEAPONS[row['vu-khi']]
    if hand:
        main, share = unit(get('vk-r', 'vk-f', 'vk-u')), float(row['nam'])
        if row['vu-khi'] == 'cung':
            back = unit(get('vk2-r', 'vk2-f', 'vk2-u'))
            ends = [add(tuple(x * length * .16 for x in back), main, k * length / 2) for k in (1, -1)]
        elif row['vu-khi'] == 'quat':
            wide = get('vk2-r', 'vk2-f', 'vk2-u')
            ends = [tuple(x * length for x in unit(add(wide, main, .55)))]
            ends.append(tuple(x * length for x in unit(add(tuple(-x for x in wide), main, .12))))
        else:
            ends = [tuple(x * length * k for x in main) for k in (1 - share, -share)]
        pose['vk-mui'], pose['vk-duoi'] = ends
        if row['tay-2']:
            pose['TP'.replace(hand, '')] = add(pose[hand], main, float(row['tay-2']))
    return pose


def rest(row):
    """The controls of a finished pose from the-cam-3d.csv, to start and end a blow from it."""
    get = lambda name: tuple(float(row[f'{name}-{axis}']) for axis in 'rfu')
    pose = {'hong': mix(get('P-hong'), get('T-hong'), .5), 'cui': (0,), 'xoay': (0,)}
    for side in 'PT':
        wrist = get(side + '-co-tay')
        pose[side] = add(wrist, unit(add(wrist, get(side + '-khuyu'), -1)), HAND)
        pose[side + '-chan'] = get(side + '-co-chan')
    if row['tay']:
        pose[row['tay']] = get('nam')
        pose['vk-mui'], pose['vk-duoi'] = add(get('dau-vk'), get('nam'), -1), add(get('duoi'), get('nam'), -1)
    return pose


def between(a, b, t):
    pose = {name: mix(a[name], b[name], t) for name in a}
    if 'vk-mui' in pose:  # turn the weapon, do not shrink or break it
        turned = {end: swing(unit(a[end]), unit(b[end]), t) for end in ('vk-mui', 'vk-duoi')}
        if size(add(unit(a['vk-mui']), unit(a['vk-duoi']))) < .05:  # straight, unlike a bow or a fan
            turned['vk-duoi'] = tuple(-x for x in turned['vk-mui'])
        for end, way in turned.items():
            length = size(a[end]) + (size(b[end]) - size(a[end])) * t
            pose[end] = tuple(x * length for x in way)
    return pose


def swing(a, b, t):
    """Turn from a to b; more than a quarter turn goes up in front of him, never through his body."""
    if sum(x * y for x, y in zip(a, b)) > -.2:
        return unit(mix(a, b, t))
    front = (.2, .75, .63)
    return unit(mix(a, front, 2 * t)) if t < .5 else unit(mix(front, b, 2 * t - 1))


def solve(pose, weapon, name):
    hand, _ = WEAPONS[weapon]
    joints, hips, turn = {}, pose['hong'], math.radians(pose['xoay'][0])
    lean = pose['cui'][0]
    neck = add(hips, (0, lean, math.sqrt(96 ** 2 - lean ** 2)))
    joints['co'], joints['dau'] = neck, add(neck, (0, 8 + lean * .3, 40))
    for side, out in (('P', 1), ('T', -1)):
        half = turn / 2
        hip = add(hips, (14 * out * math.cos(half), -14 * out * math.sin(half), 0))
        shoulder = add(neck, (36 * out * math.cos(turn), -36 * out * math.sin(turn), -15))
        foot, palm = pose[side + '-chan'], pose[side]
        low = palm[2] < shoulder[2] - 20
        elbow = bend(shoulder, palm, (.55 * out, -.7, -.5 if low else -.15), UPPER, FOREARM + HAND, f'{name} {side} arm')
        joints.update({side + '-vai': shoulder, side + '-khuyu': elbow,
                       side + '-co-tay': mix(elbow, palm, FOREARM / (FOREARM + HAND)), side + '-hong': hip,
                       side + '-goi': bend(hip, foot, (.35 * out, 1, 0), THIGH, SHIN, f'{name} {side} leg'),
                       side + '-co-chan': foot, side + '-mui': add(foot, (8 * out, 26, -22))})
    if hand:
        joints['nam'] = pose[hand]
        joints['dau-vk'], joints['duoi'] = add(pose[hand], pose['vk-mui']), add(pose[hand], pose['vk-duoi'])
    flat = {'vu-khi': weapon, 'tay': hand}
    for joint in list(joints) + ([] if hand else ['nam', 'dau-vk', 'duoi']):
        for i, axis in enumerate('rfu'):
            flat[f'{joint}-{axis}'] = joints[joint][i] if joint in joints else ''
    return flat


def blow(start, keys, weapon):
    """Six frames: into the wind-up, wind-up, hit, past the hit, recovery, back to the hold."""
    wind, hit, end = (keys[name] for name in ('lay-da', 'ra-don', 'thu'))
    frames = [between(start, wind, .55), wind, hit, between(hit, end, .4), end, between(end, start, .6)]
    for i, a, b in ((0, start, wind), (5, end, start)):
        # Only the foot that travels furthest leaves the ground; lifting both would make him float.
        foot = max(('P-chan', 'T-chan'), key=lambda name: math.dist(a[name], b[name]))
        if math.dist(a[foot], b[foot]) > 15:
            frames[i][foot] = add(frames[i][foot], (0, 0, 14))
    first, active, last = TIMING[weapon]
    times = [first * .4, first * .6, active, last * .25, last * .4, last * .35]
    return [{'ms': round(ms), **solve(pose, weapon, f'{weapon} frame {i}')} for i, (ms, pose) in enumerate(zip(times, frames))]
