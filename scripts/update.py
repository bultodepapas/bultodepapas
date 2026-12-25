"""Rebuild the merged pull request list in README.md.

Reads the public record that My-open-source-contributions already syncs every
week, so this needs no token and no third-party stats service.
"""
import json
import pathlib
import sys
import urllib.request

SOURCE = ("https://raw.githubusercontent.com/bultodepapas/"
          "My-open-source-contributions/main/data/generated/github.json")
README = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- merged:start -->", "<!-- merged:end -->"
SHOWN = 5

# Plain-language summaries. A pull request without one shows its own title.
SUMMARIES = {
    "debpalash/VoiceStudio#1528": "Replaced permanent admin keys with scoped sessions",
    "EdgeTX/edgetx#7647": "Let Lua scripts read whether the touchscreen is active",
    "EdgeTX/edgetx-sdcard#285": "Added a widget that shows the trainer link status",
    "EdgeTX/edgetx#7611": "Fixed equality between floats and integers in Lua",
    "EdgeTX/edgetx#7613": "Made simulator number parsing independent of system language",
    "EdgeTX/lua-scripts#64": "Listed my Recovery QR widget, which finds a lost model by GPS",
    "debpalash/VoiceStudio#1162": "Stopped audio-duration checks from hanging forever",
    "debpalash/VoiceStudio#1161": "Stopped broken EPUB files from producing garbage text",
}


def build(record):
    merged = [c for c in record["contributions"]
              if c["scope"] != "own" and c["status"] == "merged"]
    if not merged:
        raise ValueError("no merged upstream pull requests in the record")
    merged.sort(key=lambda c: c["mergedAt"], reverse=True)
    repos = len({c["repository"] for c in merged})
    lines = [f"{len(merged)} pull requests merged across {repos} repositories, "
             "including EdgeTX, the open-source firmware for RC transmitters. "
             "The latest:", ""]
    for c in merged[:SHOWN]:
        key = f'{c["repository"]}#{c["number"]}'
        text = SUMMARIES.get(key, c["title"].replace("[", "(").replace("]", ")"))
        lines.append(f'- [{text}]({c["url"]}) · {c["repository"]}')
    lines += ["", "[See the full record, including what was closed]"
              "(https://bultodepapas.github.io/My-open-source-contributions/)"]
    return "\n".join(lines)


def main():
    if len(sys.argv) > 1:
        record = json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8"))
    else:
        with urllib.request.urlopen(SOURCE, timeout=30) as response:
            record = json.load(response)
    text = README.read_text("utf-8")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{build(record)}\n{END}{tail}", "utf-8")


if __name__ == "__main__":
    main()
