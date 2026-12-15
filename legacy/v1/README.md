# What to Wear · legacy backup

This is a repository backup. Before editing the published recipe, save its actual TRMNL form, views, shared markup and polling settings as well. The live recipe was edited by hand and may differ from GitHub.

## What is here

- [main](main/) preserves the recipe files from [2d4449a](https://github.com/nikokoren/what-to-wear/tree/2d4449a36822d62e83851a321e05025e068ec286). It includes config, both shared templates, all four views, language files, the fallback snapshot, every root PNG/JPG and the separate 27-file sprites directory. This revision already includes redesign work. The empty freezing_dry.png.png is preserved as found.
- [original](original/) preserves config, markup, views and language files from [0d9c33c](https://github.com/nikokoren/what-to-wear/tree/0d9c33cc397e7b89bb5f57af977d405db46ae626), immediately before the outfit ladder switched to the sprites directory. Both snapshots retain their historical URLs.
- [restore](restore/) is a single-feed reconstruction for a private fork. It uses the earlier transitional template with embedded wording. Both artwork URLs are pinned to 2d4449a so changes to the live root images cannot replace its drawings.

## Keep a customized 1.x fork

Back up the fork first. For a fork that still uses the original root filenames, change only its artwork base URL to the following, retaining the trailing slash. Leave its customizations intact.

```text
https://raw.githubusercontent.com/nikokoren/what-to-wear/2d4449a36822d62e83851a321e05025e068ec286/
```

If the error image has a separate URL, use the same base followed by 404.png. Force Refresh and check the artwork. Existing forks do not redirect automatically.

## Reconstruct an older recipe on a private test fork

1. Paste [settings.yaml](restore/settings.yaml) into the custom form editor and set a location.
2. Use [polling_url.txt](restore/polling_url.txt) as the sole weather URL.
3. Paste [shared.liquid](restore/shared.liquid) into Shared markup and each [view](restore/views/) into its matching editor.
4. Save, Force Refresh and check the location, artwork and forecast in both languages.

For production rollback, follow [the staged rollback instructions](../../docs/ROLLOUT-2.0.md) and use the live backup. Keep the original root paths available until the migration is complete.
