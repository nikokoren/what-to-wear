# What to Wear 2.0.0

Built by `python3 tools/build_release.py 2.0.0 --date 2026-12-15`. Don't
edit these files by hand.

Before step 1: this branch merged to `main` (the drawings load from
`sprites/` on `main`), and the tag `v2.0.0` pushed, so the texts URL below
resolves. Check it in a browser: it should return JSON.

## Step 1: the markup

In TRMNL > Plugins > What to Wear (the original, not a fork):

1. **Shared markup:** `step1/shared.liquid`.
2. **Views:** `views/full.liquid`, `half_horizontal.liquid`,
   `half_vertical.liquid`, `quadrant.liquid` into their boxes.
3. **Form:** `settings.yaml`.

Don't touch the polling URL yet. Devices keep today's single URL and show
the 2.0 drawings with the old one-line wording, which this markup carries.
Force Refresh in the editor, check a screen, then give it a day to reach
installed devices.

## Step 2: the polling URL

Replace the Polling URL box with the two lines in `polling_urls.txt`,
weather first, texts second. Devices pick up the new wording, What to Wear
Next? and everything else in 2.0. Check on a real device that the words
appear.

## Step 3: the slim markup

Once devices are on both URLs (give it a day), paste `shared.liquid` into
the shared markup. Same output, without the old wording built in.

## Later text updates

New texts go out as a new tag and a new texts URL (`@v2.0.0` becomes
the next version), so markup and texts never drift apart.
