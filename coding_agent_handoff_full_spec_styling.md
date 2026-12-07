# PulsePR — End-to-End Engineering & UI Specification (Coding Agent Handoff)

This document is the single source of truth for building **PulsePR** end-to-end from the Stitch wireframes. It specifies **every screen**, **every major functionality and interactive state**, **data models & MCP/API contracts**, and **complete visual styling tokens** (colors, typography, spacing, padding, borders, radii, motion, and SVG geometry).

---

## 1. System Architecture & 10,000-Seat Enterprise Scale

PulsePR is an AI-native Pull Request Review, Jira Governance, CI/SONAR Quality Gate, Knowledge Base, and Engineering Analytics platform built for **10,000+ engineering seats** across multi-squad organizations.

### Core Integrations
1. **Git / PR Providers**: Bitbucket Data Center / Cloud, GitHub Enterprise (webhooks on `pull_request.opened`, `synchronize`, `review_submitted`, `merged`).
2. **Issue Tracking**: Jira (links PR branches/titles to `JIRA-XXXX` keys, fetches Acceptance Criteria, Story Points, Sprint, and Squad ownership).
3. **CI/CD & Quality Gates**: Jenkins / GitHub Actions / Bitbucket Pipelines + **SONAR** Quality Gate (Coverage %, Bugs, Vulnerabilities, Code Smells, Duplications).
4. **PulsePR MCP Server**: Model Context Protocol hub exposing 4 context tools (`mcp://get_jira_ac`, `mcp://get_pr_diff`, `mcp://search_kb_docs`, `mcp://get_ci_signals`) to 5 specialized AI Skill Agents (`Hotfix Skill`, `Feature Skill`, `Infra Skill`, `Change Skill`, `Prompt Eval Skill`).
5. **Knowledge Base**: Markdown architecture & runbook repository that auto-drafts KB updates from merged/open PRs and injects live architectural context into AI PR reviews.

### Scale & Performance Requirements (10,000-Seat Partitioning)
- **Partitioned Queries**: Every Kanban, Queue, and Table view filters by `squad` + `sprint` + `roleMode` (`Team Board` | `Reviewer Queue` | `Developer PRs`) to keep client payloads under 200 items per view.
- **Role-Based Access Control (RBAC)**: `Org Admin`, `Squad Lead`, `Senior Reviewer`, `Developer`, `Read-Only Auditor`.

---

## 2. Complete Design System & Styling Specification

### 2.1 Color Palette — PulsePR (Jira / Atlassian Sharp Editorial)
All UI surfaces use **zero drop shadows** on cards/tables; depth is communicated strictly via `1px` structural borders (`#DFE1E6`) and flat tonal surface steps.

| Token | Hex | Usage |
|---|---|---|
| `primary` | `#0C66E4` | Primary CTA buttons, active nav borders/links, focus rings |
| `on-primary` | `#FFFFFF` | Text/icons on `primary` |
| `primary-container` | `#E9F2FF` | Active sidebar item bg, info lozenges, selected chip bg |
| `on-primary-container` | `#0055CC` | Text/icons inside `primary-container` |
| `secondary` / `success` | `#1B7650` | Approved badges, passing CI/SONAR text, positive delta |
| `secondary-container` / `success-container` | `#DCFFF1` | Passing lozenge background |
| `on-secondary-container` / `on-success-container` | `#164B35` | Text on `success-container` |
| `tertiary` | `#AE2E24` | High-severity accents, error text |
| `tertiary-container` / `error-container` | `#FFECEB` | Failed CI, SLA breach, Hotfix lozenge bg |
| `on-tertiary-container` | `#5D1F1A` | Deep error container text |
| `warning` | `#7F5F01` | Warning icons, pending review, SLA > 12h text |
| `warning-container` | `#FFF7D6` | Warning lozenge background |
| `on-warning-container` | `#533F04` | Text on `warning-container` |
| `error` | `#C9372C` | Destructive actions, failed SONAR gate, critical alert |
| `on-error-container` | `#AE2E24` | Text on `error-container` |
| `surface` / `background` | `#FFFFFF` | Main page canvas (`<main>`) |
| `surface-container-lowest` | `#FFFFFF` | Cards, sticky header, modals |
| `surface-container-low` | `#F7F8F9` | Left sidebar (`<aside>`), Kanban column bg, table headers |
| `surface-container` | `#F1F2F4` | Secondary pills, code block bg, hover surface |
| `surface-container-high` | `#EBECF0` | Active segmented control track, pressed state |
| `surface-container-highest` | `#DFE1E6` | Divider fills, disabled tracks |
| `on-surface` / `on-background` | `#172B4D` | Primary headings, body text, PR titles |
| `on-surface-variant` | `#44546F` | Secondary metadata, descriptions, inactive nav labels |
| `outline` | `#758195` | Muted icons, placeholder text, axis labels |
| `outline-variant` | `#DFE1E6` | All `1px` structural borders (`border-outline-variant`) |
| `inverse-surface` | `#172B4D` | Toast notifications, dark tooltips |
| `inverse-on-surface` | `#FFFFFF` | Text inside dark tooltips/toasts |
| `inverse-primary` | `#579DFF` | Links inside dark inverse surfaces |

