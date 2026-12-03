# /taste — Public website design with Taste Skill

## Trigger

Use this workflow for public-facing company and product websites, SaaS/AI landing pages, brand sites, service businesses, shops, hospitality and product marketing pages. Also use it when the user says a public page looks generic, templated or AI-generated.

Do **not** use it for internal operational products: NBFC audit workbenches, loan or gold appraisal workflows, fund accounting, capital-call approvals, investor/staff portals, reconciliation, case review or surveillance command centres. Use ProductHero's native design-engineering workflow for those surfaces.

## Required inputs

Use the information already available. Identify the business/page kind, target audience, offering, primary conversion action, approved brand assets, verified copy and facts, current URL/repository, framework and release constraints. Ask only for missing facts that materially change the page.

## Workflow

1. **Inspect before changing.** For an existing site, inspect the live or local page, routes, responsive states, brand, copy, assets, forms, links and current implementation. Record what must be preserved. Critique-only requests produce no code changes.
2. **Load the specialist.** Read [the Codex bridge](../.agents/skills/design-taste-frontend/SKILL.md) and the upstream `design-taste-frontend` skill from the pinned submodule at `vendor/taste-skill/skills/taste-skill/SKILL.md`. If the submodule is absent, ask the user to initialize it; do not pretend its scripts or assets are available.
3. **Classify and plan.** Follow the upstream business/page-kind classification. Write the page plan before implementation: the offer, audience, main action, screen/section sequence, visual assets, content and intended visual direction.
4. **Build a coherent page.** Use the existing framework and approved brand. Apply Taste Skill's public-page rules: clear original copy, one visual system, considered hero and section composition, real product UI where appropriate, genuine photographs or disclosed licensed stand-ins, restrained micro-interactions, and effects only where the page kind justifies them. Do not copy reference-site code, copy, images or signature effects.
5. **Preserve ProductHero constraints.** Default to semantic HTML, locally compiled Tailwind and vanilla JavaScript for new static prototypes. Do not introduce a framework, backend, production data, credentials or public deployment without approval. Do not apply the upstream "one section per screen" or image-caption rules to internal operational interfaces.
6. **Validate in a real browser.** The upstream toolchain requires Node 22+ and Chrome, Edge or Chromium; ffmpeg is optional. From the upstream skill folder, use its relevant copy lint, consistency, layout, screenshot, performance and finish-gate scripts. Run checks sequentially in the foreground as the upstream instructions require. Use the actual target URL/build and requested viewports.
7. **Report evidence.** Record the exact `GATE:` result, checker/layout/performance results, screenshots, waivers and reasons, open FAILs, assumed facts, stand-in/client assets, and checks that were blocked or not run. A missing browser or failed tool invocation is not a pass.

## ProductHero safeguards

- User task, business correctness, accessibility, privacy, security and factual accuracy outrank visual novelty.
- Never invent customers, testimonials, reviews, product screens, logos, prices, addresses, contact details, metrics, certifications or regulatory claims.
- A library photograph is not the client's product, staff or premises. Label it as a stand-in in the handoff and retain required credits.
- Respect reduced motion, keyboard operation, contrast, responsive layouts and existing approved design tokens.
- Keep ProductHero's Light, Black & White and Dark theme requirements for application prototypes. The upstream public-website design system does not silently replace them.
- Keep upstream files in the submodule unchanged. Make ProductHero-specific changes in this workflow/bridge or a separately reviewed fork.

## Outputs

- Existing-page preservation and change summary.
- Page-kind and audience statement, conversion action and section plan.
- Implemented website in the existing stack, if implementation was authorized.
- Browser evidence and accurate PASS/FAIL/BLOCKED/NOT RUN/MANUAL statuses.
- Open issues, missing client assets/facts and one recommended next action.
