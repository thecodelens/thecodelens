"""Daily update for the profile README: the 240-day progress card and the "today" line.

Runs in GitHub Actions (see .github/workflows/readme.yml). No dependencies.
"""
import datetime as dt
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
EPISODES = json.loads((ROOT / "scripts" / "episodes.json").read_text(encoding="utf-8"))
START = dt.date(2026, 12, 27)
PKT = dt.timezone(dt.timedelta(hours=5))
SITE = "https://thecodelens.github.io"

today = dt.datetime.now(PKT).date()
day = max(0, min(240, (today - START).days + 1))
ep = EPISODES[day - 1] if day else None

TRACKS = [
    ("cloud-computing", "Cloud Fundamentals", "#ffb020", 1),
    ("aws", "AWS", "#ff9900", 61),
    ("azure", "Microsoft Azure", "#38bdf8", 121),
    ("google-cloud", "Google Cloud", "#34d399", 181),
]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card() -> str:
    rows = []
    y = 104
    for _tid, name, color, first in TRACKS:
        done = max(0, min(60, day - first + 1))
        w = int(560 * done / 60)
        rows.append(
            f'<text x="32" y="{y}" class="l">{esc(name)}</text>'
            f'<rect x="230" y="{y - 14}" width="560" height="16" rx="8" fill="#1a2847"/>'
            f'<rect x="230" y="{y - 14}" width="{w}" height="16" rx="8" fill="{color}"/>'
            f'<text x="808" y="{y}" class="v">{done}/60</text>'
        )
        y += 40
    pct = round(day / 240 * 100)
    title = esc(ep["title"]) if ep else "Starting 27 December 2026"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="262" viewBox="0 0 880 262" role="img" aria-label="Day {day} of 240">
<style>.t{{font:800 26px 'Segoe UI',Ubuntu,Arial,sans-serif;fill:#e8edf7}}.s{{font:15px 'Segoe UI',Ubuntu,Arial,sans-serif;fill:#9aa6c0}}
.l{{font:600 16px 'Segoe UI',Ubuntu,Arial,sans-serif;fill:#e8edf7}}.v{{font:600 15px Consolas,monospace;fill:#9aa6c0}}
.big{{font:800 44px 'Segoe UI',Ubuntu,Arial,sans-serif;fill:#ffb020}}</style>
<rect width="880" height="262" rx="18" fill="#0b1426" stroke="#24345a"/>
<text x="32" y="48" class="t">240-day cloud series</text>
<text x="32" y="72" class="s">Today: {title}</text>
<text x="848" y="58" text-anchor="end" class="big">Day {day}</text>
<text x="848" y="80" text-anchor="end" class="s">{day} of 240 episodes</text>
{''.join(rows)}
</svg>'''


(ROOT / "assets" / "progress.svg").write_text(card(), encoding="utf-8")

readme = ROOT / "README.md"
text = readme.read_text(encoding="utf-8")
if ep:
    line = (f"📅 **Day {day} of 240** · {ep['playlist']}, Episode {ep['ep']}: "
            f"[**{ep['title']}**]({SITE}/{ep['track']}/{ep['slug']})")
else:
    line = "📅 **The 240-day series starts on 27 December 2026.**"
text = re.sub(r"(<!-- DAY:START -->).*?(<!-- DAY:END -->)", rf"\1\n{line}\n\2", text, flags=re.S)
readme.write_text(text, encoding="utf-8")
print(line)
