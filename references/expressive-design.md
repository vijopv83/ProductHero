# Expressive website and experience design — native ProductHero

**Trigger:** a public website, marketing page, portfolio, interactive product demonstration, visual storytelling, or user-authorized creative redesign where richer visual expression serves an outcome. Use only for relevant surfaces. Operate remains task-first; no scroll theatrics in approvals, trading, audit queues, financial tables or safety-critical monitoring. Existing approved design, content, rules and accessibility take precedence.

## Reference analysis without copying

Study authorized public references to identify the user goal, art direction, visual hierarchy, section rhythm, input-to-feedback loop, navigation and fallback. Record URL, access date, observations versus hypotheses, and what was not inspected. A description is not a visual audit or measured performance. Extract abstract principles, not layouts traced pixel-for-pixel, prompts, code, protected assets, distinctive branding or proprietary interaction implementation. Check licence before any reuse; no vendor template downloads, assets, or external skill calls are required. Use original markup, original or authorized media, local fonts and assets. See [reference comparison](../research/smartduke-design-review.md).

## Art direction contract

For substantial new Persuade/Experience surfaces, record in the existing composition spec:
- One audience, primary outcome, truthful proposition, proof inventory and main action.
- One visual thesis or metaphor; explain why it fits the product, not because a trend is attractive. Choose a coherent palette, type hierarchy, layout grid, visual rhythm, image treatment and voice. Contrast quiet content with focal moments; avoid repeated interchangeable card sections.
- First screen: visible proposition and meaningful action, not a loader or animation that postpones the message. Use suitable content priority on narrow and wide screens; do not merely shrink a desktop composition.
- Section storyboard: purpose, content, focal element, user action, transition, alternative, and acceptance test for each section. Vary pacing and composition based on content. Do not add fake proof, invented customer logos or placeholder CTAs.
- When genuinely open, compare up to three materially different directions from the [native catalogue](design-directions-catalog.md) using the existing heuristic rubric. Do not request three for a small or approved design change.

## Interaction and motion contract

Choose the simplest adequate layer: M0 static, M1 CSS state feedback, M2 finite user-controlled reveal/sequence with HTML/CSS/vanilla JS, M3 richer media or spatial simulation only when needed and approved. This is an implementation-cost classification, not the existing 1–10 MOTION_LEVEL knob. Map each effect to a user question or task. Specify trigger, input (keyboard/touch/pointer/scroll), range, state, timing, interruption, reverse/reset, fallback and resource cleanup. Use real semantic HTML for text, links and controls; do not put essential text or action exclusively inside Canvas/WebGL. Avoid scroll hijacking, mandatory hover, pointer-only controls, autoplay audio, flashing and decorative endless loops. Motion is never the only means of understanding state.

Prefer standard CSS transforms/opacity and native controls; use requestAnimationFrame only while needed, IntersectionObserver for visibility if available, and cleanup on unmount/page change. For a scroll narrative keep normal scrolling, readable source order and a visible way to skip; keep CTAs and focus usable before, during and after motion. For comparisons use labelled panels and optional keyboard-operable slider; expose the same information without dragging. For product options use explicit controls and a textual selection summary, not a purely visual scene. For 3D/video, start with a static schematic/poster and accessible text, require explicit approval for new libraries, local asset provenance and loading/error handling. No implicit React/Next.js, GSAP, Lenis, Three.js, remote fonts, CDN or backend migration. No synthetic effect represented as live AI inference or actual product performance.

## Performance and accessibility acceptance

Before adding advanced effects choose a project-specific budget for transferred bytes, critical assets, interaction latency and animation cost; state device/network/viewport and measurement method. Prefer a static first view, lazy-load noncritical approved media, reserve media dimensions and pause offscreen work. Handle reduced motion at initial load and when changed; content, essential interactions and primary action remain available when JS, media, WebGL or effects fail. Provide pause/stop for persistent motion, keyboard and touch equivalence, visible focus, logical reading order and no inaccessible scroll lock. Retain application Light/mono/Dark parity; public brand pages follow approved theme scope.

Test on actual browsers: first-screen proposition/action at 360/375 and 1440 px; keyboard-only journey, touch/non-hover, reduced-motion, media error and no JS baseline for essential content/navigation; resize, repeated navigation, interruption and resource cleanup where applicable. Measure network/media bytes, rendering and interaction with stated environment; no invented 60fps or conversion claims. Verify existing functional controls, permissions and regression. Record actual PASS/FAIL/BLOCKED/NOT RUN, screenshots and findings using [verification module](../modules/05-verify.md). Static review is not browser evidence. If advanced effect fails, retain usable static/low-motion version and report limitation.

## Deliver

Keep one native skill and six development modules. Implement approved original composition as actual static HTML with local assets, scoped reusable components and tested interactions. Reuse the runtime for operational behavior; do not force enterprise card styles onto a marketing story. No new report for every small refinement. Commands are conversational aliases, not host commands: art-direction (concept and storyboard), motion-plan (effect contracts), showcase (approved interactive demo build). For read-only work return findings only.
