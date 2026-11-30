# Deploying and publishing

## What Netlify does

Netlify builds the site from the `main` branch. Its build command, in `netlify.toml`, runs three steps.

```bash
python3 scripts/build_site.py && python3 scripts/stamp.py && python3 scripts/stage_site.py _site
```

`build_site.py` writes every page from its source, which changes nothing when the committed pages are current. `stamp.py` gives every file a page loads its `?v=` address. `stage_site.py` copies only the public files into `_site`, and only `_site` is published.

## Building is separate from publishing

Auto-publishing is locked on the site. A merge to `main` builds a deploy, and nothing goes live until a build is published. The "Publish locked sites" workflow in the Democracy-by-Design repository (`tools/publish-locked.py`) publishes the newest build of every locked site on the Netlify team once a day at 20:00 IST. A change merged in the morning therefore goes live that evening.

To publish at once, run that workflow by hand for this site. Do it only when the owner asks for a change to go live.

## Batch the work

Every merge to `main` is a production build, and a build costs money. Gather a day's work, open one pull request and merge it once. On a day when several states publish final rolls, record them all and merge them together.

## Before merging

Run the checks in [Checks and CI](checks-and-ci.md). CI runs them too, and a pull request should not be merged while CI is red.

## Checking that a change is live

After the evening publish, open the changed page on offtheroll.in and look for something the change added. A page that still shows the old content has not been published yet.

## Local preview

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. A local server does not send the headers in `netlify.toml`, so the Content-Security-Policy and the frame rules are not applied locally.

## Rebuilding the reports

`scripts/reports/build.sh` rebuilds the PDF reports, the online reports and the slides. It needs python-docx, matplotlib, Pillow, playwright-core with a Chromium, and pptxgenjs. Some reports are printed from the site's own pages, so the site must be served locally while it runs. The script's header lists what it needs.
