# UI UX Pro Max design-intelligence integration

## Purpose

Use UI UX Pro Max as an optional, searchable design-research engine inside Product Prototype OS. It supplements—not replaces—the project's approved design system, business requirements, accessibility checks, or regression suite.

Upstream project: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
Upstream license: MIT (verify the current repository license before redistributing upstream files).

Product Prototype OS does not vendor the upstream code or datasets. It adopts the documented workflow and can invoke an independently installed upstream search engine. Keep upstream attribution when using it. Do not copy premium-only assets or proprietary deliverables.

## What to learn from upstream

The upstream repository documents:

- Product-type-aware design reasoning and industry-specific recommendations.
- Searchable visual styles, palettes, typography pairings, landing patterns, charts, UX guidance, icon guidance and implementation-stack rules.
- A BM25-ranked search workflow and explicit domain/stack searches.
- Design-system generation that combines product, style, color, pattern and typography matches.
- Persistent `MASTER.md` plus page-specific overrides.
- CSS and W3C Design Tokens Community Group (DTCG) token exports.
- Pre-delivery checks for accessibility, interaction, performance, responsive layout, typography, animation, forms, navigation and data visualization.

Dataset counts and available commands can change upstream. Treat counts in the upstream README as the upstream project's claims for the version inspected, not as permanent guarantees or as datasets bundled in this package.

## Optional installation

For a compatible coding-agent workspace, follow the upstream installation guide. The current README documents:

```bash
npm install -g ui-ux-pro-max-cli
cd /path/to/your/project
uipro init --ai codex
```

Use the platform matching the coding agent (`codex`, `claude`, `copilot`, `universal`, etc.). Do not install tools globally without the user's approval. For ChatGPT Projects, attach this package's `SKILL.md`, references and project files; the CLI is optional and is not installed into a ChatGPT account by this package.

## Search workflow

1. Detect the actual product type, industry, users, primary tasks, data density, target devices and implementation stack.
2. For a new product or major visual direction, run one design-system query with 2–5 meaningful terms and a dominant intent. Include the product type and one useful constraint.
3. For a focused issue, use an explicit UX domain query (for example, form validation, keyboard focus or chart readability).
4. For implementation details, query the detected stack separately. The default stack for this OS is `html-tailwind`.
5. Verify the result category, result identity and fit. Retry once with a narrower query or explicit domain. If no relevant result is returned, state that and use the local enterprise defaults; never invent a database match.
6. Persist approved results into `design-system/<project-slug>/MASTER.md`, `tokens.json`, `tokens.css`, `preview.html` and `pages/<page>.md` as applicable.
7. Read existing files before regenerating. Never overwrite an existing master or page override without explicit authorization. Do not use upstream `--force` by default.

Example commands (adjust the installed skill path to the actual workspace):

```bash
python3 .agents/skills/ui-ux-pro-max/scripts/search.py \
  "banking operations dashboard maker checker" \
  --design-system --persist --tokens css \
  -p "Branch Operations" --output-dir "$PWD"

python3 .agents/skills/ui-ux-pro-max/scripts/search.py \
  "inline validation error summary focus" --domain ux

python3 .agents/skills/ui-ux-pro-max/scripts/search.py \
  "responsive data table compact filters" --stack html-tailwind
```

The commands above are optional. Check the installed version's own `--help` output before relying on flags. A command example is not proof that the upstream engine is installed or that a query succeeded.

## Design-system decision record

For every new project or material redesign, record:

- Product category and business domain.
- Primary personas and their top tasks.
- Application type: marketing site, workflow app, analytics dashboard, command center, mobile flow, or mixed.
- Data density: low, medium, high; explain why.
- Visual style and rationale; rejected alternatives and anti-patterns.
- Brand constraints and palette provenance.
- Typography and font-loading strategy.
- Layout/pattern selection and navigation model.
- Density, motion and visual variance settings (use a consistent 1–10 scale if using upstream's corresponding controls).
- Chart types and why they fit the data question.
- Accessibility and responsive requirements.
- Required themes: Light, Black & White, Dark.
- Evidence source, query, tool version and date where upstream search was used.

Do not select a style because it is fashionable. Choose it because it helps the user's task, the product context and the data being handled.

## Static HTML and Tailwind constraints

- Default to semantic HTML5, compiled local Tailwind CSS and vanilla JavaScript.
- Do not introduce React, shadcn/ui, Radix, a bundler, a backend or runtime CDN unless the user approves a stack change.
- Adopt component behavior and accessibility patterns from relevant libraries, but implement them with native HTML and local code in the default stack.
- Use inline SVG or a consistent local SVG icon set (for example, Lucide-style icons). Do not use emoji as interface icons.
- Use relative asset paths and static-compatible routing for GitHub Pages.
- Keep all three themes functionally equivalent. A visual style recommendation may refine surfaces and typography, but it cannot remove the required themes.

## Design intelligence boundaries

- Search results are design guidance, not proof of usability or accessibility compliance.
- Industry profiles must not override domain requirements, security constraints or approved user research.
- Do not copy competitor UI pixel-for-pixel. Use references to understand patterns and differentiate the design.
- A style/palette match must still pass contrast, keyboard, responsive, content-reflow and regression checks.
- Record which recommendations came from upstream search, which came from project standards and which are the designer's own inference.

## Broader design-skill routing

The supplied upstream `.claude/skills/design/SKILL.md` is a router, not just a UI component guide. It points to brand identity, design-system tokens, UI styling, and optional built-in workflows for logos, corporate identity programs, presentations/slides, banners, icons and social photos.

Product Prototype OS adopts the parts that directly support product delivery:
- Brand guidelines and asset consistency when a project needs a product identity.
- Design-system tokens and component specifications for consistent application UI.
- Tailwind/UI implementation and accessibility patterns, adapted to the static HTML default.
- Client/product presentation and HTML slide-deck workflows when a stakeholder deck is requested.
- Consistent SVG icon guidance.

Logo/CIP, banners and social-photo generation are optional marketing/brand deliverables. Do not create them automatically for an ordinary application prototype. Ask for a brief and use an authorized image-generation or screenshot-export capability where needed. Mark any unavailable export as pending rather than claiming it was generated.
