# Design artifact delivery

Design is a first-class handoff, not a screenshot. For new or materially redesigned products use the existing [design governance](design-system-governance.md), design direction, component and state templates, and approved UI kit. Preserve existing artifacts and approved brand.

The optional canonical `design` object in [product.example.json](../templates/artifacts/product.example.json) records direction, rationale, density, font profile, three semantic palettes, component anatomy/behavior/keyboard/responsive contracts, screen layout/persona/action/states and stable UI links. Do not infer approval. Use complete, developer, MVP or client-demo mode to generate a manifest-verified design master, component and screen contracts, editable tokens JSON, generated CSS, theme preview, screen-to-requirement/test trace and static contrast/state-gap report. Missing inputs yield BLOCKED. The preview is a contract illustration, not the interactive application.

Use the existing design-system/MASTER.md, component registry, decisions, token generator, native palette tools, wireframes, workflows, asset register and rendered quality audit as applicable. Do not replace existing token namespaces; generated ph-* tokens are a portable handoff, map to the approved application stack with explicit review. For full design acceptance run actual browser and human checks on screens. Static contrast does not certify WCAG.

## Typography
System fonts are the offline default. [Font profile catalogue](../examples/font-profiles.md) gives optional candidates; source-specific licensing and actual local font file approval required before embedding. No font binaries included. No runtime CDN. The preview uses fallback unless a reviewed local font is supplied through the existing licensed standalone asset path. Test actual glyph coverage, font loading, layout, and offline behavior. Never claim an embedded font from a font-family declaration.