### 2.2 Secondary Color Palette — Crépuscule Editorial (Analytics & Alluvial Graphs)
Used in `PRAnalyticsGraphsEditorial.html` and toggled via `PulsePR / Crépuscule` in `PRAnalyticsGraphsView.html`:
- **Feature**: `#5C7AA8` (Slate Indigo)
- **Change**: `#8E5B9A` (Muted Plum)
- **Infra**: `#9E9B5B` (Olive Gold)
- **Prompt Changes**: `#4F9A8B` (Sage Teal)
- **Hotfix**: `#A95B6E` (Dusty Rose)
- **Column / Strand Fill Opacity**: `0.26` default, `0.55` on hover/active filter, `0.06` when dimmed.

### 2.3 Typography Scale
- **Primary UI Font**: `'Inter', sans-serif`
- **Technical / Numeric Font**: `'JetBrains Mono', monospace` with `font-variant-numeric: tabular-nums` on PR IDs (`#1428`), diff stats (`+142 -38`), SHAs, timestamps, and SLA counters.

| Token | Font | Size | Line Height | Weight | Letter Spacing |
|---|---|---|---|---|---|
| `display-lg` | Inter | `36px` | `44px` | `700` | `-0.5px` |
| `display-lg-mobile` | Inter | `28px` | `36px` | `700` | `-0.25px` |
| `headline-lg` | Inter | `24px` | `32px` | `600` | `-0.25px` |
| `headline-md` | Inter | `18px` | `24px` | `600` | `-0.1px` |
| `title-md` | Inter | `15px` | `20px` | `600` | `0px` |
| `body-md` | Inter | `14px` | `20px` | `400` | `0px` |
| `body-sm` | Inter | `12px` | `16px` | `400` | `0px` |
| `label-lg` | Inter | `13px` | `18px` | `600` | `0px` |
| `label-sm` | Inter | `11px` | `16px` | `600` | `0.2px` |
| `mono-md` | JetBrains Mono | `12px` | `16px` | `500` | `0px` |
| `mono-sm` | JetBrains Mono | `11px` | `14px` | `500` | `0px` |

### 2.4 Spacing, Padding, Radii & Motion
- **Base Grid**: `4px` strict grid.
  - `gutter-xs`: `4px` (`0.25rem`)
  - `gutter-sm`: `8px` (`0.5rem`)
  - `gutter-md`: `12px` (`0.75rem`)
  - `gutter-lg`: `16px` (`1rem`)
  - `gutter-xl`: `24px` (`1.5rem`)
  - `section`: `32px` (`2rem`)
  - `page-margin`: `24px` (`1.5rem`)
