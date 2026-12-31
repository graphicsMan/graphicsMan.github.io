# graphicsman.github.io

Source of <https://graphicsman.github.io/>, built by GitHub Pages with Jekyll and the Minima
theme (dark skin).

Posts are Markdown files in `_posts/`, named `YYYY-MM-DD-title.md`. Give dispenso posts
`categories: dispenso`: they then appear on `/dispenso/` and in `/feed/dispenso.xml`. Images go
in `assets/images/`.

Preview locally (needs Ruby with its development headers, e.g. Debian's `ruby-dev`):

    bundle config set --local path vendor/bundle
    bundle install          # once; the Gemfile pins GitHub Pages' gems
    bundle exec jekyll serve --future --livereload

then open <http://localhost:4000>. `--future` shows posts dated after today.
