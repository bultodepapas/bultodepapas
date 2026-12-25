"""Rebuild the open-source contributions section in README.md.

Pull requests come from the public record that My-open-source-contributions
already syncs every week. Star counts come from the GitHub API; if it fails,
the last known count in stars.json is kept.
"""
import json
import os
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
README = ROOT.parent / "README.md"
STARS = ROOT / "stars.json"
SOURCE = ("https://raw.githubusercontent.com/bultodepapas/"
          "My-open-source-contributions/main/data/generated/github.json")
START, END = "<!-- contributions:start -->", "<!-- contributions:end -->"

PROJECTS = [
    {
        "name": "VoiceStudio",
        "owner": "debpalash",
        "main": "debpalash/VoiceStudio",
        "image": "assets/oss-voicestudio.webp",
        "alt": "VoiceStudio, a local AI voice studio",
        "about": "A local, open-source alternative to ElevenLabs.",
    },
    {
        "name": "EdgeTX",
        "owner": "EdgeTX",
        "main": "EdgeTX/edgetx",
        "image": "assets/oss-edgetx.webp",
        "alt": "EdgeTX, firmware for RC transmitters",
        "about": "The open-source firmware that runs on RC transmitters.",
    },
]

# Plain-language summaries. A pull request without one shows its own title.
SUMMARIES = {
    "debpalash/VoiceStudio#1528": "Replaced permanent admin keys with scoped sessions",
    "debpalash/VoiceStudio#1162": "Stopped audio-duration checks from hanging forever",
    "debpalash/VoiceStudio#1161": "Stopped broken EPUB files from producing garbage text",
    "EdgeTX/edgetx#7647": "Let Lua scripts read whether the touchscreen is active",
    "EdgeTX/edgetx-sdcard#285": "Added a widget that shows the trainer link status",
    "EdgeTX/edgetx#7611": "Fixed equality between floats and integers in Lua",
    "EdgeTX/edgetx#7613": "Made simulator number parsing independent of system language",
    "EdgeTX/lua-scripts#64": "Listed my Recovery QR widget, which finds a lost model by GPS",
    "EdgeTX/edgetx#7668": "One automation harness for testing the simulator's interface",
    "EdgeTX/edgetx#7612": "Correct units for Betaflight pitch and roll sensors",
}


def link(pr):
    title = pr["title"].replace("[", "(").replace("]", ")")
    text = SUMMARIES.get(f'{pr["repository"]}#{pr["number"]}', title)
    return f'[{text}]({pr["url"]})'


def refresh_stars(stars):
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for project in PROJECTS:
        url = "https://api.github.com/repos/" + project["main"]
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=30) as response:
                stars[project["main"]] = json.load(response)["stargazers_count"]
        except (OSError, KeyError, ValueError) as error:
            print(f"Keeping the last star count for {project['main']}: {error}")
    return stars


def short(count):
    if count < 1000:
        return str(count)
    if count < 10000:
        return f"{count / 1000:.1f}".removesuffix(".0") + "k"
    return f"{count // 1000}k"


def build(record, stars):
    outside = [c for c in record["contributions"] if c["scope"] != "own"]
    merged = [c for c in outside if c["status"] == "merged"]
    if not merged:
        raise ValueError("no merged upstream pull requests in the record")
    merged.sort(key=lambda c: c["additions"], reverse=True)
    lines = [f"{len(merged)} of my pull requests are merged into projects "
             "that other people run."]
    for project in PROJECTS:
        mine = [c for c in outside
                if c["repository"].split("/")[0] == project["owner"]]
        done = [c for c in merged if c in mine]
        review = [c for c in mine if c["status"] == "open" and not c["draft"]]
        url = "https://github.com/" + project["main"]
        lines += ["", f'<a href="{url}"><img src="{project["image"]}" '
                  f'alt="{project["alt"]}" width="100%"></a>', "",
                  f'**[{project["name"]}]({url})** · '
                  f'{short(stars[project["main"]])} stars · '
                  f'{len(done)} merged. {project["about"]}', ""]
        lines += [f"- {link(c)}" for c in done]
        if review:
            lines += ["", "In review: " + "; ".join(link(c) for c in review) + "."]
    known = {p["owner"] for p in PROJECTS}
    other = [c for c in merged if c["repository"].split("/")[0] not in known]
    if other:
        lines += ["", "**Other projects**", ""]
        lines += [f'- {link(c)} · {c["repository"]}' for c in other]
    lines += ["", "[See every pull request, including the ones that were closed]"
              "(https://bultodepapas.github.io/My-open-source-contributions/)"]
    return "\n".join(lines)


def main():
    if len(sys.argv) > 1:
        record = json.loads(pathlib.Path(sys.argv[1]).read_text("utf-8"))
    else:
        with urllib.request.urlopen(SOURCE, timeout=30) as response:
            record = json.load(response)
    stars = refresh_stars(json.loads(STARS.read_text("utf-8")))
    text = README.read_text("utf-8")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{build(record, stars)}\n{END}{tail}", "utf-8")
    STARS.write_text(json.dumps(stars, indent=2) + "\n", "utf-8")


if __name__ == "__main__":
    main()
