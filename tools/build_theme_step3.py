"""Generate a standalone Step 3 from the pinned v2 slim markup and published art."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "release/2.0.0/shared.liquid"
OUT = ROOT / "post-v2/shared.liquid"
BANDS = "bundled coat jacket sweater tee_pants tee_shorts heat extreme_heat".split()
SLUGS = {f"{b}_{w}" for b in BANDS for w in ("dry", "rain", "dry_sun")}
SLUGS.update(f"{b}_snow" for b in BANDS[:3])


def inventory(source, directory):
    names = {p.stem for p in directory.glob("*.png") if p.is_file() and p.stat().st_size}
    themes = sorted(set(re.findall(r"assign active_theme = '([a-z]+)'", source)))
    return {t: {s for s in SLUGS if f"{t}_{s}" in names} for t in themes}


def selector(base, sunny):
    return """{%- assign selected = BASE -%}
{%- if SUNNY and BASE contains '_dry' -%}
  {%- assign selected = BASE | append: '_sun' -%}
{%- endif -%}
{%- if active_theme != '' and is_error == false -%}
  {%- assign exact_key = ',' | append: selected | append: ',' -%}
  {%- assign base_key = ',' | append: BASE | append: ',' -%}
  {%- if theme_whitelist contains exact_key -%}
    {%- assign selected = active_theme | append: '_' | append: selected -%}
  {%- elsif theme_whitelist contains base_key -%}
    {%- assign selected = active_theme | append: '_' | append: BASE -%}
  {%- endif -%}
{%- endif -%}
""".replace("BASE", base).replace("SUNNY", sunny)


def build(source, art):
    # Keep both the pinned release and its legacy bridge byte-for-byte intact.
    def span(start, end, replacement):
        nonlocal source
        if source.count(start) != 1:
            raise ValueError(f"Unexpected v2 markup at {start}")
        a = source.index(start)
        source = source[:a] + replacement + source[source.index(end, a):]

    key = "{%- assign theme_whitelist = '' -%}"
    rules = [key]
    for theme, slugs in sorted(art.items()):
        if slugs:
            csv = "," + ",".join(sorted(slugs)) + ","
            rules.extend(["{%- if active_theme == '" + theme + "' -%}",
                          "{%- assign theme_whitelist = '" + csv + "' -%}",
                          "{%- endif -%}"])
    if source.count(key) != 1:
        raise ValueError("Unexpected theme configuration")
    source = source.replace(key, "\n".join(rules))
    span("{%- assign sprite_slug = weather_slug -%}", "{%- if is_error -%}",
         selector("weather_slug", "sunny_now") + "{%- assign sprite_slug = selected -%}\n")
    span("{%- if sunny_now and precip_suffix", "{%- assign sprite_url = sprite_base_url", "")
    span("{%- assign panel_slugs = panel_slugs | append: plain", "{%- endfor -%}",
         selector("plain", "use_sun") +
         "{%- assign panel_slugs = panel_slugs | append: selected -%}\n  ")
    if len(source.encode()) >= 100000:
        raise ValueError("Shared markup exceeds 100 KB")
    return source


if __name__ == "__main__":
    source = BASE.read_text()
    art = inventory(source, ROOT / "sprites")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(build(source, art))
    print(OUT, OUT.stat().st_size, {t: len(s) for t, s in art.items()})
    # Preview today with live weather, without changing the production calendar.
    preview = OUT.read_text().replace("/refs/heads/main/sprites/", "/refs/heads/beta/sprites/")
    key = "{%- assign theme_whitelist = '' -%}"
    preview = preview.replace(key, "{%- assign active_theme = 'xmas' -%}\n" + key)
    OUT.with_name("preview-xmas.liquid").write_text(
        "{%- comment -%}BETA ONLY. Christmas forced every day.{%- endcomment -%}\n" + preview)
