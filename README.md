# justinburger.com

My personal site: projects, a blog and links. Plain static HTML built with
[Hugo](https://gohugo.io). No JavaScript framework, no trackers, no cookies.

## Run it locally

```sh
brew install hugo
hugo server
```

Open <http://localhost:1313>. Pages reload as files change. Add `-D` to see drafts.

## Write a blog post

```sh
hugo new content blog/my-post-title/index.md
```

Write Markdown under the front matter. Pictures go in the same folder and are
referenced by file name: `![What the picture shows](photo.jpg)`. They are
resized and converted to WebP at build time. Set `draft: false` (or delete
the line) to publish.

## Add a project

```sh
hugo new content projects/my-project/index.md
```

| Front matter | What it does |
|---|---|
| `title`, `summary` | Shown on the card and at the top of the page |
| `repo` | Name of the GitHub repository. Language, license, last update, stars and topics are pulled from it |
| `image` | A picture in the same folder for the card. `imageFit: "contain"` shows all of it instead of cropping |
| `weight` | Order on the page, lowest first |
| `links` | Extra buttons: a list of `name` and `url` |

A project does not need a repository. Leave `repo` out and it is a page like any other.

## The GitHub list

`scripts/fetch_repos.py` asks the GitHub API for my public repositories and
writes `data/repos.json`. The templates read that file.

```sh
python3 scripts/fetch_repos.py
```

Forks are left out, and so are repositories with no push in the last 24
months. To change either, or to hide a repository, edit `[params.projects]`
in `hugo.toml`.

## Everything else

| To change | Edit |
|---|---|
| Headline, intro facts, description | `hugo.toml` |
| The intro paragraph | `content/_index.md` |
| Links | `data/links.yaml` |
| Colours and type | the custom properties at the top of `assets/css/main.css` |
| Page structure | `layouts/` |

## Deploy

`.github/workflows/deploy.yml` builds the site and publishes it to GitHub
Pages on every push to `main`. It also runs once a day so the project list
stays current.

GitHub pauses scheduled runs in a public repository after 60 days without a
commit and sends an email first. Pushes still deploy. To resume the daily
run, open the Actions tab and press **Enable workflow**.

## Credits

Type: [Bricolage Grotesque](https://github.com/ateliertriay/bricolage) and
[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), both under the
SIL Open Font License. The licenses are in `static/fonts/`.
