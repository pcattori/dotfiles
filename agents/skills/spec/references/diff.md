# Diffs

Render diffs with [diff.py](../scripts/diff.py) instead of writing diff HTML or
Markdown by hand. Pass the edits as JSON on stdin, in display order. The script
sorts them by file, numbers them S1, S2, and so on, titles each with its kind
from the file name (`Behavior › …`), and highlights changed words.

Number diffs continuing from the last ones you showed in the conversation,
recorded or proposed: if the last was S3, pass `--start 4`.

```sh
python3 scripts/diff.py --start 4 --out /tmp/diff.html <<'EOF'
[
  {"file": "/repo/spec/behavior.md", "label": "Place an order › Order lines",
   "check": "new",
   "old": "- **Placing an order requires at least one order line.**",
   "new": "- **Placing an order requires one to 50 order lines.**"},
  {"file": "/repo/spec/limits.md", "label": "Card payments only",
   "check": "new",
   "old": "",
   "new": "- **Only card payments are supported.**"}
]
EOF
```

- **One item per term, rule, or limit:** a line diff of a whole file can pair
  unrelated blocks. Label a term by its name, a rule by its capability and a
  short rule label (`Place an order › Order lines`), and a limit by a short
  name.
- **Exact text:** copy `old` and `new` exactly, including indentation. Leave
  `old` empty for an addition and `new` empty for a deletion.
- **Check:** use `"new"` for an edit already made and `"old"` for a proposed
  one. The script confirms that text is in the file. If a check fails, re-read
  the file and fix the text; don't drop the check.

Run the script from this skill's directory or by its full path. Show the HTML
file with an HTML renderer, searching for one if none is loaded, and measure
the page first if the renderer needs a height. Without a renderer, use
`--format md` and include the output.