- **Border Radii**:
  - `rounded-sm`: `2px` (lozenges, diff badges, shortcut chips)
  - `rounded` (`DEFAULT`): `4px` (buttons, cards, inputs, panels)
  - `rounded-md`: `6px` (drawers, large containers)
  - `rounded-lg`: `8px` (modals, diagram containers)
  - `rounded-full`: `9999px` (avatars, status dots only)
- **Motion**:
  - `state-change`: `100ms ease-out` (button hover, tab switch, filter toggle)
  - `surface-enter`: `220ms cubic-bezier(0.2, 0, 0, 1)` (modal/drawer open)
  - `surface-exit`: `150ms cubic-bezier(0.3, 0, 1, 1)` (modal/drawer close)

### 2.5 Canonical App Shell Geometry (1280px+ Desktop)
- **Top Sticky Header (`<header>`)**: `sticky top-0 z-20 bg-surface-container-lowest border-b border-outline-variant px-gutter-lg py-gutter-sm` (height ~`52px`). Contains:
  - Left: Sidebar collapse toggle (`dock_to_right`), PulsePR brand mark (`#0C66E4`), Squad/Project breadcrumb, and Role Mode switcher (`Team Board` | `Reviewer Queue` | `Developer PRs`).
  - Right: Global Search (`⌘K`), `Quickstart` modal trigger, and primary `+ Create PR / Audit` CTA (`bg-primary text-on-primary px-gutter-md py-1.5 rounded text-label-lg`).
- **Left Navigation Rail (`<aside>`)**: `w-52 shrink-0 bg-surface-container-low border-r border-outline-variant p-gutter-md flex flex-col justify-between gap-gutter-lg` (`208px` fixed width, collapsible to `0px` on `toggleSidebar()`).
  - **10 Canonical Nav Links**:
    1. `Kanban Board` → `PRKanbanJiraSidebar.html`
    2. `AI PR Queue` → `AIReviewQueueView.html` (with live badge count)
    3. `PR Flow Graphs` → `PRAnalyticsGraphsView.html`
    4. `Developer View` → `DeveloperWorkspaceView.html`
    5. `Team Lead (Squads)` → `TeamLeadSquadView.html`
    6. `Repositories` → `RepoView.html`
    7. `CI & Coverage` → `TestCoverageAndCIPipeline.html`
    8. `Knowledge Base` → `KnowledgeBaseView.html`
    9. `Playbooks` → `PlaybooksView.html`
    10. `Admin & Governance` → `AdminGovernanceView.html`
  - Active link style: `bg-primary-container text-on-primary-container font-semibold border-l-2 border-primary rounded px-gutter-sm py-1.5`.
- **Main Content Area (`<main>`)**: `flex-1 min-w-0 p-gutter-xl pb-24 flex flex-col gap-gutter-lg bg-surface`.

---

## 3. Core Data Models

```ts
type ChangeType = 'Hotfix' | 'Feature' | 'Infra' | 'Change' | 'Prompt Changes';
type PRStatus = 'Needs Review' | 'Changes Requested' | 'CI / QA Pipeline' | 'Approved & Ready' | 'Merged';

interface PullRequest {
  id: number;                // e.g. 1428
  jiraKey: string;           // e.g. "CORE-412"
  title: string;
  branch: string;            // e.g. "feat/redis-cache-tiering"
  sha: string;               // 7-char short SHA
  author: { name: string; avatar: string; squad: string };
  reviewer: { name: string; avatar: string };
  changeType: ChangeType;
  status: PRStatus;
  storyPoints: number;
  slaWaitHours: number;      // > 12h triggers warning/error lozenge
  diffStats: { added: number; removed: number; files: number };
  ciPassed: boolean;
  sonarGate: 'PASSED' | 'WARN' | 'FAILED';
  coveragePct: number;
  aiSkillAssigned: string;   // e.g. "Change Skill Agent"
  mcpContextLoaded: {
    jiraAc: boolean;
    prDiff: boolean;
    kbDocs: string[];
    ciSignals: boolean;
  };
}
```

---

## 4. Screen-by-Screen Functional & Layout Specifications (All 20 Screens)

