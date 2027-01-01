nicolasvaughan.org
==================

My personal and academic site, at <https://nicolasvaughan.org>. I made it
with the static site generator [Jekyll](https://jekyllrb.com/) (4.4),
starting from a theme by [Steven V. Miller](https://github.com/svmiller).


Four languages
--------------

Every page is in English, Spanish (`es/`), Medieval Latin (`la/`) and
Middle English (`me/`). The Latin is written with the medieval letters
(long ſ, u and v by their place, e for ae) and the Middle English is
Chaucer's, with þ, ȝ and ſ; both try to use native words, not borrowed
ones. A change to one page is made in the four of them.

- The pages of one subject share a `ref` in their front matter, and
  `_includes/lang-vars.html` finds the language of a page by its address
  (`/es/…`, `/la/…`, `/me/…`, the rest English) and its versions in the
  other languages by that `ref`.
- The words of the interface (menus, buttons, labels) are in
  `_data/i18n.yml`; the menu itself in `_data/menu.yml`.
- The language menu remembers the reader's choice in the browser
  (`localStorage`, key `lang`), and a reader coming from outside the site
  is taken to that language.


Building it and looking at it
-----------------------------

It needs Ruby and Bundler; the gems go into `vendor/bundle`
(`.bundle/config`).

    bundle install
    bundle exec jekyll serve          # http://localhost:4000

`jekyll serve` does not read `_config.yml` again after a change to it:
it has to be started again.


Acronyms in small capitals
--------------------------

Acronyms (HTML, XSLT, TEI...) are written in the sources with ordinary
capitals. When the site is built, `_plugins/acronyms.rb` finds them in the
text of every page, in the four languages, and puts them in
`<span class="acronym">`, which `_sass/_base.scss` shows in small
capitals. It leaves alone code, Roman numerals, names with small letters
too (macOS, PyMuPDF) and the words of its list `NOT_ACRONYMS` (README,
WORDS, PATH...); a new word in capitals that is not an acronym goes
there. `jekyll serve` has to be started again after a change to it.


Publishing
----------

A push to `master` publishes the site: GitHub Actions
(`.github/workflows/pages.yml`) builds it with the Gemfile's Jekyll and
deploys it to GitHub Pages. It is also built again on 1 January, so that
the year in the footer changes.


The versions of my programs
---------------------------

The Coding page (`coding.md`), the page of the music programs
(`coding-audio.md`) and the detail pages (`coding/*.md`), with their
Spanish, Latin and Middle English pairs, give the version of each program.
`tools/update_versions.py` keeps them current from the latest releases on
GitHub (and the Visual Studio Marketplace, for Schematron Validator):

    python3 tools/update_versions.py          # update, build, commit and push
    python3 tools/update_versions.py -n       # only say what would change
    python3 tools/update_versions.py --no-push
    python3 tools/update_versions.py --no-commit

It writes the version on each entry, and the version with its date in
the facts box of each detail page, in the date format of each language.
Then it builds the site, commits the pages it changed (with any version
edits already waiting in them) and pushes them. If the site does not
build, nothing is committed.

The history at the end of a detail page is prose, so I write it myself:
the script warns when a page's history has no line for its newest
version. A correction release (2.4.0 to 2.4.1, only the last number
changes) needs no new line: the script widens the newest one instead
(“2.4.0–2.4.1”, “14–15 Dec.”). It also reminds me to look at the
description of each program whose version changed. `--add-repo` and
`--remove-repo` change which repositories it checks (kept in
`tools/update_versions.json`). It needs Python 3.14 or later and `gh`.


Accessibility
-------------

The pages keep one `h1` and no skipped heading levels; links and buttons
that show only an icon have a text for screen readers (the class
`.visually-hidden`); pictures have a description, and a linked picture
says first where it leads; the colours of both themes, light and dark,
have a contrast of at least 6:1. To check a page with Lighthouse, serve
the built site and run

    cd _site && python3 -m http.server 8765 &
    npx -y lighthouse@12 http://localhost:8765/ --only-categories=accessibility \
        --chrome-flags="--headless=new --no-sandbox"

(`--force-dark-mode` among the Chrome flags for the dark theme). In
December 2026 every page I tested had 100. Screen readers still read ſ,
þ and ȝ badly; that comes with the Latin and Middle English pages.


Credits and licences
--------------------

The theme is © 2017 Steven V. Miller, under the MIT License (`LICENSE`).
The site uses [Junicode 2](https://github.com/psb1558/Junicode-font)
(version 2.226), by Peter S. Baker, under the SIL Open Font License 1.1:
its web fonts (the variable WOFF2 files, roman and italic) are copied
unchanged into `fonts/junicode/`, with the licence (`OFL.txt`).

Nicolás Vaughan, nicolasvaughan@proton.me
