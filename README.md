# curiogen.github.io

Source for the CurioGen website: <https://curiogen.github.io> (not yet published).

CurioGen is an independent research and mentorship initiative.
*Research begins with curiosity.*

The site is a deliberately small [Quarto](https://quarto.org) website with four pages —
**Home, About, Projects, People** — built from Markdown pages, two YAML data files, two
listing templates and one SCSS theme. There is no custom JavaScript and nothing is loaded
from third-party servers (no web fonts, no CDNs).

## Architecture

CurioGen is an **umbrella initiative**. Every research project, paper or research software
package lives in **its own GitHub repository**, with its own code, data documentation,
notebooks, manuscript, figures, releases and (optionally) its own website.

This repository is only the central portfolio: it summarises projects and links out to
them. **Do not add project code, data, notebooks, figures or manuscript sources here.**

```
curiogen.github.io/
├── _quarto.yml                 Site configuration: navbar, footer, theme, resources
├── _variables.yml              Shared values used via {{< var ... >}} (GitHub org URL)
├── index.qmd                   Home: hero, what we do, featured research
├── about.qmd                   About: principles, research areas, collaboration, contact
├── projects/index.qmd          Projects: listing of data/projects.yml
├── people.qmd                  People: listing of data/people.yml
├── 404.qmd                     Not-found page
├── data/
│   ├── projects.yml            One entry per project  ← edit to add projects
│   └── people.yml              One entry per person   ← edit to add people
├── _templates/
│   ├── projects.ejs            Project card (home page and Projects page)
│   └── people.ejs              People list
├── assets/
│   ├── brand/                  Logo mark and wordmark (SVG)
│   ├── icons/                  "What we do" icons (SVG)
│   ├── illustrations/          Home page hero artwork (generated)
│   ├── img/projects/           Project thumbnails
│   └── scss/curiogen.scss      Theme: colours, typography, layout
├── scripts/
│   └── generate_illustrations.py   Regenerates the illustrative SVG artwork
├── .github/workflows/
│   └── publish.yml             GitHub Pages deployment (on push to main)
├── AGENTS.md                   Design and maintenance guidelines
└── README.md
```

Rendered output goes to `_site/` and the Quarto cache to `.quarto/`; both are git-ignored.

## Requirements

- Quarto 1.10.18 or later (`quarto --version`)
- Python 3 only if you want to regenerate the illustrations (standard library only)

## Local preview

```bash
quarto preview --port 4321 --no-browser
```

Then open <http://localhost:4321>. The preview re-renders when files change.

## Rendering

```bash
quarto render
```

The full site is written to `_site/`.

## Adding a project

1. Make sure the project has its own repository (and, optionally, its own website).
2. Add an entry to `data/projects.yml`:

   ```yaml
   - title: "Project title"
     featured: false                 # true to show it on the home page
     description: >-
       One or two plain sentences describing the question being explored.
     image: "/assets/img/projects/project-name.png"   # optional thumbnail
     image-alt: "What the thumbnail shows"
     image-illustrative: false       # true if artwork rather than a project figure
     contributors:
       - name: Full Name
       - name: Mentor Name
         role: mentor                # optional
     topics: [Network science, Geometry]
     website: "https://..."          # optional
     github: "https://github.com/curiogen/..."         # optional
     manuscript: "https://..."       # optional (preprint or paper)
   ```

3. Put any thumbnail in `assets/img/projects/` — ideally a real figure from the project,
   square, around 400 × 400 px (SVG, or optimised PNG/JPG).
4. Run `quarto preview` and check the Projects page (and the home page if `featured: true`).

Empty or missing fields — including links — are not shown. Entries appear in file order.

## Adding a person

Add an entry to `data/people.yml` with `title` (name) and, optionally, `credential`,
`website`, `github` and `orcid`. Initials are shown until an approved photograph is added
via `image`. Publish only details the person has approved.

## Adding technical content later

Pages can already contain figures (with numbered captions and cross-references), code,
tables and equations. No maths library is loaded by default; a page that uses equations
adds `html-math-method: mathjax` to its front matter.

## Illustrations

The hero artwork (a golden-angle phyllotaxis spiral) and the current project thumbnail
(a hyperbolic random graph) are generated, deterministic SVGs:

```bash
python3 scripts/generate_illustrations.py
```

They are illustrations of mathematical models, not research results. The project
thumbnail is labelled "Illustration" on the site (`image-illustrative: true`) and should be
replaced by a figure from the project when one is available.

## Deployment (not yet active)

`.github/workflows/publish.yml` renders the site and deploys it to GitHub Pages using
GitHub Actions whenever `main` is pushed (or when run manually).

To go live, after review:

1. Merge `dev/quarto-website` into `main`.
2. In the repository settings, open **Settings → Pages** and set **Source** to
   **GitHub Actions**.
3. Push to `main` (or run the workflow from the **Actions** tab).

Until step 2 is done, the workflow stops at "Configure Pages" and nothing is published.
