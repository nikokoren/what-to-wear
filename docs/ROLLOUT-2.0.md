# What to Wear 2.0.0 · Live upgrade

**Three sessions, about 24 hours apart.** Change the polling box exactly once, in session 2. Keep the existing published recipe so installed users can receive updates. The beta fork stays separate.

## Before touching TRMNL

- [ ] On GitHub, [compare beta into main](https://github.com/nikokoren/what-to-wear/compare/main...beta). Check that the release folder is included. Merge after checks pass. Confirm the files on main match [this build](https://github.com/nikokoren/what-to-wear/tree/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0).
- [ ] Create and push tag `v2.0.0` on that merged main commit. In GitHub’s Releases screen, choose Draft a new release, create the tag with main as target, and publish when ready. If the tag exists, verify it before proceeding. Never move an existing release tag.
- [ ] Open [English](https://cdn.jsdelivr.net/gh/nikokoren/what-to-wear@v2.0.0/release/2.0.0/lang/en.json) and [German](https://cdn.jsdelivr.net/gh/nikokoren/what-to-wear@v2.0.0/release/2.0.0/lang/de.json). Both must return the correct language as JSON. If either shows an error or HTML, stop. These links are checks only.
- [ ] In TRMNL → Plugins → What to Wear, open the original published recipe. Confirm one weather URL is in use. If two URLs are already present, identify the installed stage before editing.
- [ ] Save local copies of the old shared markup, all four views, form YAML and polling URL. Record the current settings and preview. Use an existing installation on a second account to check propagation. A fork will not receive these updates.

**How to paste** — Open each linked file in a new tab. Copy its entire contents. If GitHub shows a file page, choose Raw first. Click inside the matching TRMNL editor, select all, and paste over the old content. Keep indentation and Liquid braces intact. Never paste the file’s web address into the editor.

## 1 · Start with six replacements

Open the markup editor. Fill the five markup fields together before saving where possible. Then update the recipe’s custom form fields.

| Order | TRMNL destination | Copy this file |
|---|---|---|
| 1 | Shared markup | [Transitional shared markup](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/step1/shared.liquid) · begins with a comment containing “rollout step 1” |
| 2 | Full Screen | [full.liquid](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/views/full.liquid) |
| 3 | Half Horizontal · wide | [half_horizontal.liquid](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/views/half_horizontal.liquid) |
| 4 | Half Vertical · tall | [half_vertical.liquid](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/views/half_vertical.liquid) |
| 5 | Quadrant | [quadrant.liquid](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/views/quadrant.liquid) |
| 6 | Custom Fields / Form Fields · YAML editor | [settings.yaml](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/settings.yaml) · includes About, contact email and legacy coordinate fields |

**Leave the single polling URL exactly as it is.** Save and publish the recipe update. Force Refresh. On a configured location with Written forecast enabled, expect an outfit and the older wording. Tomorrow’s preview can wait until session 2. Check the views and confirm existing settings survived.

Record when published ______. Earliest session 2 ______ (+24 hours). Confirm an existing installation received the new layout. If anything is missing or shows 404, stay on one URL and investigate.

## 2 · After propagation, replace only the Polling URL box

Open the original recipe’s polling settings. Replace the whole box with [both lines from polling_urls.txt](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/polling_urls.txt) in one paste. Line 1 is weather and line 2 is language. Keep exactly one line break between them. Visual wrapping is fine. Leave the placeholders untouched.

```text
https://api.open-meteo.com/v1/forecast?latitude={{ lat_lon | split: ',' | first | strip | default: latitude }}&longitude={{ lat_lon | split: ',' | last | strip | default: longitude }}&hourly=temperature_2m,precipitation_probability,apparent_temperature,weather_code,sunshine_duration,is_day&current=temperature_2m,apparent_temperature,weather_code,is_day&forecast_days=2&timezone=auto
https://cdn.jsdelivr.net/gh/nikokoren/what-to-wear@v2.0.0/release/2.0.0/lang/{{ language | default: 'en' }}.json
```

Save the polling settings and Force Refresh. Leave the transitional shared markup, views and form in place. Check the weather is under `IDX_0` and language data under `IDX_1` if the payload is visible. With Written forecast on, confirm the new wording appears. Check the existing second installation too. A drawing by itself does not prove the texts arrived. Confirm another scheduled refresh succeeds.

Record when saved ______. Earliest session 3 ______ (+24 hours). If existing devices still use one URL, keep the transitional markup until that is resolved. Time alone does not confirm delivery.

## 3 · Once both feeds work on existing installations

Replace **only Shared markup** with [final shared.liquid](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/shared.liquid). Its first comment says “What to Wear, beta” because the release reuses the tested build. The file is 85,559 bytes. The step 1 file is 90,628 bytes.

Save and publish, then Force Refresh. With the same data and settings, outfits and wording should match session 2. Confirm all four views and the second installation. Keep both URLs, form, views and existing artwork in place.

## If something breaks

- **Session 1** — While still on one URL, restore the saved original markup, views and form if needed.
- **Session 2** — Check URL order, line breaks, location and both language links. If necessary, restore the single saved weather URL while keeping the transitional markup.
- **Session 3** — Restore [transitional shared markup](https://raw.githubusercontent.com/nikokoren/what-to-wear/dd112ecdbf09f4affe4cbea21ceb75648e922791/release/2.0.0/step1/shared.liquid) first, keeping both URLs. Confirm it has propagated before reverting the polling box.
- **Full rollback** — Only restore the original 1.x markup once the old single URL is working across installations. Old markup cannot read the two-feed payload.

## Optional notice for older forks after migration

The workflow starts idle. Merging it does not start the countdown. Wait until session 3 is complete and existing installations have refreshed successfully. This affects **anyone** still loading the old root outfit URLs. Their drawings will show the notice for 28 days. Cached screens may update later. Customized forks can keep their outfits using the [legacy instructions](../legacy/v1/README.md).

1. Once this workflow is on the default branch, open [Actions → Legacy refork notice](https://github.com/nikokoren/what-to-wear/actions/workflows/refork.yml). Choose **Run workflow** and select **main**. Other branches skip the job.
2. Run **preview** first. Open the run log and review the 58 names. Confirm Actions can push to main under your repository rules. Preview checks the files without writing to main.
3. After migration, run **start** once. Check the successful commit and the UTC due time in `.github/refork-state.json` on main. Seven days later the next scheduled check replaces the drawings. Restoration is due 28 days after the replacement run. Checks run every six hours at minute 37 UTC and can be delayed by GitHub.
4. To stop the countdown choose **cancel**. To skip the wait choose **activate**. To end an active notice immediately choose **restore**. Cancellation and restoration remove the state file and leave scheduling idle. Do not disable the workflow while the notice is visible.
5. Check the run and main commit after each transition. If a scheduled push fails, review the run log. A rejected push leaves main unchanged. Scheduled checks retry due transitions. Resolve unexpected file changes before retrying. Confirm the restore commit and absence of the state file before considering the notice finished.

The [file list](../tools/refork-files.sha256) covers only legacy outfit PNGs. The workflow verifies the reviewed notice and archived originals by SHA-256. It leaves 404.png, refork.png, sprites/, legacy/ and release/ unchanged. Run `python3 tools/test_refork.py` to simulate the entire lifecycle in a temporary Git repository.
