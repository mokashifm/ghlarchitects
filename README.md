# GHL Architects website

Static site. Edit `src/services.py` (service copy, and `LIVE` = which service pages are published), then run:

    cd src && python3 build2.py

Output goes to `site/`, which Cloudflare serves (see `wrangler.jsonc`). Push to `main` to deploy.
