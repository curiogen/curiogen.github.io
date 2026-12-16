# AGENTS.md

Guidance for anyone — human or coding agent — maintaining the CurioGen website.
Read this before making changes. See `docs/DEVELOPMENT.md` for commands and file layout.

## What this site is

CurioGen is an independent research and mentorship initiative. It is **not** a company,
a formal academic laboratory or an institutionally affiliated group, and the site must
not present it as one. Guiding principles: **Curiosity, Research, Mentorship, Openness.**
Tagline: **Research begins with curiosity.**

Its interests are interdisciplinary — mathematics, computer science, network science,
computational geometry, computational biology and beyond. Permanent branding (hero,
logo, colours) must not be specific to any one field or project.

## Scope of v0.1

Four pages only: **Home, About, Projects, People**, plus a GitHub link in the navbar.
Do not add pages, sections or navigation for things that do not exist yet (research
notes, resources, news, "coming soon" notices). Add a section only when there is
substantive content for it.

The home page has exactly three sections — hero, what we do, featured research — and a
compact footer.

## Architecture rules

1. **One project, one repository.** Every project, paper or software package has its own
   GitHub repository (and optionally its own website). This repository only summarises
   projects and links to them.
2. **Never add** project code, datasets, notebooks, figures, manuscript sources or
   per-project directories here. A single thumbnail per project is the exception.
3. **Content lives in data, presentation in templates.**
   - Projects: `data/projects.yml` → `_templates/projects.ejs` (home + Projects page)
   - People: `data/people.yml` → `_templates/people.ejs`
   - Adding an entry must never require changes to templates, SCSS or layout.
   - Optional fields that are empty must not render anything.
4. **Configuration is central.** Navbar and footer: `_quarto.yml`. Shared values:
   `_variables.yml`. Theme: `assets/scss/curiogen.scss`.
5. **Native Quarto first.** Prefer Quarto features (listings, divs, variables) over custom
   code. No custom JavaScript, web fonts, CDNs or new dependencies. Search is disabled.
6. **Source and output are separate.** `_site/` and `.quarto/` are build output and are
   git-ignored. Deployment happens in GitHub Actions.

### Template notes

- Quarto listing templates use lodash syntax: `<%= x %>` outputs **raw** HTML and
  `<%- x %>` **escapes**. Data values are interpolated with `<%= %>`, so keep YAML values
  as plain text (no HTML).
- Quarto copies a heading's class onto its wrapping `<section>`; style `h2.class`, not
  `.class`, for heading-specific rules.
- On the home page (`page-layout: custom`) sections are direct children of
  `#quarto-content`, which Quarto pads; home section rules use `#quarto-content > ...`.

## Content principles

- **Accuracy over impression.** Never invent findings, publications, funding,
  partnerships, biographies, affiliations, photographs, metrics or testimonials.
- **No public-facing development notes.** No "provisional", "coming soon",
  "to be confirmed" or "links will be added" text on the site. Track such things in YAML
  comments (`# PENDING APPROVAL`, provisional notes) instead.
- **Illustrations are not results.** Generated artwork must be described as an
  illustration; project thumbnails that are artwork set `image-illustrative: true`.
- **People's details require their approval.** Entries marked `# PENDING APPROVAL`
  must be confirmed before the site is published. Do not show institutional
  affiliations. Use initials until an approved photograph exists.
- **Mentorship stays open and informal.** No eligibility criteria, applications,
  programmes or promises of opportunities.
- **Contact details are never invented.** Add a contact address only once confirmed
  (`_variables.yml`, `about.qmd#contact`, footer in `_quarto.yml`).
- Plain, concise, natural writing; British spelling. No marketing language.

## Design principles (Design A — Editorial)

Minimalist but deliberately designed; academic editorial rather than a plain document.

- **Background:** warm off-white `#fbfaf6`; subtle band `#f3f1ea`; cards white with a
  1 px `#e2ded3` border, no shadows, no rounded corners.
- **Typography:** system font stacks only — serif (Charter / Cambria / Georgia) for
  headings, system sans-serif for body. Section labels are small uppercase teal kickers.
- **Colour:** ink `#18211f`, muted `#56605d`; teal `#007a65` for links and buttons
  (5.1:1 on the background). Brand yellow `#ffd33c` and brand teal `#00b796` are
  **decorative only** (highlight under "curiosity.", title rules, illustration accents).
- **Layout:** content measure 1160 px on the home page, 800 px reading width elsewhere;
  navbar and footer align to the same measure. Compact, consistent spacing.
- **Footer:** dark (`#18211f`), single compact row: brand, page links, GitHub, copyright.
- **Avoid:** gradients (the flat highlighter band is the one hard-stop exception),
  heavy shadows, decorative numbering, oversized type, excessive whitespace, repeated
  illustrations, animations beyond ≤ 0.15 s colour transitions, corporate language.
- **Accessibility:** WCAG AA contrast, meaningful `alt` text (empty `alt` only for purely
  decorative images), visible focus outlines, one `h1` per page, reduced-motion respected.
- **Responsive:** check every change at ~390 px and ~1440 px. Below 768 px the navbar
  collapses to a hamburger menu, and grids become single columns.

## Brand assets

- `assets/brand/curiogen-mark.svg` — helix-and-bulb mark (navbar, footer, favicon).
- `assets/brand/curiogen-wordmark.svg` — full horizontal logo (not currently used).

Both are cropped from `curiogen_lab_logo_v1.svg` in the founder's assets folder (outside
this repository — never modify it). Other files in that folder are not used: the
PNG/JPG/PDF logos misspell the name ("CUIROGEN", "CUIROLAB") and the v2 SVG includes
"LAB", which does not reflect CurioGen's status.

## Maintenance checklist

1. `quarto render` completes with no warnings.
2. `quarto preview` — check all four pages at mobile and desktop widths, including the
   open mobile menu.
3. Internal links resolve; external links are real and reachable.
4. No public-facing placeholders or development notes.
5. `git status` shows no `_site/` or `.quarto/` files.

## Version control

- Work on feature branches; `main` deploys automatically once Pages is enabled.
- Do not push, merge or publish without the founder's review and approval.
