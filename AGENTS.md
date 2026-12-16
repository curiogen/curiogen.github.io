# AGENTS.md

Guidance for anyone — human or coding agent — maintaining the CurioGen website.
Read this before making changes. See `README.md` for commands and file layout.

## What this site is

CurioGen is an independent research and mentorship initiative founded by Arvind Iyer.
It is **not** a commercial organisation and **not** a formally established academic
laboratory. Guiding principles: **Curiosity, Research, Mentorship, Openness.**
Tagline: **Research begins with curiosity.**

Its interests are interdisciplinary — mathematics, computer science, network science,
computational geometry, biology, bioinformatics and beyond. Do not frame it as a
computational-biology group only.

## Architecture rules

1. **One project, one repository.** Every research project, paper or software package
   has its own GitHub repository (and optionally its own Quarto website). This repository
   only describes projects and links to them.
2. **Never add** project code, datasets, notebooks, figures, manuscript sources or
   per-project directories to this repository.
3. **Content lives in data, presentation in templates.**
   - Projects: `data/projects.yml` → `_templates/projects.ejs`
   - People: `data/people.yml` → `_templates/people.ejs`
   - Adding an entry must never require changes to templates, SCSS or page layout.
4. **Shared values** (contact email, GitHub org URL) live in `_variables.yml` and are
   used with `{{< var ... >}}`. Navbar and footer live in `_quarto.yml`.
5. **Native Quarto first.** Use Quarto features (listings, divs, grid classes, variables)
   before writing custom code. Avoid JavaScript, external fonts, CDNs and new
   dependencies. Site search is deliberately disabled.
6. **Source and output are separate.** `_site/` and `.quarto/` are build output and are
   git-ignored. Do not commit them. Deployment happens in GitHub Actions.

## Content principles

- **Accuracy over impression.** Never invent research findings, publications, funding,
  partnerships, biographies, affiliations, photographs, metrics or testimonials.
- **Do not inflate.** Describe CurioGen as small and early-stage. Avoid marketing language
  ("world-class", "cutting-edge", "leading").
- **Unknown information → visible placeholder,** not an invented value. Mark placeholders
  in YAML with a `# PLACEHOLDER` comment and use the `.cg-placeholder` class in pages.
- **People's details require their approval.** Entries marked `# PENDING APPROVAL`
  must be confirmed before the site is published.
- **Mentorship stays open.** Do not introduce rigid eligibility criteria, formal
  applications, recruitment programmes or promises of research opportunities unless
  explicitly decided by the founder.
- British spelling (organisation, programme, colour) and plain, short sentences.

## Design principles

Minimal, editorial, academic. Typography carries the design.

- **Typography:** system font stacks only — a serif (Charter / Cambria / Georgia) for
  headings, the system sans-serif for body text. No web fonts.
- **Palette** (defined at the top of `assets/scss/curiogen.scss`):
  - Ink `#212121`, muted `#5c6166`, hairlines `#e7e5e0`, white background.
  - Accent teal `#007a65` for links and active states (5.3:1 contrast on white).
  - Brand yellow `#ffd33c` and brand teal `#00b796` from the logo are **decorative only**
    (short rules, underlines). Never use them for text: they fail contrast on white.
- **Structure:** hairline rules and whitespace instead of cards, shadows or rounded boxes.
- **Avoid:** gradients, large hero images, stock photos, decorative animation, icon
  clutter, startup/corporate styling, text that adds no information.
- **Motion:** colour/underline transitions of ≤ 0.15 s only; respect
  `prefers-reduced-motion` (already handled globally).
- **Accessibility:** keep WCAG AA contrast (≥ 4.5:1 for text), meaningful `alt` text for
  every image, visible focus outlines, and semantic headings (one `h1` per page).
- **Responsive:** check every change at ~390 px and ~1280 px widths.

## Brand assets

- `assets/brand/curiogen-mark.svg` — helix-and-bulb mark (navbar, favicon).
- `assets/brand/curiogen-wordmark.svg` — full horizontal logo (About page).

Both are cropped copies derived from `curiogen_lab_logo_v1.svg` in the founder's assets
folder (outside this repository; do not modify it). Other logo files in that folder are
**not** used: the PNG/JPG/PDF versions misspell the name ("CUIROGEN", "CUIROLAB"), and the
v2 SVG includes the word "LAB", which does not reflect CurioGen's current status.

## Maintenance checklist

Before committing:

1. `quarto render` completes with no warnings.
2. `quarto preview` — check every page at mobile and desktop widths.
3. All internal links resolve; external links are real (no invented URLs).
4. No new placeholders were introduced without a `# PLACEHOLDER` note.
5. `git status` shows no `_site/` or `.quarto/` files.

## Version control

- Work on feature branches; `main` is deployed automatically once Pages is enabled.
- Do not push, merge or publish without the founder's review and approval.