### 4.1 `PRKanbanJiraSidebar.html` — PR Review Kanban (Jira Sidebar Shell)
- **Layout**: Standard 208px left sidebar + sticky header + `<main>` with Sprint/Squad filter bar + 4-column horizontal Kanban (`grid-cols-4 gap-gutter-md`).
- **Functionalities**:
  - `toggleSidebar()`: collapses/expands the `w-52` left rail.
  - `setSquad(squad)`, `setSprint(sprint)`, `setRoleMode(mode)`: filters PR cards in real time.
  - `setJiraView(view)`: switches between `Kanban Board`, `Backlog & Sprints`, and `Jira Issue List`.
  - Quick filter chips: `Assigned to me (5)`, `SLA > 12h (2)`, live search (`handleSearch()`).
  - Modals: `create-pr-modal` (creates PR + runs pre-flight AI audit), `onboarding-modal` (Quickstart).

### 4.2 `PRReviewKanbanDashboard.html` — PR Review Kanban Dashboard (Standalone + Slide-Over Drawer)
- **Layout**: Full-width header + 4-metric SLA summary strip (`grid-cols-4`) + 4-column Kanban board (`Needs Review`, `Changes Requested`, `CI / QA Pipeline`, `Approved & Ready`).
- **Functionalities**:
  - `buildPartitionPredicate()`: enforces 10,000-seat partitioned filtering by squad/role/search.
  - `quickAction(prId)` / `mergePr(prId)`: inline card actions (`Approve`, `Re-ask`, `Ready`, `Merge`) that mutate PR column state and show toast.
  - **Slide-over PR Inspector Drawer (`#pr-modal`)**: `setDrawerTab('diff' | 'comments' | 'ci')`, `setDiffMode('unified' | 'split')`, `selectDiffFile(filename)`, `postModalComment()` (live appends comment to thread).

### 4.3 `AIReviewQueueView.html` — AI PR Review Queue (Primary PR Processing Hub)
- **Purpose**: Dedicated screen answering *"Where are PRs processed?"* Shows incoming PRs entering the automated AI review queue, loading Jira AC + Diff + KB + CI context, classifying into 5 change types, and routing to specialized AI Skill Agents.
- **Layout**: Standard Jira shell + 4 KPI cards (`Queued PRs`, `Avg Context Load`, `AI Auto-Reviewed`, `Human Sign-off Pending`) + Change-Type Filter Bar (`All Types (6)`, `Hotfix (1)`, `Feature (2)`, `Infra (1)`, `Change (1)`, `Prompt Changes (1)`) + 2-column split (`lg:col-span-7` Queue Table + `lg:col-span-5` **Context & AI Skill Inspector**) + **Interactive 5-Stage Live AI Review Flow Diagram** (`1. PR Webhook` → `2. Auto-Context Load` → `3. Change-Type Classifier` → `4. AI Skill Execution` → `5. Gate & Sign-off`).
- **Functionalities**:
  - `runNextInQueue()`: processes the next queued PR through all 5 stages and updates status + toast.
  - `selectQueueItem(id)`: updates the 5-stage diagram and Context & AI Skill Inspector (`#inspector-panel`) for that PR.
  - `rerunAi()` & `approveFromQueue()`: triggers AI re-evaluation or human sign-off.
  - Link to `AIReviewQueueMCPWorkflow.html` (`MCP Workflow`) and `PRDetailTabbed.html`.

### 4.4 `AIReviewQueueMCPWorkflow.html` — AI PR Review Queue (MCP Workflow Diagram)
- **Purpose**: Visualizes how the **PulsePR MCP Server** converges 4 context tools (`mcp://get_jira_ac`, `mcp://get_pr_diff`, `mcp://search_kb_docs`, `mcp://get_ci_signals`) into the central **PulsePR MCP Router** and dispatches to 5 AI Skill Agents.
- **Layout**: Standard Jira shell + Change-Type Filter Bar + **Interactive SVG Hub-and-Spoke MCP Diagram** (`viewBox="0 0 1000 340"`, animated cubic Bézier paths with `stroke-dasharray` flow) + Queue Table + Skill Agent cards.
- **Functionalities**:
  - `setTypeFilter(type)` & `selectQueueItem(id)`: highlights the exact MCP context spokes and target AI Skill node in the SVG diagram.
  - `runNextInQueue()` & `create-pr-modal` (`Enqueue & Route`).

