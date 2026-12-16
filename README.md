# curiogen.github.io

Source for the CurioGen website: <https://curiogen.github.io> (not yet published).

CurioGen is an independent research and mentorship initiative founded by Arvind Iyer.
*Research begins with curiosity.*

The site is a small [Quarto](https://quarto.org) website: Markdown pages, two YAML data
files, two listing templates and one SCSS theme. There is no custom JavaScript and no
external fonts or CDNs.

## Architecture

CurioGen is an **umbrella initiative**. Every research project, paper or software
package lives in **its own GitHub repository**, with its own code, data documentation,
notebooks, manuscript, figures, releases and (optionally) its own Quarto website.

This repository is only the central portfolio and discovery site. It describes projects
briefly and links out to them. **Do not add project code, data, notebooks or manuscript
sources here.**

```
curiogen.github.io/
├── _quarto.yml              Site configuration: navbar, footer, theme
├── _variables.yml           Shared values (contact email, GitHub org) used via {{< var >}}
├── index.qmd                Home
├── about.qmd                About
├── projects/index.qmd       Projects (listing of data/projects.yml)
├── people.qmd               People (listing of data/people.yml)
├── mentorship.qmd           Mentorship, including the #contact section
├── notes/index.qmd          Research Notes (coming soon)
├── resources.qmd            Resources (coming soon)
├── 404.qmd                  Not-found page
├── data/
│   ├── projects.yml         One entry per project — edit this to add projects
│   └── people.yml           One entry per person
├── _templates/
│   ├── projects.ejs         Listing template for projects (home + projects page)
│   └── people.ejs           Listing template for people
├── assets/
│   ├── brand/               Logo mark and wordmark (SVG)
│   └── scss/curiogen.scss   Theme: colours, typography, layout rules
├── .github/workflows/
│   └── publish.yml          GitHub Pages deployment (on push to main)
├── AGENTS.md                Guidelines for maintainers and coding agents
└── README.md
```

Rendered output goes to `_site/` and the Quarto cache to `.quarto/`; both are git-ignored.

## Requirements

- Quarto 1.10.18 or later (`quarto --version`)

No R, Python or Node packages are required.

## Local preview

```bash
quarto preview
```

This renders the site, serves it at a local URL (printed in the terminal, e.g.
<http://localhost:4321>) and reloads the browser when files change. To pick the port and
skip opening a browser:

```bash
quarto preview --port 4321 --no-browser
```

## Rendering

```bash
quarto render
```

The full site is written to `_site/`. Open `_site/index.html` or serve the folder with any
static file server.

## Adding a project

1. Make sure the project has its own repository (and, optionally, its own website).
2. Add an entry to `data/projects.yml`:

   ```yaml
   - title: "Project title"
     provisional: false            # true while the wording is not final
     status: "Exploratory · in progress"
     featured: false               # true to show it on the home page
     description: >-
       One or two plain sentences describing the question being explored.
     areas: [Network science, Geometry]
     contributors:
       - name: Full Name
         role: Researcher
     image: "/assets/img/projects/project-name.png"   # optional
     image-alt: "Short description of the thumbnail"
     website: "https://..."        # optional
     github: "https://github.com/curiogen/..."         # optional
     manuscript: "https://..."     # optional (preprint or paper)
   ```

3. If you use a thumbnail, save it in `assets/img/projects/` (create the folder if needed).
   Keep it small (≈ 600 px wide, optimised PNG/JPG/SVG).
4. Run `quarto preview` and check the Projects page (and the home page if `featured: true`).

Empty links are hidden automatically. Entries appear in file order.

## Adding a person

Add an entry to `data/people.yml` with `title` (name), `role` and `group`. Add a short
`bio`, `image` or links only with the person's approval.

## Contact details and other shared values

Edit `_variables.yml`. The contact email is currently a placeholder.

## Deployment (not yet active)

`.github/workflows/publish.yml` renders the site and deploys it to GitHub Pages using
GitHub Actions whenever `main` is pushed (or when run manually).

To go live, after review:

1. Merge `dev/quarto-website` into `main`.
2. In the repository settings, open **Settings → Pages** and set **Source** to
   **GitHub Actions**.
3. Push to `main` (or run the workflow from the **Actions** tab).

Until step 2 is done, the workflow fails at "Configure Pages" and nothing is published.
`_site/` is never committed; GitHub Actions builds it.
