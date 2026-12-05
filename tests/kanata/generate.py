"""Generate independent input/output specifications for ZMK's native runner.

Delays are AFTER each event (the mock driver also delays the first event by
its own delay). Expected HID events are written by hand, never accepted from
the implementation. Run with Python 3, then from zmk/app execute
`./run-test.sh <absolute-path-to-tests/kanata/generated>`.
"""
from pathlib import Path
from itertools import permutations

ROOT = Path(__file__).resolve().parent / "generated"


def down(pos, delay=8):
    return ("PRESS", pos, delay)


def up(pos, delay=8):
    return ("RELEASE", pos, delay)


def hid(state, code, implicit=0, explicit=0):
    return (f"{state}: usage_page 0x07 keycode 0x{code:02X} "
            f"implicit_mods 0x{implicit:02X} explicit_mods 0x{explicit:02X}")


def press(code, implicit=0, explicit=0):
    return hid("pressed", code, implicit, explicit)


def release(code, implicit=0, explicit=0):
    return hid("released", code, implicit, explicit)


def tap(code, implicit=0):
    return [press(code, implicit), release(code, implicit)]


def select_layer(position):
    # Use the actual Bluetooth-layer selectors; no test-only layer shortcut.
    return [down(40, 30), down(position, 30), up(position), up(40, 40)]


CASES = {
    # Physical S/D = 14/15; J/K/L = 19/20/21. Letters use USB HID usages.
    "sd-symbol": ([down(14), down(15, 40), up(14), up(15)], tap(0x34)),
    "ds-symbol": ([down(15), down(14, 40), up(15), up(14)], tap(0x34)),
    "jk-symbol": ([down(19), down(20, 40), up(19), up(20)], tap(0x2F)),
    "kl-symbol": ([down(20), down(21, 40), up(20), up(21)], tap(0x30)),
    "typing-idle-protection": (
        [down(1), up(1), down(14), down(15), up(14), up(15)],
        tap(0x14) + [press(0x16), press(0x07), release(0x16), release(0x07)]),
    "same-hand-nested-no-mod": (
        [down(14, 40), down(16, 30), up(16), up(14)],
        [press(0x16), press(0x09), release(0x09), release(0x16)]),
    "jl-keeps-order": (
        [down(19), down(21, 40), up(21), up(19)],
        [press(0x0D), press(0x0F), release(0x0F), release(0x0D)]),
    "lj-keeps-order": (
        [down(21), down(19, 40), up(19), up(21)],
        [press(0x0F), press(0x0D), release(0x0D), release(0x0F)]),
    "single-hrm-cross-hand": (
        [down(14, 40), down(18, 30), up(18), up(14)],
        [press(0xE0), press(0x0B), release(0x0B), release(0xE0)]),
    "sd-held-modifiers": (
        [down(14), down(15, 320), down(18, 30), up(18), up(14), up(15)],
        [press(0xE1, explicit=1), press(0x0B), release(0x0B),
         release(0xE1, explicit=1)]),
    "sd-cross-hand-early-hold": (
        [down(14), down(15, 40), down(18, 30), up(18), up(14), up(15)],
        [press(0xE1, explicit=1), press(0x0B), release(0x0B),
         release(0xE1, explicit=1)]),
    "jk-held-add-alt": (
        [down(19), down(20, 320), down(13, 320), down(1, 30),
         up(1), up(13), up(19), up(20)],
        [press(0xE5, explicit=128), press(0xE2), press(0x14), release(0x14),
         release(0xE2), release(0xE5, explicit=128)]),
    "base-combos-after-idle": (
        [down(14), down(15, 40), up(14), up(15, 180),
         down(19), down(20, 40), up(19), up(20, 180),
         down(20), down(21, 40), up(20), up(21)],
        tap(0x34) + tap(0x2F) + tap(0x30)),
    "thumb-escape-tap": ([down(42, 40), up(42)], tap(0x29)),
    "caps-escape-tap": ([down(12, 40), up(12)], tap(0x29)),
    "thumb-backspace": ([down(44, 40), up(44)], tap(0x2A)),
    "base-return": ([down(23, 40), up(23)], tap(0x28)),
    "thumb-f13-tap": ([down(43, 40), up(43)], tap(0x68)),
    "thumb-shifts": (
        [down(41), down(46), up(41), up(46)],
        [press(0xE1), press(0xE5), release(0xE1), release(0xE5)]),
    "thumb-function-hold": (
        [down(43), down(19, 30), up(19), up(43)], tap(0x40)),
    "space-roll-remains-text": (
        [down(45, 30), down(1, 30), up(45), up(1)],
        [press(0x2C), press(0x14), release(0x2C), release(0x14)]),
    "navigation-jk-brace": (
        [down(12, 240), down(19), down(20, 40), up(19), up(20), up(12)],
        tap(0x2F, 2)),
    "function-disables-symbol-combos": (
        [down(40, 30), down(7, 30), up(7), up(40, 30), down(2), down(3, 40), up(2), up(3)],
        [press(0x1A), press(0x08), release(0x1A), release(0x08)]),
    "origin-we-passthrough": (
        select_layer(19) + [down(2), down(3, 40), up(2), up(3)],
        [press(0x1A), press(0x08), release(0x1A), release(0x08)]),
    "function-homerow-fkeys": (
        [down(43, 240), down(14), down(15, 40), up(14), up(15), up(43)],
        [press(0x3B), press(0x3C), release(0x3B), release(0x3C)]),
    "number-thumb-taps": (
        select_layer(20) +
        [down(41, 40), up(41), down(42, 40), up(42), down(43, 40), up(43),
         down(44, 40), up(44), down(45, 40), up(45), down(46, 40), up(46)],
        tap(0xE1) + tap(0x29) + tap(0x68) + tap(0x2A) + tap(0x2C) + tap(0xE5)),
    "number-function-hold": (
        select_layer(20) +
        [down(43, 240), down(13, 30), up(13), up(43, 40), down(19, 30), up(19)],
        tap(0x3A) + tap(0x5C)),  # F1 while Function is held
    "number-priority-over-symbols": (
        select_layer(20) +
        [down(42, 240), down(13, 30), up(13), up(42, 40), down(19, 30), up(19)],
        tap(0x2D, 2) + tap(0x5C)),  # Number stays above Symbols
    "symbols-backspace-double-tap-no-caps-word": (
        select_layer(35) +
        [down(44, 30), up(44, 30), down(44, 30), up(44, 40)] +
        select_layer(18) + [down(1, 30), up(1)],
        tap(0x2A) + tap(0x2A) + tap(0x14)),
}