### 4.5 `PRAnalyticsGraphsView.html` & `PRAnalyticsGraphsEditorial.html` — RAWGraphs Alluvial & Multi-Strand Diagrams
- **Purpose**: High-density visual analytics showing how PRs flow from Context/Jira/Repo through Change Types (`Hotfix`, `Feature`, `Infra`, `Change`, `Prompt Changes`) into AI Skills, Squads, and Merge Outcomes.
- **Two Interactive SVG Diagrams**:
  1. **Diagram 1 (`#crepuscule-svg`, `viewBox="0 0 980 430"`)**: 5-column translucent overlapping alluvial diagram (`cols = [118, 304, 492, 682, 862]`). Columns: `1. Context Source`, `2. Change Type`, `3. AI Skill Agent`, `4. Squad Owner`, `5. Final Outcome`. Uses cubic Bézier ribbons (`ribbon(x1, y1a, y1b, x2, y2a, y2b)`) at `0.26` opacity.
  2. **Diagram 2 (`#thread-svg`, `viewBox="0 0 980 430"`)**: Multi-strand parallel thread alluvial with embedded numeric counts (`148`, `612`, `240`, `260`, `160`) inside colored vertical node bars (`rx="2"`).
- **Functionalities**:
  - `setPalette('pulsepr' | 'crepuscule')` (in `PRAnalyticsGraphsView.html`): live switches all SVG fills/ribbons between PulsePR Jira colors and Crépuscule Editorial colors.
  - `setFilter(changeType)`: dims non-matching strands to `0.06` opacity and highlights the selected flow at `0.55`.
  - `PRAnalyticsGraphsEditorial.html` locks the Crépuscule Editorial palette as default and includes a Crépuscule Color Key legend.

### 4.6 `DeveloperWorkspaceView.html` — Individual Developer View
- **Layout**: Standard Jira shell + 4 personal KPI cards + **My Authored Pull Requests** table (PR ID, Jira Key, Branch, CI/SONAR Gate, AI Review Status, SLA) + **Waiting for My Review** table.
- **Functionalities**: `openCreatePrModal()` (`Create PR & Run Pre-Flight Audit`), `openOnboardingModal()` (3-step Quickstart).

### 4.7 `TeamLeadSquadView.html` — Team Lead View (Squad Wise)
- **Layout**: Standard Jira shell + 3 Squad Health Cards (`Core API Squad`, `Query Engine Squad`, `Frontend & SDK Squad`) showing open PRs, SLA breaches, CI pass rate, and reviewer load + **Squad Escalations & Review Bottlenecks** table.
- **Functionalities**: Drill-down links to squad PRs, `Create PR & Run Audit`, `Quickstart`.

### 4.8 `RepoView.html` — Repository View
- **Layout**: Standard Jira shell + Squad filter bar + Repository Matrix Table (Repo slug, Squad owner, Default branch, Open PRs, SONAR Coverage %, Last Deploy status, Bitbucket/Jira sync status).
- **Functionalities**: `filterRepos()` live search/squad filtering, `create-pr-modal`.

### 4.9 `TestCoverageAndCIPipeline.html` — Test Coverage & CI/CD Pipeline Status
- **Layout**: Standard Jira shell + 4 Gate KPI cards (`New Tests Added`, `CI/CD Executed`, `Code Coverage`, `SONAR Gate`) + Filter Bar (`All PRs`, `Missing Tests`, `CI Not Run / Failed`) + Audit Table + **Live Pipeline & Test Delta Inspector (`#pipeline-inspector`)**.
- **Functionalities**: `setAuditFilter()`, `selectPr(id)`, `triggerCi(id)` (re-runs Jenkins/Actions pipeline), `nudgeDev(id)` (`Request Tests` notification).

