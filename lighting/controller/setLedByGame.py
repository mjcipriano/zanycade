#!/usr/bin/env python3
"""Cabinet PWM control. Import and --dry-run never initialize hardware."""
import argparse
from contextlib import contextmanager
import fcntl
import json
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import sys
import time

FULL = 65535
ALL = list(range(16))
WAVE = [6, [3, 1], [2, 0], [4, 5], 14, [11, 9], [10, 8],
        [12, 13], [12, 13], [10, 8], [11, 9], 14, [4, 5],
        [2, 0], [3, 1], 6]


def channels(value):
    if not isinstance(value, list) or any(type(x) is not int or not 0 <= x < 16 for x in value):
        raise ValueError('Channels must be a list of integers from 0 to 15')
    if len(set(value)) != len(value):
        raise ValueError('Duplicate channels are not allowed')
    return value


def load_assignments(path):
    data = json.loads(Path(path).read_text())
    if data.get('schema_version') != 1 or not isinstance(data.get('assignments'), dict):
        raise ValueError('Expected schema_version 1 and an assignments object')
    for key, value in data['assignments'].items():
        if not isinstance(key, str) or not key:
            raise ValueError('Assignment keys must be nonempty strings')
        channels(value)
    return data['assignments']


def select(assignments, system, emulator, rom):
    for kind, key in [('rom', rom), ('system', system), ('emulator', emulator)]:
        if key in assignments:
            return {'match': kind, 'key': key, 'channels': assignments[key]}
    return {'match': 'fallback-all', 'key': None, 'channels': ALL[:]}


def fade_values(up):
    return list(range(0, FULL, 1024)) + [FULL] if up else list(range(FULL, 0, -1024)) + [0]


def set_channels(pca, selected, value):
    for channel in selected:
        pca.channels[channel].duty_cycle = value


def fade(pca, selected, up, sleep=time.sleep):
    for value in fade_values(up):
        set_channels(pca, selected, value)
        sleep(0.001)


def apply(pca, selected, effect='none', sleep=time.sleep):
    """All paths finish with exact full/off values; driver errors propagate."""
    channels(selected)
    set_channels(pca, ALL, 0)
    if effect in ('breathe', 'startup'):
        fade(pca, ALL, True, sleep)
        fade(pca, ALL, False, sleep)
    if effect in ('wave', 'startup'):
        for group in WAVE:
            set_channels(pca, ALL, 0)
            set_channels(pca, [group] if isinstance(group, int) else group, FULL)
            sleep(0.05)
    set_channels(pca, ALL, 0)
    fade(pca, selected, True, sleep)
    expected = [FULL if x in selected else 0 for x in ALL]
    actual = [pca.channels[x].duty_cycle for x in ALL]
    if actual != expected:
        raise RuntimeError('PWM register readback differs from requested final state')
    return actual


@contextmanager
def writer_lock(path, timeout=5.0):
    # Keep the inode: deleting a lock file can create two independent locks.
    with open(str(path), 'a') as handle:
        deadline = time.monotonic() + timeout
        while True:
            try:
                fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise TimeoutError('Another LED operation holds the writer lock')
                time.sleep(0.02)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def hardware():
    # Lazy imports are essential: PCA9685 construction writes to the chip.
    from board import SCL, SDA
    import busio
    from adafruit_pca9685 import PCA9685
    bus = busio.I2C(SCL, SDA)
    try:
        pca = PCA9685(bus, address=0x40)
        pca.frequency = 60
    except BaseException:
        bus.deinit()
        raise
    return bus, pca


def main(argv=None):
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('system', nargs='?', default='emulationstation')
    parser.add_argument('emulator', nargs='?', default='')
    parser.add_argument('rom', nargs='?', default='')
    parser.add_argument('--config', type=Path, default=base / 'led-assignments.json')
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--effect', choices=['none', 'breathe', 'wave', 'startup'], default='none')
    parser.add_argument('--channels', nargs='*', type=int, help='Explicit channels; no values means all off')
    args = parser.parse_args(argv)
    try:
        assignments = load_assignments(args.config)
        plan = select(assignments, args.system, args.emulator, args.rom)
        if args.channels is not None:
            plan = {'match': 'explicit', 'key': None, 'channels': channels(args.channels)}
        effect = 'startup' if args.rom == 'startup' and args.effect == 'none' else args.effect
        plan['effect'] = effect
        if args.dry_run:
            print(json.dumps(plan, sort_keys=True))
            return 0
        with writer_lock(base / '.led-controller.lock'):
            logger = logging.getLogger('cabinet-led')
            handler = RotatingFileHandler(str(base / 'led-controller.log'), maxBytes=1048576, backupCount=2)
            handler.setFormatter(logging.Formatter('%(asctime)s %(levelname)s %(message)s'))
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
            bus = None
            try:
                logger.info('request %s', json.dumps(plan, sort_keys=True))
                bus, pca = hardware()
                actual = apply(pca, plan['channels'], effect)
                logger.info('verified-duty %s', actual)
            except Exception:
                logger.exception('LED operation failed; physical state may be partial')
                raise
            finally:
                if bus is not None:
                    # PCA9685.deinit resets the chip. Leave its verified outputs latched.
                    bus.deinit()
                logger.removeHandler(handler)
                handler.close()
        return 0
    except (Exception, KeyboardInterrupt) as error:
        print('LED controller: {}'.format(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
