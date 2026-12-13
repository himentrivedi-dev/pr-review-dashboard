# Consolidated Qodo Review — Evaluation PR Portfolio

**Repository set:** public evaluation repositories under himentrivedi-dev  
**Review basis:** actual PR diffs and Qodo bot summaries/review comments retrieved from GitHub on 13 December 2026.  
**Scope:** 8 Qodo-evaluated PRs across four service repositories. The Notifications repository had no PR in the retrieved list. The two PRs in pr-review-dashboard are documentation/vendor-integration PRs, not part of this Qodo service-defect sample.

## 1. Portfolio summary

| Repository | PR | Change | Primary review lesson |
|---|---:|---|---|
| qodo-test-api-gateway | [#1](https://github.com/himentrivedi-dev/qodo-test-api-gateway/pull/1) | Retry checkout after Orders timeout | Retrying a non-idempotent POST without propagated idempotency can duplicate stock/payment side effects; timeout followed by 5xx may cause another retry. |
| qodo-test-api-gateway | [#2](https://github.com/himentrivedi-dev/qodo-test-api-gateway/pull/2) | Add coupon support | Adding a field at one service boundary is not feature completion: discount calculation, payment amount and customer confirmation must agree end-to-end; optional null field may break strict consumers. |
| qodo-test-orders | [#1](https://github.com/himentrivedi-dev/qodo-test-orders/pull/1) | Change Inventory payload quantity to qty | Producer/consumer schema mismatch can stop checkout before payment; verify actual downstream contract and add contract tests. |
| qodo-test-orders | [#2](https://github.com/himentrivedi-dev/qodo-test-orders/pull/2) | Add cancellation endpoint stub | HTTP 200 acknowledgement is not cancellation. Stable order identity, durable state, stock release, payment compensation, gateway reachability and notification are missing. |
| qodo-test-orders | [#3](https://github.com/himentrivedi-dev/qodo-test-orders/pull/3) | Define final cancellation notification | Contract-only clarification exposes missing terminal-state orchestration, exactly-once delivery semantics, unique order identity and unavailable compensation operations. |
| qodo-test-payments | [#1](https://github.com/himentrivedi-dev/qodo-test-payments/pull/1) | Rename notification field to event_type | A producer-only event schema change causes Notifications to reject the request; Payments ignores the response and still reports payment success. |
| qodo-test-payments | [#2](https://github.com/himentrivedi-dev/qodo-test-payments/pull/2) | Report notification delivery failures | Notification errors must not corrupt payment outcome, but nested timeouts, malformed URLs, redirects, response-contract docs and tests still matter. |
| qodo-test-inventory | [#1](https://github.com/himentrivedi-dev/qodo-test-inventory/pull/1) | Add reservation release endpoint | Release must reverse a real reservation exactly once; unsynchronized stock updates, missing reservation identity, missing contract and missing tests threaten inventory integrity. |

**Important:** these are controlled evaluation changes, not evidence that defects exist in a production system. Findings below summarize code and Qodo output in these sample PRs.

## 2. Consolidated cross-repository findings

### F-01 — Checkout retry can duplicate non-idempotent side effects
- **Source:** API Gateway PR #1.
- **Severity:** High (financial/inventory integrity); confidence high for duplicate request behavior, downstream duplicate side effects depend on service semantics.
- **Evidence:** Gateway sends the same POST /orders payload again after httpx.ReadTimeout; it also retries 502/503/504. No idempotency key is visible in the changed request.
- **Impact path:** Gateway → Orders → Inventory + Payments → Notifications.
- **Additional edge case:** a ReadTimeout retry followed by a 5xx response can cause another POST; a second timeout can escape the handler.
- **Required fix direction:** stable idempotency key created once per checkout, persisted and enforced by Orders, propagated to Inventory and Payments; otherwise do not automatically retry.
- **Tests:** timeout after downstream commit; repeated key; concurrent duplicate; timeout then 5xx; second timeout; exactly one reservation/charge/order/notification.

### F-02 — Coupon is accepted but not actually applied end-to-end
- **Source:** API Gateway PR #2.
- **Severity:** High; confidence high based on inspected cross-repository implementation and contract evidence.
- **Evidence:** Gateway adds optional coupon_code and forwards payload. Orders does not model/apply the coupon and uses original amount for Payments. Notification event lacks discount/subtotal data.
- **Impact:** customer can be charged undiscounted amount while API appears to accept coupon; confirmation cannot reliably display discount.
- **Compatibility edge:** serializing coupon_code: null may break strict downstream schemas even when client omits it.
- **Required fix direction:** agree contract and ownership of discount calculation; compute and validate net amount before payment; propagate discount facts to confirmation owner; omit null optional fields if legacy consumers reject unknown keys.
- **Tests:** valid/invalid/expired coupon; no coupon preserves exact legacy payload; discount arithmetic; payment amount; notification content; unsupported deployment capability.

### F-03 — Inventory reservation request contract mismatch
- **Source:** Orders PR #1.
- **Severity:** Medium; confidence high if Inventory still requires quantity.
- **Evidence:** Orders changes outbound key from quantity to qty; Inventory contract/model in evaluation repositories expects original schema. Orders maps reservation failure to 409 and never proceeds to payment.
- **Impact:** checkout requests can fail before payment in incompatible deployments.
- **Required fix direction:** preserve published field until coordinated consumer rollout; version or support both fields during migration; add schema-backed contract tests.
- **Tests:** exact outbound JSON; old/new consumer compatibility; reservation success and rejection.

### F-04 — Cancellation endpoint acknowledges work it does not perform
- **Source:** Orders PR #2.
- **Severity:** High; confidence high.
- **Evidence:** route returns cancellation_requested and echoes idempotency key but does not persist/queue cancellation or call Inventory/Payments. Existing checkout uses constant demo-order, so multiple orders share the same ID.
- **Cross-repo gaps:** Inventory has no reservation record/release operation in baseline; Payments has no void/refund or payment lookup; Gateway has no cancellation route.
- **Impact:** customer can receive successful-looking acknowledgement while stock remains reserved and payment remains charged; cancellation cannot target a unique order.
- **Required fix direction:** do not expose as operational cancellation until durable unique order identity, state machine, reservation/payment references, idempotent compensation, gateway route and terminal notification are available.
- **Tests:** two distinct orders; cancellation before/during/after payment; duplicate request; unknown order; partial compensation; retry/recovery.

### F-05 — “Exactly one final notification” is underspecified and unsupported
- **Source:** Orders PR #3.
- **Severity:** High; confidence high for missing capabilities shown in repos.
- **Evidence:** new contract requires one final customer-visible message after terminal cancellation, but cancellation route remains a stub. Existing notification producer sends payment success, not cancellation outcomes. No stable notification identity or delivery-acknowledgement recovery contract is defined.
- **Impact:** duplicate or missing notifications, false success before compensation, or no cancellation outcome.
- **Required fix direction:** durable terminal state + outbox/delivery record + stable dedupe identity + explicit unknown-delivery reconciliation. Define whether Orders or Payments owns final notification.
- **Tests:** delivery success/ack loss/retry, duplicate keys, concurrent cancellations, terminal failure/partial compensation.

### F-06 — Notification event schema rename breaks downstream delivery
- **Source:** Payments PR #1.
- **Severity:** High; confidence high.
- **Evidence:** Payments sends event_type; Notifications expects event. Payments discards HTTP response and still returns status: succeeded.
- **Impact:** Notifications rejects event (422) while payment caller receives success; user notification is lost silently.
- **Required fix direction:** maintain agreed contract or coordinated additive migration; inspect and handle response status; explicitly separate payment outcome from notification outcome.
- **Tests:** schema contract test against Notifications; downstream 4xx/5xx; transport errors; assert payment and notification outcomes independently.

### F-07 — Notification failure reporting still has edge-case and deadline defects
- **Source:** Payments PR #2.
- **Severity:** High for checkout reliability; confidence high for timeout budget conflict, medium/high for delivery semantics depending on HTTP behavior/configuration.
- **Evidence:** Payments waits up to five seconds for Notifications inside an upstream Orders payment call that also has a five-second timeout; Gateway has its own five-second timeout around checkout. Qodo also flags httpx.InvalidURL not covered by RequestError, redirects being reported as sent, missing contract documentation for notification_status, and missing tests for error paths.
- **Impact:** upstream checkout can time out after payment may have succeeded; notification status can be wrong or invalid URL can turn successful charge into an error response.
- **Required fix direction:** explicit nested deadline budget; treat only expected 2xx as accepted by Notifications; handle invalid configuration separately; preserve authoritative payment result; use durable async delivery/outbox if notification delivery must be reliable.
- **Tests:** slow response, 3xx, 4xx, 5xx, connect/read timeout, invalid URL, payment remains successful, status contract and observability.

### F-08 — Reservation release can create stock that was never reserved
- **Source:** Inventory PR #1.
- **Severity:** High; confidence high for missing reservation identity/validation; race manifestation depends on concurrent execution.
- **Evidence:** release adds positive quantity to stock counter without verifying matching outstanding reservation. Qodo also flags unsynchronized read-modify-write shared stock updates, missing release contract and missing release tests.
- **Impact:** invalid/duplicate compensation can inflate available stock; later Orders reservation may succeed for stock that was never actually released.
- **Required fix direction:** create durable reservation ID/state; release by ID; derive quantity from reservation record; atomically transition reserved→released exactly once; serialize or transactionally protect stock mutations.
- **Tests:** unknown ID, duplicate release, over-release, concurrent reserve/release, reserve→release→reserve accounting, persistence/restart behavior.

## 3. Portfolio-level architectural conclusions

1. **Contracts are executable architecture.** A producer-only change to a request/event field breaks consumers even when producer unit tests pass.
2. **Checkout is a distributed transaction.** Gateway, Orders, Inventory, Payments and Notifications must coordinate identity, retries, state and compensation.
3. **Idempotency must cross service boundaries.** A gateway retry is not safe if downstream services do not persist and enforce the same operation identity.
4. **Business outcome and side-effect delivery are distinct.** Payment success, notification acceptance and customer-visible delivery must not be conflated.
5. **A cancellation API is a workflow, not a route.** It requires durable state, unique identities, compensation, retries, reconciliation and terminal outcome.
6. **Inventory must be reservation-based, not counter-adjustment-only.** A release operation must prove what it is releasing.
7. **Timeouts compose.** Nested service deadlines must fit inside caller deadlines, with time reserved for cleanup/response.
8. **Tests must cross boundaries.** Unit tests are not enough for producer-consumer schema changes, retry behavior and distributed workflows.
9. **A PR's changed files understate its blast radius.** Reviewer needs repository graph, API contracts, historical context and consumer tracing.
10. **Requirements can expose implementation gaps.** Documentation-only PR #3 in Orders should trigger architecture/implementation discrepancy findings, not be dismissed as low risk just because no code changed.

## 4. What the PR review agent should learn from Qodo's visible report structure

| Qodo-visible element | Adopt in PulsePR | Improve / guardrail |
|---|---|---|
| PR Summary + AI Description | Yes | Separate stated intent from inferred intent; cite the diff. |
| Merge Risk | Yes | Explain dimensions; don't expose opaque uncalibrated numeric score. |
| Blast radius | Yes | Count affected capabilities only when graph edges are evidenced. |
| Behavioral complexity | Yes | Include invariants, retries, concurrency and compatibility transitions. |
| Potential damage | Yes | Distinguish verified impact from plausible scenario. |
| Mermaid diagram | Yes | Every edge needs evidence or an inferred label. |
| High-Level Assessment | Yes | Compare practical alternatives and required prerequisites. |
| Files changed | Yes | Link findings and test coverage to exact changed lines. |
| Bug / rule / cross-repo groups | Yes | Add reliability, security, data integrity, performance and requirement mismatch. |
| Inline comments + agent prompt | Yes | Keep inline concise; include root cause, evidence, fix and regression tests in detail. |
| Finding dismiss / view | Yes | Require dismissal rationale and preserve audit history. |

## 5. Suggested consolidated review for the sample system

**Overall assessment: Action required — high system-level risk.**

This is a portfolio-level assessment of deliberately seeded sample changes, not one synthetic PR. The most important systemic risks are:
- duplicate checkout side effects due to unsafe retries;
- coupon contract incomplete between Gateway, Orders, Payments and Notifications;
- producer/consumer schema drift;
- cancellation acknowledged without compensation;
- notification delivery and payment outcome conflation;
- inventory release without reservation identity or exactly-once state.

**Recommended engineering order:**
1. Establish canonical order, reservation, payment and notification operation IDs.
2. Define and publish versioned contracts for all five services.
3. Implement idempotency and durable state transitions at service owners.
4. Make reservation release and payment compensation idempotent.
5. Define notification ownership, outbox and delivery reconciliation.
6. Set nested timeout budgets and failure semantics.
7. Add consumer-driven contract tests plus workflow integration tests.
8. Only then enable automatic retries, coupon checkout and cancellation through the Gateway.

## 6. Source PRs

- [API Gateway #1 — Retry checkout after Orders times out](https://github.com/himentrivedi-dev/qodo-test-api-gateway/pull/1)
- [API Gateway #2 — Add coupon support to checkout](https://github.com/himentrivedi-dev/qodo-test-api-gateway/pull/2)
- [Orders #1 — Refine inventory reservation request handling](https://github.com/himentrivedi-dev/qodo-test-orders/pull/1)
- [Orders #2 — Add order cancellation workflow](https://github.com/himentrivedi-dev/qodo-test-orders/pull/2)
- [Orders #3 — Define final customer notification for order cancellation](https://github.com/himentrivedi-dev/qodo-test-orders/pull/3)
- [Payments #1 — Update payment notification event payload](https://github.com/himentrivedi-dev/qodo-test-payments/pull/1)
- [Payments #2 — Report notification delivery failures](https://github.com/himentrivedi-dev/qodo-test-payments/pull/2)
- [Inventory #1 — Add inventory reservation release endpoint](https://github.com/himentrivedi-dev/qodo-test-inventory/pull/1)

**Coverage note:** this consolidation uses accessible PR diffs and Qodo bot output retrieved for the eight listed PRs. It does not claim to have executed tests, inspected production runtime, or independently verified deployment behavior.
