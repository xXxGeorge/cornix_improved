#!/usr/bin/env python3
"""Cheap structural checks; native ZMK tests remain the behavioral authority."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
behaviors = (ROOT / "config/includes/kanata-behaviors.dtsi").read_text()
# These declarations are direct children of /behaviors. Labels and node
# names must both be unique; distinct labels do not permit duplicate nodes.
declarations = re.findall(r"^\s+(\w+):\s+([\w-]+)\s*\{", behaviors, re.M)
for column, description in [(0, "behavior label"), (1, "behavior node name")]:
    names = [entry[column] for entry in declarations]
    assert len(names) == len(set(names)), f"Duplicate {description}: {names}"
keymap = (ROOT / "config/cornix.keymap").read_text()
positions = (ROOT / "config/includes/cornix54.h").read_text()
layout = (ROOT / "boards/jzf/cornix/cornix-layouts.dtsi").read_text()
mapping = re.search(r"map\s*=\s*<(.*?)>;", layout, re.S).group(1)
count = len(re.findall(r"\bRC\(", mapping))
assert count == 50, f"Review migration: physical layout now has {count} positions"

layers = re.findall(r"layer(\d+)\s*\{(.*?)\n\s*\};", keymap, re.S)
assert [int(n) for n, _ in layers] == list(range(10))
for number, body in layers:
    bindings = re.search(r"\bbindings\s*=\s*<(.*?)>;", body, re.S).group(1)
    assert bindings.count("&") == count, f"Layer {number} has wrong binding count"

# Layer order determines precedence; validate names and symbolic IDs together.
expected_layers = [
    ("BASE", "Base"), ("ARROWS", "Arrows"), ("NAV", "Navigation"), ("SYM", "Symbols"),
    ("ORIGIN", "Origin"), ("NUM", "Number"), ("MOUSE", "Mouse"), ("FN", "Function"), ("MOUSE_FINE", "Mouse Fine"),
    ("BT", "Bluetooth and Layers"),
]
timing = (ROOT / "config/includes/kanata-timing.h").read_text()
for required in ("BASE_TOP_COMBO_TERM", "LAYER_TOP_COMBO_TERM", "COMBO_IDLE"):
    assert re.search(rf"^#define {required} \d+$", timing, re.M), required
layer_keys = {}
for (number, body), (symbol, name) in zip(layers, expected_layers):
    assert f'display-name = "{name}"' in body
    assert re.search(rf"^#define {symbol} {number}$", timing, re.M)
    layer_keys[symbol] = [v.strip() for v in re.findall(
        r"&[^&]+", re.search(r"\bbindings\s*=\s*<(.*?)>;", body, re.S)[1])]
assert all(k.startswith("&kp ") or (i == 40 and k == "&mo BT") for i, k in enumerate(layer_keys["ORIGIN"]))
assert layer_keys["ORIGIN"][38:41] == ["&kp LCTRL", "&kp LALT", "&mo BT"]
assert layer_keys["ORIGIN"][42] == "&kp LGUI"
assert layer_keys["ARROWS"][23] == layer_keys["SYM"][23] == "&word"
assert "bindings = <&kp CAPSLOCK>, <&caps_word>;" in behaviors
assert "if-layers = <ARROWS NAV>; then-layer = <SYM>;" in keymap
assert "MOUSE_FAST" not in keymap + timing
for i, (symbol, _) in enumerate(expected_layers):
    assert layer_keys[symbol][31] == f"&kp N{i}", "Right encoder must output layer number"
assert layer_keys["NAV"][36] == "&kp FSLH"
assert layer_keys["ARROWS"][22] == "&kp TAB"
assert all(a == b for i, (a, b) in enumerate(zip(layer_keys["NAV"], layer_keys["MOUSE_FINE"])) if i != 31), "Fine must retain Navigation bindings"
assert layer_keys["NAV"][22:24] == ["&mo MOUSE_FINE", "&trans"]
assert [layer_keys["BT"][i] for i in (18,33,34,35,19,20,21,7)] == [
    "&to BASE", "&to ARROWS", "&to NAV", "&select_symbols", "&to ORIGIN", "&to NUM", "&to MOUSE", "&to FN"]
assert layer_keys["NAV"][18:22] == [
    "&mmv MOVE_X(-1200)", "&mmv MOVE_Y(800)",
    "&mmv MOVE_Y(-800)", "&mmv MOVE_X(1200)"]
assert [layer_keys["NAV"][i] for i in (3,14,15,16)] == [
    "&kscroll MOVE_Y(-100)", "&kscroll MOVE_X(-100)",
    "&kscroll MOVE_Y(100)", "&kscroll MOVE_X(100)"]
for node, period in [("&mmv",10), ("kscroll: kanata_scroll",90)]:
    body = re.search(re.escape(node) + r"\s*\{(.*?)\};", keymap, re.S)[1]
    for prop, value in [("trigger-period-ms",period), ("delay-ms",0),
                        ("time-to-max-speed-ms",0), ("acceleration-exponent",0)]:
        assert re.search(rf"{prop}\s*=\s*<{value}>;", body), (node,prop)
assert "input-processors = <&zip_scroll_scaler 1 3>;" in keymap
assert "input-processors = <&zip_x_scaler 1 6>, <&zip_y_scaler 1 4>;" in keymap
# Exact per-tick arithmetic, before host acceleration/transport effects.
assert 1200 * 10 / 1000 == 12 and 800 * 10 / 1000 == 8
assert 100 * 90 / 1000 / 3 == 3

labels = dict((name, int(value)) for name, value in re.findall(
    r"^#define\s+([LR][TMBHP]\d)\s+(\d+)", positions, re.M))
assert set(labels.values()) == set(range(count)), "Position labels must cover the matrix"
assert len(labels.values()) == len(set(labels.values())), "Aliased position labels"
assert all(0 <= value < count for value in labels.values()), "Position outside the matrix"
assert [labels[k] for k in ['LM3','LM2','RM1','RM2','RM3']] == [14,15,19,20,21]

combos = (ROOT / "config/includes/kanata-combos.dtsi").read_text()
assert not re.search(r'\bWIN\b', keymap + combos), 'Windows layer was removed'
assert 'slow-release;' not in combos, "Review release tests before enabling slow-release"
assert 'RM1 RM3' not in combos, "J+L must retain normal HRM/letter ordering"
assert not re.search(r'layers\s*=\s*<[^>]*\b(?:FN|BT)\b', combos)
assert 'zmk-helpers' not in keymap, "Native keymap should not require helper macros"
print(f"Checked {len(layers)} layers, {count} positions, and combo scope invariants")