# Explicit Kanata logical chords: include every ordering of overlapping pairs
# and triples to catch accidental pair output before a triple is completed.
CHORDS = [
    ("we", (2,3), (0x2D,2), (0x2D,2)),
    ("er", (3,4), (0x2E,0), (0x2E,0)),
    ("wer", (2,3,4), (0x28,0), (0x28,0)),
    ("ui", (7,8), (0x2E,2), (0x2E,2)),
    ("io", (8,9), (0x2D,0), (0x2D,0)),
    ("uio", (7,8,9), (0x68,0), (0x68,0)),
    ("sd", (14,15), (0x34,0), (0x34,2)),
    ("df", (15,16), (0x31,0), (0x31,2)),
    ("jk", (19,20), (0x2F,0), (0x2F,2)),
    ("kl", (20,21), (0x30,0), (0x30,2)),
]
for layer, prefix, suffix in [
    ("base", [], []), ("arrows", [down(42,240)], [up(42)]),
    ("navigation", [down(45,240)], [up(45)]),
    ("symbols", [down(42,240),down(45,40)], [up(45),up(42)]),
]:
    for name, positions, base_output, layer_output in CHORDS:
        for index, order in enumerate(permutations(positions)):
            events = prefix + [down(pos,40 if i==len(order)-1 else 4)
                               for i,pos in enumerate(order)]
            events += [up(pos) for pos in order] + suffix
            CASES[f"{layer}-{name}-order-{index}"] = (
                events, tap(*(base_output if layer=="base" else layer_output)))

CASES.update({
    "bluetooth-navigation-selector": (
        select_layer(34) + [down(7, 40), up(7)], tap(0x4E)),
    "navigation-thumb-space-tap": ([down(45, 40), up(45)], tap(0x2C)),
    "navigation-thumb-hold": (
        [down(45, 240), down(7, 40), up(7), up(45)], tap(0x4E)),
    "navigation-thumb-nested-hold": (
        [down(45, 30), down(7, 40), up(7), up(45)], tap(0x4E)),
    "df-held-modifiers": (
        [down(15), down(16, 320), down(18, 30), up(18), up(15), up(16)],
        [press(0xE1, explicit=8), press(0x0B), release(0x0B), release(0xE1, explicit=8)]),
    "navigation-shortcuts": (
        [down(45, 240), down(25, 40), up(25), down(27, 40), up(27), up(45)],
        tap(0x1D, 8) + tap(0x06, 8)),
})


# Right encoder press is position 31. Enter layers using production controls.
for name, prefix, suffix, code in [
    ("base", [], [], 0x27),
    ("bt-arrows", select_layer(33), [], 0x1E),
    ("origin", select_layer(19), [], 0x21),
    ("mouse", select_layer(21), [], 0x23),
    ("arrows", [down(42,240)], [up(42)], 0x1E),
    ("symbols", select_layer(35), [], 0x20),
    ("navigation", select_layer(34), [], 0x1F),
    ("function", select_layer(7), [], 0x24),
    ("number", select_layer(20), [], 0x22),
    ("fine", select_layer(34) + [down(22, 40)], [up(22)], 0x25),
    ("bluetooth", [down(40, 40)], [up(40)], 0x26),
]:
    CASES[f"right-encoder-{name}"] = (
        prefix + [down(31, 40), up(31)] + suffix, tap(code))



