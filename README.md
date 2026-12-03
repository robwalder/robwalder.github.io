# robwalder.com (Pelican + GitHub Pages)

Static rebuild of the old Squarespace site. Content was copied from the live site on 2026-12-02.

## Build and preview on your computer
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pelican content -s pelicanconf.py -o output -l   # opens http://localhost:8000
```

## Layout
- `content/pages/about.md`: home page (`/`). `/about` redirects to `/`.
- `content/pages/publications.md`: `/publications/`.
- `content/images/profile-photo.png`: the one site image.
- `theme/`: small custom theme (`templates/`, `static/css/style.css`).
- `.github/workflows/pages.yml`: builds with `publishconf.py` and deploys on every push to `main`.

## Steps to go live (in order)
1. Create a **public** repo on GitHub named `robwalder.github.io` (GitHub Free serves Pages only from public repos).
2. Push this folder to it:
   ```bash
   cd robwalder-pelican
   git init -b main && git add . && git commit -m "Pelican site"
   git remote add origin https://github.com/robwalder/robwalder.github.io.git
   git push -u origin main
   ```
3. In the repo, open **Settings > Pages**. Set **Source** to **GitHub Actions**.
4. Open the **Actions** tab. Wait for "Deploy site to GitHub Pages" to pass. Check https://robwalder.github.io.
5. In GitHub, open your profile **Settings > Pages**. Add `robwalder.com` as a verified domain. Add the TXT record it gives you at Squarespace Domains (step 7). Click **Verify**.
6. In the repo **Settings > Pages**, set **Custom domain** to `robwalder.com` and save.
7. In Squarespace Domains > robwalder.com > DNS: take a screenshot first, then delete the **Squarespace Defaults** records. Keep any MX, email and other custom records. Add:

   | Type | Host | Value |
   |---|---|---|
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | AAAA | @ | 2606:50c0:8000::153 |
   | AAAA | @ | 2606:50c0:8001::153 |
   | AAAA | @ | 2606:50c0:8002::153 |
   | AAAA | @ | 2606:50c0:8003::153 |
   | CNAME | www | robwalder.github.io |
   | TXT | _github-pages-challenge-robwalder | (code from step 5) |

8. Wait for the DNS check in repo **Settings > Pages** to pass. Then tick **Enforce HTTPS** (the certificate can take up to 1 hour; the box can take up to 24 hours to appear).

Note: the `CNAME` file in `content/extra` is a backup only. With an Actions deploy, GitHub uses the Custom domain setting from step 6.

Sources: GitHub Docs, "Managing a custom domain for your GitHub Pages site" and "Verifying your custom domain for GitHub Pages" (docs.github.com); Pelican 4.12 docs (docs.getpelican.com).
