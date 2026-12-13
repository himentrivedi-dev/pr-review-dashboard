# Qodo-inspired PR Review Agent — Product & UI Specification

**Version:** 1.0  
**Purpose:** Build a trustworthy, evidence-first review experience inspired by observable Qodo review output.  
**Design home:** PulsePR, using LinearB-style workflow clarity and Datadog-style investigation depth.

## 1. Product intent

The review page answers, in order:
1. What is changing and why?
2. What behavior or business capability does it affect?
3. What did the agent verify?
4. What can break, including across repository boundaries?
5. Which findings require action, and exactly where?
6. What evidence supports each finding?
7. What remains unknown or unverified?
8. What should the engineer do next?
9. Can a human reviewer make a defensible approve/request-changes decision?

This is not a decorative AI summary. Every material conclusion must be traceable to a diff, source location, contract, test, historical PR/commit, runtime evidence, or an explicitly marked inference.

## 2. What is observable in Qodo from the evaluation PRs

The inspected Qodo bot output visibly includes:
- **PR Summary:** short change description, change-type labels and estimated effort.
- **AI Description:** concise list of what changed and important caveats.
- **Merge Risk:** overall risk label with expandable dimensions.
- **Blast radius:** affected capability count, explanation and cited source snippets.
- **Behavioral complexity:** before/after behavior, invariants and compatibility transitions.
- **Potential damage:** plausible failure impact and recovery/reversal considerations.
- **Diagram:** Mermaid sequence/flow diagram for important execution paths.
- **High-Level Assessment:** alternative implementation approaches, trade-offs and a recommendation.
- **Files changed:** grouped files, per-file summaries and diff links.
- **Code Review:** grouped findings such as bugs, rule violations, cross-repository conflicts and skill insights.
- **Inline findings:** severity, category, concise description, code location, evidence, recommended fix/agent prompt, and finding links/actions.
- **Cross-repository reasoning:** checks producer/consumer payloads, API contracts, service workflows and downstream effects.

This describes visible output in the inspected PRs. It does **not** claim knowledge of Qodo's private prompts, model, internal architecture, scoring algorithm, or execution pipeline.

## 3. Design principles

### 3.1 Evidence before confidence
- Every finding has one or more evidence references.
- Evidence identifies repository, commit SHA, path, line range or source record.
- Distinguish **Verified**, **Inferred**, **Unverified**, **Not accessible**, and **Contradicted**.
- A finding without resolvable evidence cannot be presented as a verified defect.
- Confidence is not severity. A low-confidence critical hypothesis must be labelled as a hypothesis.

### 3.2 Severity and risk are separate
- **Severity** describes consequence if a finding is real.
- **Confidence** describes strength of evidence.
- **Merge risk** is a holistic assessment, not an average of finding severities.
- **Blast radius** describes affected capabilities/services/data/contracts, not number of files.
- Many low-severity findings must never dilute one critical finding.

### 3.3 No unsupported green states
- “No findings” means no findings were detected within declared scope and evidence coverage.
- It does not mean safe, bug-free, or fully validated.
- Display review coverage, inaccessible systems and untested paths beside the status.
- Approval is a human decision unless a separately approved policy authorizes automation.

### 3.4 Avoid duplicate findings
- Group the same root cause across files/repositories into one parent finding with affected locations.
- Keep distinct symptoms when they require distinct fixes.
- Show relationships: duplicate, caused-by, blocked-by, corroborates, conflicts-with.

## 4. Information architecture — page sections

### A. PR identity header
**Purpose:** establish the exact change under review.

Show repository and PR number/title; author, reviewers, labels and state; base/head branch; base/head commit SHA; created/updated time and age; changed files/additions/deletions/commits; GitHub links; review snapshot timestamp and exact head SHA reviewed.

**Why it matters:** evidence is valid only for the reviewed revision. If head SHA changes, mark findings stale and rerun or reconcile.

### B. Executive review summary
**Purpose:** give a fast, accurate answer before detail.

Show one-sentence change intent; change type; disposition (Action required / Review recommended / No blocking finding detected / Incomplete assessment); merge-risk label and rationale; finding counts by severity/category; test/CI status; cross-repo status; coverage statement and top unknowns.

Never display an unqualified “safe to merge” badge based only on an LLM summary.

### C. Change understanding
**Purpose:** explain the delta in engineering terms.

Include what changed; why it appears to have changed (PR description, ticket, linked requirement); before vs after behavior; new/removed API fields, routes, events, configuration and dependencies; compatibility implications; scope explicitly excluded; mismatch between PR description and actual diff.

