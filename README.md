# Finite Element Fonda

Website of the **Finite Element Fonda**, a one-day, low-cost workshop on finite elements in Chile. Built with Jekyll and served by GitHub Pages.

## Run locally

```bash
bundle install
bundle exec jekyll serve
```

## Publish with GitHub Pages

Settings → Pages → Source: *Deploy from a branch*, branch `main`, folder `/ (root)`.
The site will be at `https://<user>.github.io/finite-element-fonda/`.
For a custom domain, add a `CNAME` file and set `baseurl: ""` in `_config.yml`.

## Add a new edition

1. Add an entry to `_data/editions.yml`.
2. Copy `editions/2027.md` to `editions/<year>.md` and change the year in the front matter and the two `assign` lines.
3. Create `_data/talks_<year>.yml` and `_data/participants_<year>.yml`.
4. Set `next_edition` in `_config.yml`.

## Registration and program

1. Create a Google Form for the edition (name, affiliation, email, student yes/no, talk title, abstract, "may we list your name on the website?").
2. Paste its link in `registration_url` in `_data/editions.yml`.
3. When registration closes, copy the accepted talks into `_data/talks_<year>.yml` and the consenting participants into `_data/participants_<year>.yml`. Never publish emails.
