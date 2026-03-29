import json
import re
from pathlib import Path

QWERTY_TO_COLEMAK = {
  "q": "q",
  "w": "w",
  "e": "f",
  "r": "p",
  "t": "g",
  "y": "j",
  "u": "l",
  "i": "u",
  "o": "y",
  "p": ";",
  "a": "a",
  "s": "r",
  "d": "s",
  "f": "t",
  "g": "d",
  "h": "h",
  "j": "n",
  "k": "e",
  "l": "i",
  "z": "z",
  "x": "x",
  "c": "c",
  "v": "v",
  "b": "b",
  "n": "k",
  "m": "m",
  ";": "o",
}


def translate_key(key_str):
  parts = key_str.split(" ")
  translated_parts = []

  for part in parts:
    sub_parts = part.split("-")
    base_key = sub_parts[-1]

    if base_key in QWERTY_TO_COLEMAK:
      sub_parts[-1] = QWERTY_TO_COLEMAK[base_key]

    translated_parts.append("-".join(sub_parts))

  return " ".join(translated_parts)


def process_keymap(input_file, output_file):
  with Path(input_file).open("r") as f:
    raw_data = f.read()

  clean_data = re.sub(r"//.*?\n|/\*.*?\*/", "\n", raw_data, flags=re.S)
  clean_data = re.sub(r",\s*([\]}])", r"\1", clean_data)

  keymap = json.loads(clean_data)
  new_keymap = []

  for block in keymap:
    new_block = {"context": block.get("context", "")}

    if "use_key_equivalents" in block:
      new_block["use_key_equivalents"] = block["use_key_equivalents"]

    new_block["bindings"] = {}
    for key, action in block["bindings"].items():
      new_key = translate_key(key)
      new_block["bindings"][new_key] = action

    new_keymap.append(new_block)

  with Path(output_file).open("w") as f:
    json.dump(new_keymap, f, indent=2)

  print(f"Success! Translated keymap saved to {output_file}")


if __name__ == "__main__":
  process_keymap("zed_default_vim.json", "zed_colemak_vim.json")