Mark intent as stated, approved, inferred or unknown.

### D. Merge-risk assessment
**Purpose:** explain risk dimensions instead of hiding them in one opaque score.

Required dimensions:
1. **Blast radius:** affected services, capabilities, APIs, events, data stores, consumers and user journeys.
2. **Behavioral complexity:** new states, branches, retries, concurrency, idempotency, ordering, compatibility and invariants.
3. **Potential damage:** financial/data/security/availability/customer impact, reversibility and recovery.
4. **Change uncertainty:** missing requirements, incomplete context, inaccessible repos, unknown runtime behavior.
5. **Operational exposure:** rollout, migration, configuration, observability, rollback and dependency readiness.
6. **Test confidence:** relevant tests, changed-path coverage, contract/integration/e2e coverage and test execution evidence.

For every dimension show rating, rationale, evidence, uncertainty and what would reduce risk. Do not compute a numeric score until calibrated evaluation establishes meaningful weights.

### E. Findings overview
**Purpose:** give a prioritized, deduplicated issue list.

Categories: correctness/functional bug; reliability/resilience; security/privacy; data integrity; API/event contract; cross-repository conflict; performance/scalability; concurrency/race condition; observability/operations; test gap; maintainability/design; documentation/requirement mismatch; policy/rule violation.

Severity:
- **Critical:** credible path to severe security compromise, irreversible data loss, major financial harm or broad outage.
- **High:** major customer/business correctness failure, material data corruption, payment/stock/order integrity issue, or major service break.
- **Medium:** bounded functional/reliability issue or important missing control with a realistic failure path.
- **Low:** limited impact, edge case or maintainability concern.
- **Informational:** context or improvement, not a defect.

Lifecycle: New, confirmed, disputed, accepted risk, fixed, stale, dismissed, duplicate. Dismissal requires a reason and actor. A fixed finding must be rechecked against the new head SHA.

### F. Finding detail / code evidence
**Purpose:** make each finding actionable and independently verifiable.

Each finding contains stable ID; title/severity; category/affected capability; confidence/verification status; root-cause explanation; trigger/preconditions; expected vs actual behavior; concrete impact and affected users/data/services; exact repository/commit/file/line range; minimal code excerpt or diff hunk; supporting and contradicting evidence; cross-repository references; reproduction steps or test case; recommended remediation; alternatives/trade-offs; regression tests required; agent-generated remediation prompt (labelled proposal); finding status, owner and discussion history.

Inline comments should be short; full rationale belongs in the finding detail panel.

### G. Cross-repository impact map
**Purpose:** reveal failures that cannot be seen from the changed repository alone.

Show changed service as origin; upstream callers and downstream consumers; API/event schema fields and required/optional semantics; producer/consumer compatibility; sequence diagram for critical workflows; affected capability/user journey; evidence per edge (source, contract, test, runtime trace or inferred relationship); unverified edges and inaccessible repositories.

A graph edge must include provenance and confidence. Do not draw speculative dependencies as confirmed.

### H. Tests, CI and validation
**Purpose:** show what was actually tested.

Separate tests discovered; tests added/changed; tests executed for this exact commit; CI checks and run IDs; static analysis/security scans; contract tests; integration tests; end-to-end tests; coverage changes; missing scenarios; flaky/skipped/blocked tests.

A test file existing is not the same as a test passing. A passing unit test is not proof of downstream contract compatibility.

### I. Files changed explorer
**Purpose:** navigate from summary to exact code.

Group by application logic; API/contracts/schemas; tests; configuration/infrastructure; documentation; generated/vendor files.

Per file show change summary, diff stats, risk contribution, findings, tests associated and line-level links. Highlight exact changed lines that support findings.

### J. High-level alternatives and recommendation
**Purpose:** help engineers choose a safe remediation.

For material findings show options A/B/C; benefits/trade-offs; required cross-repo coordination; migration/rollout implications; recommendation and rationale; preconditions before merge.

Never prescribe an architectural rewrite for a narrow issue without explaining why a smaller safe fix is insufficient.

### K. Review coverage and unknowns
**Purpose:** prevent false confidence.

Show a source coverage matrix for changed repository source/history; related repositories; API/event contracts; tests/CI; Jira/requirements; architecture/ADR; incidents/production telemetry; deployment/configuration; security scan.

Each source is inspected, partially inspected, unavailable, not applicable or not attempted. Include query/time/revision where possible.