### 4.10 `KnowledgeBaseView.html` — Knowledge Base (PR Sync & Docs)
- **Layout**: Standard Jira shell + 2-column split: Left list of **Pre-drafted KB updates from recent PRs** (`PR #1428`, `PR #1421`, `PR #1432`) + Right **Markdown Runbook Preview & Diff** (`Redis Tagged Cache Invalidation Runbook`).
- **Functionalities**: `selectKb(id)`, `Publish Selected Draft` / `Publish to KB`, `Sync PRs with KB`.

### 4.11 `PlaybooksView.html` — Team Playbooks & Automation
- **Layout**: Standard Jira shell + Playbook selector tabs (`CI Failure`, `PR Hotfix`, `Security Triage`, `Release v2.14`) + Left ordered step list (`Automation` | `Instruction` | `KB Sync` badges) + Right **Configure Step** editor (`Save Step`, `Publish Playbook`).
- **Functionalities**: `selectPlaybook(id)`, `selectStep(index)`, step rule editing.

### 4.12 `AdminGovernanceView.html` — Admin & Governance Settings
- **Layout**: Standard Jira shell + **PR Merge & Quality Gate Policies** (min approvals, SONAR coverage floor, AI review required toggle) + **Connected Integrations** (Jira, Bitbucket, Jenkins, SONAR, Slack with `Configure` modal) + **Roles & Permissions (RBAC)** matrix.
- **Functionalities**: `openIntegrationModal()` (`Save & Test Webhook`), `openOnboardingModal()` (`10,000-Seat Rollout & Onboarding Guide`), `Save Policy Changes`.

### 4.13 PR Detail Variants (4 Screens)
1. `PRDetailView.html` (**Full Scrollable View**): Sticky action header (`Request changes`, `Re-request review`, `Approve PR`) + **AI SDLC Insights** interactive architecture impact graph (`selectGraphNode()` updates `#graph-inspector-bar`) + Test Suite Coverage + SONAR Quality Gate + CI/CD Pipeline + Evidence & Screenshots + Interactive Unified/Split Diff Viewer (`selectFile()`, `setDiffMode()`) + Live Review Thread (`postComment()`).
2. `PRDetailTabbed.html` (**Tabbed Workspace**): Adds the **Automated PR Review Flow — #1428** 5-stage interactive diagram + `AI PR Queue` header button + 4 tabs (`Overview & SDLC Impact`, `Quality & CI Gates (232/232)`, `Files & Diff (6 files)`, `Review Thread (2)`) + `4-col` right rail (`Workflow Details`, `Gate Summary`, `Review Checklist`, `Knowledge Base & Playbooks` with `Draft KB Update`).
3. `PRDetailSplitCodeFirst.html` (**Code-First Split Workbench**): 2-column split prioritizing the Diff Viewer & Review Thread on the left and AI SDLC Impact + Verification Gates + Sign-off on the right.
4. `PRDetailCompactAccordion.html` (**Compact Issue Inspector**): Jira-issue-style compact accordion layout (`Description`, `Activity & Review Comments`, `Details`, `Development & Gates`, `Review Checklist`, `Knowledge Base & Playbooks`).

### 4.14 Team & Members Variants (3 Active + 2 Concept Screens)
1. `TeamAndMembersView.html` (`Team & Members — Tasks & Repos`): Squad filter (`All Squads`, `Core API`, `Query Engine`, `Frontend & SDK`), Member cards with assigned Jira tasks/PRs, `Assign Review` action, Repositories list, and Reviewer Queue Load bars.
2. `TeamVariantStacked.html` (`Team & Members — Full-Width Grid`): Full-width stacked grid layout for member cards and repository/load sections.
3. `TeamVariantRail.html` (`Team & Members — Left Rail & Rows`): Left squad/load rail paired with horizontal member rows.
4. `TeamConceptEditorial.html` & `TeamConceptObsidian.html`: Early visual concept explorations (Editorial Zine & Obsidian Command Studio) retained on disk for reference.
