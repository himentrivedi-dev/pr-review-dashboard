---
name: "PulsePR"
description: "Sharp editorial engineering design system for PR review Kanban workflows, balancing high-contrast cobalt and teal status clarity with zero-clutter technical typography."
---

## Overview

PulsePR is built for engineering maintainers and product developers who triage pull requests daily. The interface embodies **Sharp Editorial** precision: crisp 1px structural borders, flat tonal layers, zero decorative shadows, and high-legibility technical typography. Every visual signal serves release readiness—surfacing review bottlenecks, CI gates, and role-specific queues without visual noise.

## Colors

The palette adopts **Jira / Atlassian Design Language**: crisp pure-white canvas (`#FFFFFF`) and subtle neutral table surfaces (`#F7F8F9` / `#F1F2F4`) with `#DFE1E6` hairline borders, paired with **Atlassian Blue** (`#0C66E4` / `#E9F2FF`) for primary actions and active states, **Deep Navy Slate** (`#172B4D`) for high-legibility text, and semantic Jira lozenge tokens for success (`#1F845A` / `#DCFFF1`), warning (`#7F5F01` / `#FFF7D6`), and error (`#C9372C` / `#FFECEB`).

```yaml
colors:
  primary: "#0C66E4"
  on-primary: "#FFFFFF"
  primary-container: "#E9F2FF"
  on-primary-container: "#0055CC"
  secondary: "#1B7650"
  on-secondary: "#FFFFFF"
  secondary-container: "#DCFFF1"
  on-secondary-container: "#164B35"
  tertiary: "#AE2E24"
  on-tertiary: "#FFFFFF"
  tertiary-container: "#FFECEB"
  on-tertiary-container: "#5D1F1A"
  success: "#1B7650"
  on-success: "#FFFFFF"
  success-container: "#DCFFF1"
  on-success-container: "#164B35"
  warning: "#7F5F01"
  on-warning: "#FFFFFF"
  warning-container: "#FFF7D6"
  on-warning-container: "#533F04"
  error: "#C9372C"
  on-error: "#FFFFFF"
  error-container: "#FFECEB"
  on-error-container: "#AE2E24"
  background: "#FFFFFF"
  on-background: "#172B4D"
  surface: "#FFFFFF"
  surface-dim: "#F1F2F4"
  surface-bright: "#FFFFFF"
  surface-container-lowest: "#FFFFFF"
  surface-container-low: "#F7F8F9"
  surface-container: "#F1F2F4"
  surface-container-high: "#EBECF0"
  surface-container-highest: "#DFE1E6"
  on-surface: "#172B4D"
  surface-variant: "#F1F2F4"
  on-surface-variant: "#44546F"
  outline: "#758195"
  outline-variant: "#DFE1E6"
  inverse-surface: "#172B4D"
  inverse-on-surface: "#FFFFFF"
  inverse-primary: "#579DFF"
```

## Typography

**Inter** provides crisp Atlassian-style legibility across page titles, table headers, UI controls, and body copy. **JetBrains Mono** renders PR numbers, branch slugs, commit SHAs, diff line counts (`+142 -38`), and SLA timers with `tabular-nums`.

```yaml
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Inter"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Inter"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.1px
  title-md:
    fontFamily: "Inter"
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Inter"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
  label-sm:
    fontFamily: "Inter"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  mono-md:
    fontFamily: "JetBrains Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0px
  mono-sm:
    fontFamily: "JetBrains Mono"
    fontSize: 11px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0px
```

## Layout & Spacing

The dashboard uses a **Fluid Grid** across desktop viewports (`1280px+`) with a fixed top application bar, a compact 4-metric SLA summary strip, and a 5-column horizontal Kanban board (`grid-cols-5` on desktop, scrolling or stacking cleanly on narrower screens). Spacing adheres to a strict `4px` base grid.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 12px
  gutter-lg: 16px
  gutter-xl: 24px
  section: 32px
  page-margin: 24px
```

## Elevation & Depth

PulsePR uses **Crisp Structural Borders** and **Jira Tonal Surface Layers** with zero drop shadows on cards or tables. The page background sits on `surface` (`#FFFFFF`), inset table headers and columns sit on `surface-container-low` (`#F7F8F9`), and cards sit on `surface-container-lowest` (`#FFFFFF`) framed by a `1px` `outline-variant` (`#DFE1E6`) border. Only the slide-over review drawer uses a subtle scrim (`scrim`) behind a crisp `1px` left-bordered panel.

## Shapes

The shape language is **Jira Crisp**: tight `4px` corners on PR cards, buttons, and panels, `3px`/`2px` corners on status lozenges, diff badges, and keyboard shortcut chips. Full pills (`9999px`) are reserved strictly for user avatars and status indicator dots.

```yaml
rounded:
  sm: 2px
  DEFAULT: 4px
  md: 6px
  lg: 8px
  full: 9999px
```

## Motion & Micro-interaction

Interactions are immediate and mechanical. Button hover states and role-toggle switches settle in `100ms`, while the slide-over PR review & diff drawer enters smoothly with deceleration over `220ms`. Nothing loops or bounces.

```yaml
motion:
  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

Copy is concise, technical, and action-oriented. Use sentence case for PR titles, column headers, and buttons. Action labels name the exact git/review outcome (`Approve PR`, `Request Changes`, `Re-request Review`, `Merge to main`). PR identifiers (`#1428`), diff counts (`+142 -38`), and wait times (`3h waiting`) use `tabular-nums` in monospace.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Drawer** → `@components/drawer.html` — `drawer-left`
