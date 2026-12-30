<!-- Copyright (c) 2026 JG Systems Consulting Ltd. See LICENSE. -->
<!-- SPDX-License-Identifier: MPL-2.0 -->

# UX Specification and Accessibility Reference (Stage 3)

## Purpose and Load Trigger

- Bundled fallback for companion slot `ux-design` (canonical companion: `se-ux-design` from optional `jgsystemsconsulting/jgs-se-skills`).
- Load ONLY in Stage 3 (`persistent-plan`) when `elicit.md` records `ux_surface: applicable`.
- **Hard skip rule:** never load this reference, never plan `L-UX` entries, and never create `docs/lifecycle/ux.md` or `3-plan/ux/` when `ux_surface` is absent.

## Quality Rules

- **Journey and IA grounding:** map every interactive surface back to its `L-UC` primary journey, information architecture (navigation hierarchy, route/view ownership, back/cancel behavior), and explicit screen/view inventory before specifying details.
- **Mandatory 5 UI states per interactive view:** specify concrete behavior, copy/feedback, and recovery action for all five states:
  1. `empty`: first-run or zero-result presentation plus clear next action.
  2. `loading`: skeleton, spinner, or progressive indicator and interaction lock/cancel behavior.
  3. `error`: human-readable message, preserved user input, and retry or recovery path.
  4. `success`: confirmation signal, updated data/state reflection, and focus placement.
  5. `edge/offline`: long/truncating text, permission denial, stale data, or offline/disconnected handling.
- **Baseline `WCAG` accessibility rules (WCAG 2.1 AA floor):**
  - Full keyboard navigation (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`) with no keyboard traps.
  - Visible focus indicator and logical DOM/focus order (including modal focus trap and return on close).
  - Accessible names/labels on every form control, button, icon action, and landmark.
  - Sufficient text and UI contrast (`>= 4.5:1` normal text, `>= 3:1` large text and UI controls) without color-only state signaling.
  - Programmatic error and status announcements (`aria-live`, `role="alert"`, field-level `aria-describedby`).
- **Atomic `L-UX` topics under compact `ux.md`:** keep `docs/lifecycle/ux.md` `<= 200` lines as a link-only map; author detailed view/interaction rules as atomic `L-UX` topic entries under `3-plan/ux/`.

## Minimal Skeleton

```markdown
## L-UX-n: <View or Interaction Rule>
status: active
source: run <slug>, REQ-1, YYYY-MM-DD
links: L-UC-n, L-REQ-n

- **Journey and IA:** <parent flow, route/entry point, exit/cancel target>
- **View Inventory:** <screen, dialog, or component scope>
- **UI States:**
  - `empty`: <zero-data state and primary CTA>
  - `loading`: <progress cue and duplicate-submit guard>
  - `error`: <actionable error display, preserved inputs, retry path>
  - `success`: <confirmation feedback and post-action focus target>
  - `edge/offline`: <overflow, permission-denied, or offline fallback>
- **Accessibility (`WCAG`):**
  - Keyboard and focus: <tab order, shortcuts, Escape/focus-return rules>
  - Labels and announcements: <accessible names, live-region error announcements>
  - Contrast and cues: <non-color state indicator, contrast target>
```

## Anti-Patterns and Reviewer Triggers

- **Happy-path-only view spec (`MAJOR`, `plan_flaw`):** interactive screen or form omitting `empty`, `loading`, or `error` state definitions.
- **Missing accessibility rules (`MAJOR`, `plan_flaw`):** interactive component omitting keyboard navigation, focus management, accessible labels, or error announcements (`WCAG` baseline).
- **Phantom `ux.md` on absent surface (`MAJOR`, `plan_flaw`):** loading this reference or planning `L-UX` / `ux.md` when `elicit.md` recorded `ux_surface: absent`.
- **Bloated `ux.md` master doc (`MAJOR`, `impl_bug`):** pasting full screen specs into `ux.md` instead of linking atomic `L-UX` topic files.
- **Unanchored design prose (`MINOR`, `plan_flaw`):** describing visual aesthetics without linking to an `L-UC` journey or testable `REQ-n`.
