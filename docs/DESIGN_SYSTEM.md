# ULTRON Design System — locked to the reference picture

User instruction (2026-12-19): *"har ui ka style color brightness contrast same is
picture ka ui ka jaisa ho"* — every UI's style, color, brightness and contrast must
match the reference picture. This file is that lock; all 338 screens inherit it.

## Palette (master prompt Part 3, exact)

| Token | Hex | Use |
|---|---|---|
| Obsidian Black | #030712 | deepest background |
| Midnight Navy | #061329 | background |
| Deep Space Blue | #071B35 | panels |
| Dark Metallic Blue | #0B2443 | raised panels |
| Electric Blue | #087CFF | primary illumination |
| Neon Cyan | #00DFFF | edge highlights, active states |
| Holographic Blue | #21A8FF | holograms, charts |
| Ice Blue | #A8E8FF | bright text accents |
| Royal Purple | #783EFF | intelligence / agents |
| Neon Violet | #A34FFF | creative / reasoning |
| Deep Purple | #3E1C79 | deep accent |
| Chrome Silver | #BFCBDA | secondary text |
| Titanium | #8998AC | muted text |
| Metallic White | #EAF3FF | primary text |
| Royal Gold | #E7B64E | premium / approval checkpoints |
| Amber | #FFCC69 | gold highlight |
| Success | #00E69A | verified states |
| Warning | #FFB547 | warnings |
| Error | #FF5268 | errors / danger |
| Information | #35A8FF | info |

Distribution: electric blue + cyan dominant; purple for intelligence/agents/creative;
gold only for premium highlights and approval checkpoints; green verified; red danger.

## Brightness & contrast (reference-matched)

Bright cinematic appearance: strong but controlled blue illumination, bright cyan
edge highlights on every panel, visible holographic outlines, metallic reflections,
deep background shadows, clear foreground/background separation, high text contrast.
Never: excessively dark, washed-out, over-transparent, blinding neon, glow on
everything, low-contrast technical text.

Implementation: one CSS token set in `index.html` (`:root`), bright metallic panel
gradient, cyan border tokens, ambient reference background, inner top highlight on
panels. No screen defines its own colors.

## Typography

Space Grotesk headings • Inter / Segoe UI interface • Rajdhani technical labels •
JetBrains Mono code/telemetry. Readability never sacrificed.

## Materials & components

Dark metallic surfaces, black chrome, titanium, translucent holographic glass,
fine illuminated borders, controlled inner glow, technical corners, layered panels.
Component library (Part 30) is implemented as shared classes: header, sidebar,
status bar, buttons, inputs, toggles, tabs, cards, metric cards, tables, timelines,
agent cards, approval panels, badges, modals, toasts, empty/loading/error states.
