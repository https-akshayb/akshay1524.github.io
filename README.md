# Akshay's portfolio

The GitHub Pages site is the portfolio and canonical hub at **https://akshay1524.me**. It links to the WordPress writing archive at [akshay1524.wordpress.com](https://akshay1524.wordpress.com).

## Publishing

The site is plain static HTML. `CNAME` configures the GitHub Pages custom domain. In Cloudflare, configure the `.me` zone with GitHub Pages A records for `@` (`185.199.108.153`, `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`) and a DNS-only CNAME from `www` to `akshay1524.github.io`. Add `akshay1524.me` as the repository's Pages custom domain and enable HTTPS after DNS verification.

The `.tech` domain is not configured in this repository. To use it as a redirect, create a Cloudflare 301 redirect to `https://akshay1524.me/$1`, preserving the path and query string. Keep any project subdomains as separate DNS records/rules. Nameservers and redirect rules must be set in the registrar and Cloudflare accounts.

The daily **Update WordPress articles** workflow reads `https://akshay1524.wordpress.com/feed/` and refreshes `articles.json`. It can also be run manually from GitHub Actions.

## WordPress cross-link

Add a **Portfolio & Projects** navigation link in WordPress pointing to `https://akshay1524.me` and include the reciprocal `rel="me"` link in the WordPress site header. The portfolio links to the writing archive with `rel="me"`. WordPress navigation and theme changes must be made in the WordPress account.

Add a CV PDF and verified profile/project URLs when available; this repository does not contain those files or links.