# Akshay's portfolio

This is a static GitHub Pages site. While custom domains are paused, the expected site URL is:

**https://https-akshayb.github.io/akshay1524.github.io/**

## Publishing

In the repository's **Settings → Pages**, choose **Deploy from a branch**, select `main` and `/(root)`, and save. `index.html` is at the repository root. No custom domain is configured in this repository.

Do not add `.me` or `.tech` DNS records or redirect rules yet. Remove any saved custom domain in **Settings → Pages** as well; those settings must be confirmed in GitHub and DNS provider accounts.

The daily **Update WordPress articles** workflow reads `https://akshay1524.wordpress.com/feed/` and refreshes `articles.json`. It can also be run manually from GitHub Actions.

The WordPress navigation and theme are managed in the WordPress account. Update any portfolio links there to use the default Pages URL above until custom domains are intentionally enabled.

Add a CV PDF and verified profile/project URLs when available; this repository does not contain those files or links.