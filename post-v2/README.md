# Themed artwork at v2 Step 3

Keep the v2.0.0 Step 1 markup, views, settings and Step 2 polling URLs.
After both feeds work on a device and the migration wait has elapsed,
use this folder's shared.liquid for Step 3 in TRMNL's Shared markup box.
If Step 3 is already live, replace only Shared markup.

For beta, add approved, flattened PNGs to sprites/ on beta. Merge them to main before production.
From a clean checkout of that revision with tools/requirements.txt installed, run

    python3 tools/build_theme_step3.py
    python3 tools/test_theme_step3.py

Check the printed counts. The build includes every matching nonempty file
for the seven scheduled themes. Keep drafts outside sprites/. Confirm that
the images load from main before pasting the rebuilt file. Repeat for
additions or removals. Replacing an image at the same path needs no rebuild.
The inventory is fixed at build time. Keep listed files available while
devices may still use the old markup.

For each outfit use the theme prefix followed by the regular filename.
On a sunny Christmas the order is xmas_coat_dry_sun.png, xmas_coat_dry.png,
then coat_dry_sun.png. Rain and snow require exact weather matches.
Today's main sprite and daytime panels use the same selection rule.
Tomorrow's separate evening preview retains the v2 behavior.

This builder targets the pinned release/2.0.0/shared.liquid only.
For rollback after migration paste that unmodified slim file.

## Christmas preview

Use preview-xmas.liquid only in a v2 beta fork's Shared markup box.
It loads sprites from beta and forces Christmas with the current weather.
The builder regenerates both files. After merging the artwork to main,
use shared.liquid for Step 3. It follows the calendar and loads from main.