# Dual-thumb entry, release in either order, and Caps Lock / Caps Word.
for first, second in [(42,45),(45,42)]:
    for released, remaining, expected in [(42,45,0x4A),(45,42,0x23)]:
        CASES[f"thumbs-{first}-release-{released}"] = (
            [down(first,240),down(second,40),down(6,40),up(6),
             up(released,40),down(6,40),up(6),up(remaining),down(1,40),up(1)],
            tap(0x23,2)+tap(expected)+tap(0x14))
# Exercise the same routing when both thumbs arrive before 200 ms.
for first, second in [(42,45),(45,42)]:
    CASES[f"quick-dual-thumbs-{first}"] = (
        [down(first,30),down(second,30),down(6,40),up(6),up(second),up(first)],
        tap(0x23,2))

for name, prefix, suffix in [
    ("arrows",[down(42,240)],[up(42)]),
    ("symbols",[down(42,240),down(45,40)],[up(45),up(42)]),
]:
    CASES[f"{name}-enter-caps-lock"] = (
        prefix+[down(23,40),up(23,220)]+suffix,tap(0x39))
    CASES[f"{name}-enter-caps-word"] = (
        prefix+[down(23,30),up(23,30),down(23,30),up(23,220)]+suffix+
        [down(1,40),up(1),down(45,40),up(45),down(1,40),up(1)],
        [press(0x14,2),release(0x14)]+tap(0x2C)+tap(0x14))
CASES["bt-symbols-entry"] = (select_layer(35)+[down(1,40),up(1)],tap(0x1E,2))

CASES.update({
    "arrows-semicolon-tab": (
        [down(42,240),down(22,40),up(22),up(42)], tap(0x2B)),
    "navigation-slash-is-text": (
        select_layer(34)+[down(36,40),up(36)],tap(0x38)),
    "fine-release-restores-navigation": (
        [down(45,240),down(22,40),down(31,40),up(31),up(22),
         down(31,40),up(31),up(45),down(31,40),up(31)],
        tap(0x25)+tap(0x1F)+tap(0x27)),
    "fine-navigation-released-first": (
        [down(45,240),down(22,40),up(45),down(31,40),up(31),
         up(22),down(31,40),up(31)],tap(0x25)+tap(0x27)),
    "fine-bottom-row-is-text": (
        select_layer(34)+[down(22,40)]+
        [e for pos in (32,33,34,35,36) for e in (down(pos,40),up(pos))]+[up(22)],
        tap(0x11)+tap(0x10)+tap(0x36)+tap(0x37)+tap(0x38)),
})


CASES["arrows-formula-with-space"] = (
    [down(42,240), down(1,30), up(1), down(45,40), up(45),
     down(2,40), up(2), up(42)], tap(0x1E)+tap(0x2C)+tap(0x1F))
CASES["arrows-immediate-symbol-and-return"] = (
    [down(42,240), down(45,20), down(1,30), up(1), up(45),
     down(1,30), up(1), up(42)], tap(0x1E,2)+tap(0x1E))


def main():
    # Remove obsolete generated fixtures after a case is renamed. Preserve
    # downloaded build logs and any other files in the same directories.
    if ROOT.exists():
        for folder in ROOT.iterdir():
            if folder.is_dir() and folder.name not in CASES:
                for filename in ("native_sim.keymap", "native_sim.conf",
                                 "events.patterns", "keycode_events.snapshot"):
                    (folder / filename).unlink(missing_ok=True)
    for name, (events, expected) in CASES.items():
        held = set()
        for kind, pos, delay in events:
            assert 0 <= pos < 50 and delay > 0, name
            if kind == "PRESS":
                assert pos not in held, (name, "duplicate press", pos)
                held.add(pos)
            else:
                assert pos in held, (name, "unmatched release", pos)
                held.remove(pos)
        assert not held, (name, "keys left held", held)
        folder = ROOT / name
        folder.mkdir(parents=True, exist_ok=True)
        # The final delay lets queued releases/log messages drain before exit.
        events = events[:-1] + [(events[-1][0], events[-1][1], 500)]
        sequence = "\n".join(
            f"    ZMK_MOCK_{kind}({pos // 10},{pos % 10},{delay})"
            for kind, pos, delay in events)
        (folder / "native_sim.keymap").write_text(
            '#include "../../fixture.dtsi"\n&kscan { events = <\n' + sequence + '\n>; };\n')
        (folder / "native_sim.conf").write_text(
            'CONFIG_ZMK_POINTING=y\nCONFIG_ZMK_BLE=n\nCONFIG_GPIO=n\n')
        (folder / "events.patterns").write_text('s/.*hid_listener_keycode_//p\n')
        (folder / "keycode_events.snapshot").write_text("\n".join(expected) + "\n")
    print(f"Generated {len(CASES)} ZMK event regression cases")


if __name__ == "__main__":
    main()