### L. Human decision and audit
**Purpose:** retain accountability.

Show approve/request changes/comment actions; reviewer identity and timestamp; reviewed commit SHA; accepted risks and rationale; finding dismissals and rationale; re-review required when head SHA changes; immutable review snapshot/version.

## 5. Visual design and styling

Use existing PulsePR design system as baseline:
- White canvas #FFFFFF.
- Neutral surfaces #F7F8F9 and #F1F2F4.
- Hairline border #DFE1E6.
- Primary blue #0C66E4; pale blue #E9F2FF.
- Deep text #172B4D; secondary text #44546F.
- Success #1B7650 / #DCFFF1.
- Warning #7F5F01 / #FFF7D6.
- Error #C9372C / #FFECEB.
- Inter for interface typography; JetBrains Mono for SHAs, paths, line numbers, branches and diff stats.
- 4px spacing grid; 4–8px corner radii; 1px borders; no decorative shadows.
- Semantic severity colors only; never use red/green as decoration.
- Compact, information-dense but readable. Use whitespace to group related evidence.
- Sticky PR identity header; left navigation/section rail; central review content; right contextual inspector for finding details.
- Responsive: desktop three-column workbench; tablet collapses inspector; mobile stacks sections and preserves code readability.
- Hover highlights related entities across finding, file, service and test views.
- Keyboard accessible, visible focus, WCAG AA contrast, no color-only meaning.
- Motion: 100ms state changes, 150ms exit, 220ms drawer entry; no bounce/loop.

## 6. HTML component behavior

Summary cards link to detail sections. Severity filters update findings list and counts. Clicking a finding opens its detail inspector and highlights its file/line. Clicking a dependency highlights connected services and associated findings. Evidence links open exact GitHub source revision/line. Expand/collapse long evidence and code snippets. Copy finding ID, evidence URL and remediation prompt. Tabs/filters must be functional, not decorative. Empty states say what was checked and what was unavailable. Stale review banner appears when PR head SHA differs from reviewed SHA. No fake charts or invented scores; show “Not measured” when no data exists.

## 7. Review data contract (minimum)

A review snapshot includes:
- review_id, created_at, repository, pr_number, pr_url
- base_sha, head_sha, reviewed_head_sha, status
- summary, change_types, merge_risk, risk_dimensions
- findings[], changed_files[], dependency_edges[]
- test_results[], ci_checks[], source_coverage[], unknowns[]
- recommendation, human_decisions[], provenance[]

Each finding includes:
- finding_id, title, severity, category, confidence
- verification_status, lifecycle_status
- description, trigger, expected_behavior, actual_behavior, impact
- primary_location, evidence[], related_findings[]
- affected_capabilities[], affected_repositories[]
- remediation, alternatives[], regression_tests[]
- owner, created_at, updated_at, reviewed_head_sha

Each evidence item includes:
- evidence_id, source_type, repository/system
- commit_sha/version/timestamp
- path/url/line_start/line_end
- excerpt or artifact reference
- supports_or_contradicts
- verification_status, confidence, access_scope

## 8. Agent behavior contract

1. Pin exact PR head SHA before analysis.
2. Parse diff and PR description.
3. Retrieve relevant source context and history.
4. Discover related repositories and contracts.
5. Trace changed behavior through producer/consumer paths.
6. Inspect tests and CI evidence.
7. Generate candidate findings.
8. Verify every finding against source evidence.
9. Deduplicate root causes.
10. Classify severity, confidence and verification independently.
11. Identify unknowns and coverage limitations.
12. Produce structured report and UI data.
13. Recheck SHA before publishing; if changed, mark snapshot stale.
14. Never modify source code, merge, approve, dismiss or post comments unless explicitly authorized.

## 9. Quality gates for the reviewer itself

Evaluate finding precision/recall against human-labelled defects; severity calibration; evidence correctness/link resolution; cross-repo contract mismatch detection; duplicate finding rate; unsupported claim/hallucination rate; missed critical defect rate; test-gap usefulness; runtime/latency/cost; reviewer usefulness and false-positive burden.

Use seeded defects, clean PRs, realistic multi-repo changes, bug fixes, feature changes and documentation-only PRs. Report per-category and per-repository results. No aggregate score can hide a critical miss.

## 10. Implementation instruction

Treat this document as source of truth for the review page and report schema. Preserve the existing PulsePR gallery and design system. Do not replace unrelated screens. Implement the HTML template as a reference artifact first; then adapt existing dashboard components to it. Keep the review report data-driven, accessible and evidence-linked.
