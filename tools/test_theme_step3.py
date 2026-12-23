"""Run with python3 tools/test_theme_step3.py after building."""
import json
from liquid import Environment
from build_release import render, screens
from check_sprites import BANDS, timestamp_for
from build_theme_step3 import BASE, ROOT, OUT, SLUGS, build, inventory, selector

source = BASE.read_text()
art = inventory(source, ROOT / "sprites")
assert OUT.read_text() == build(source, art)
assert len(SLUGS) == 27
build(source, dict.fromkeys(art, SLUGS))
env = Environment()
select = env.from_string(selector("plain", "use_sun") + "{{ selected }}")
for slug in SLUGS:
    base = slug.removesuffix("_sun")
    for available in (set(), {base}, {slug}, SLUGS):
        actual = select.render(active_theme="ny", is_error=False, plain=base,
                               use_sun=slug != base, theme_whitelist="," + ",".join(available) + ",")
        expected = "ny_" + slug if slug in available else "ny_" + base if base in available else slug
        assert actual == expected, (actual, expected)

texts = json.loads((BASE.parent / "lang/en.json").read_text())
cfg = dict(language="en", sarcasm_level="10", what_to_wear_next=True,
           lat_lon="48.2,16.4", show_bottom_bar="on")
for view in (BASE.parent / "views").glob("*.liquid"):
    before, after = [env.from_string(s + view.read_text()) for s in (source, OUT.read_text())]
    for screen in screens(n=10):
        args = (*screen, cfg, "indexed", texts)
        assert render(before, *args) == render(after, *args), view

# Exercise the release's real date and sunshine logic with synthetic artwork.
for available, prefix, suffix in [(SLUGS, "xmas_", "_sun"),
                                  ({"coat_dry"}, "xmas_", ""), (set(), "", "_sun")]:
    page = env.from_string(build(source, {"xmas": available}) +
                           "{{ sprite_slug }}|{{ panel_slugs }}")
    date = "2026-12-25"
    wx = dict(utc_offset_seconds=0, timezone="UTC", latitude=48,
              current=dict(time=date+"T10:00", temperature_2m=0, apparent_temperature=0,
                           weather_code=0, is_day=1),
              hourly=dict(time=[date+f"T{i:02}:00" for i in range(24)],
                          temperature_2m=[0]*24, apparent_temperature=[0]*24,
                          precipitation_probability=[0]*24, weather_code=[0]*24))
    result = page.render(IDX_0=wx, IDX_1=texts, trmnl=dict(plugin_settings=dict(custom_fields_values=cfg),
                         system=dict(timestamp_utc=1798192800), user=dict(utc_offset=0), device=dict(width=800)))
    expected = prefix + "coat_dry" + suffix
    assert result.strip() == expected + "|" + expected, repr(result[-120:])
print("Passed 27 variants, four release views and sunny Christmas fallback tests")


for preview in (False, True):
    markup = OUT.with_name("preview-xmas.liquid").read_text() if preview else OUT.read_text()
    branch = "beta" if preview else "main"
    assert f"/refs/heads/{branch}/sprites/" in markup
    page = env.from_string(markup + "{{ sprite_slug }}|{{ panel_slugs }}")
    for day in ("12-23", "12-24", "12-25", "12-26"):
        holiday = preview or day in ("12-24", "12-25")
        for slug in sorted(SLUGS):
            band, weather = next((b, slug[len(b)+1:]) for b in BANDS if slug.startswith(b + "_")
                                 and slug[len(b)+1:] in ("dry", "dry_sun", "rain", "snow"))
            temp = BANDS[band]
            code = dict(dry=3, dry_sun=0, rain=61, snow=73)[weather]
            date = "2026-" + day
            wx["current"].update(time=date+"T10:00", apparent_temperature=temp,
                                 temperature_2m=temp, weather_code=code)
            wx["hourly"].update(time=[date+f"T{i:02}:00" for i in range(24)],
                                apparent_temperature=[temp]*24, temperature_2m=[temp]*24,
                                weather_code=[code]*24)
            result = page.render(IDX_0=wx, IDX_1=texts, trmnl=dict(plugin_settings=dict(custom_fields_values=cfg),
                                 system=dict(timestamp_utc=timestamp_for(day)), user=dict(utc_offset=0),
                                 device=dict(width=800))).strip()
            available = art["xmas"] if holiday else set()
            match = next((s for s in (slug, slug.removesuffix("_sun")) if s in available), None)
            target = "xmas_" + match if match else slug
            assert result.split("|")[:2] == [target, target], (day, slug, result, target)
print("Passed Christmas and adjacent days for scheduled and beta markup")
