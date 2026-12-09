# EKI-PRA: Engineering Requirements Intelligence & Specification Assurance
## Requirements Intelligence Agent (RIA) — Final Design Specification

**Version:** 1.0  
**Date:** 9 December 2026  
**Status:** Design baseline — implementation not authorized  
**Parent architecture:** EKI-PRA Technical Implementation Specification v1.0  
**Supersedes:** Requirements Intelligence Agent Design Note v0.1

---

## 1. Executive summary

### 1.1 Problem

Engineering changes frequently begin with incomplete requirements. A feature may originate from a verbal discussion, a short Jira ticket, a Slack or Teams conversation, or a brief description from a product owner. Implementation can begin before intended behaviour, acceptance criteria, edge cases and downstream impacts are understood.

Consequences include inconsistent interpretations, undocumented business conditions, PR reviewers lacking a reliable statement of intent, implementation being mistaken for intended behaviour, tests validating implementation rather than business expectations, late dependency discovery, and repeated manual reconstruction of context.

### 1.2 Objective

The Requirements Intelligence Agent (RIA) must:

1. Preserve the original request and its provenance.
2. Discover existing approved requirements and relevant decisions.
3. Investigate current and historical engineering behaviour.
4. Identify ambiguities, conflicts, missing decisions and dependencies.
5. Propose testable requirements and acceptance criteria without inventing business decisions.
6. Validate material claims against traceable evidence.
7. Route the specification to authorised human reviewers.
8. Preserve approval history and specification versions.
9. Produce evaluation data to measure and improve quality.

RIA is not a replacement for product ownership, business analysis, engineering leadership or human approval.

### 1.3 Core principle

**RIA discovers and structures engineering knowledge. Humans establish business intent and approve requirements. Deterministic services validate evidence and enforce governance.**

The agent must be comfortable reporting that information is unavailable. A specification containing unresolved questions is preferable to a complete-looking specification containing unsupported assumptions.

---

## 2. Scope and boundaries

### 2.1 In scope

- Requirement discovery and extraction.
- Intent preservation.
- Business objective identification.
- Existing requirement retrieval.
- Repository and architecture investigation.
- Historical change investigation.
- Test and incident investigation.
- Requirement-to-implementation reconciliation.
- Ambiguity and conflict detection.
- Acceptance criteria proposals.
- Edge-case and failure-behaviour discovery.
- Dependency and blast-radius investigation.
- Evidence validation.
- Human approval and version management.
- Evaluation and continuous quality measurement.

### 2.2 Out of scope

RIA must not:

- Decide what the business wants.
- Independently approve requirements.
- Convert inferred behaviour into approved requirements.
- Modify source code or repositories.
- Modify Jira, Slack, Teams or other source systems.
- Automatically create or update acceptance criteria in source systems.
- Treat existing implementation as proof of correct business intent.
- Treat a passing test as proof that the complete business requirement is satisfied.
- Treat previous PR reviewer comments as unquestionable ground truth.
- Bypass source-system access controls.
- Make production deployment or release decisions.

Publishing or synchronising a specification into another system is a separate, explicitly authorised capability.

---

## 3. Position within EKI-PRA

RIA consumes the canonical engineering knowledge layer and publishes approved specifications as versioned knowledge artefacts. It must not directly access database tables or bypass the knowledge service.

```text
                         EKI-PRA
                            |
             +--------------+--------------+
             |                             |
       Knowledge Layer              Evaluation Platform
             |                             |
      Context Builder               Benchmark Services
             |
       Requirements Intelligence Agent
             |
    +--------+---------+---------+---------+
    |                  |         |         |
Business          Repository  Historical  Test
Investigator      Investigator Investigator Investigator
    |                  |         |         |
    +------------------+---------+---------+
                       |
              Reconciliation Service
                       |
              Evidence Validation
                       |
              Change Specification
                       |
                Human Approval
                       |
              Approved Specification
                       |
                PR Review Agent
```

### 3.1 Integration rules

1. RIA retrieves knowledge through the context builder and knowledge service.
2. Investigators return structured findings with source references.
3. Investigators cannot directly modify canonical requirements.
4. Reconciliation produces a draft specification.
5. Evidence validation checks the draft.
6. Approval is performed by an authorised human through a controlled service.
7. The approved specification is exposed to downstream consumers.
8. The PR Review Agent distinguishes approved requirements from drafts, inferences and historical references.

### 3.2 PR reviewer consumption

The PR reviewer receives the approved specification ID and version, approved functional requirements and acceptance criteria, applicable non-functional requirements, technical constraints, affected repositories and components, evidence references, known limitations, unresolved non-blocking questions, and approval details/evidence snapshot.

The reviewer must not silently consume unapproved proposals, rejected requirements, unresolved contradictory claims, or inferences presented as approved business intent.

If an approved requirement becomes invalid or requires revalidation, the PR reviewer must receive that status rather than treating the previous approval as permanently valid.

---

## 4. Evidence and claim model

This is the most important design change from v0.1. The previous classification combined evidence strength, claim type and disagreement into one label. Version 1.0 separates them.

A claim describes what is being asserted. Evidence describes why the assertion should be trusted.

### 4.1 Claim types

Every material statement in a specification must have a claim type.

| Claim type | Meaning | Example |
|---|---|---|
| INPUT_STATED | Explicitly present in the original request | "Improve activity search." |
| REQUESTED_INTENT | Interpretation of what the requester wants | Improve relevance of search results. |
| APPROVED_REQUIREMENT | Requirement approved by an authorised person | Search must support a defined filter. |
| IMPLEMENTED_BEHAVIOUR | Behaviour established by source code | API currently applies a filter. |
| TESTED_BEHAVIOUR | Behaviour exercised by an identified test | Test verifies the filter response. |
| ARCHITECTURAL_CONSTRAINT | Established engineering constraint | API consumers depend on a response field. |
| HISTORICAL_DECISION | Recorded decision from an earlier change | A previous decision rejected a particular approach. |
| OBSERVED_OPERATIONAL_BEHAVIOUR | Behaviour evidenced by production telemetry or incidents | Supplier timeout has occurred. |
| INFERENCE | Interpretation derived from indirect evidence | A downstream consumer may require compatibility. |
| PROPOSAL | New requirement or acceptance criterion proposed for human consideration | Introduce a measurable latency objective. |

A claim must not be assigned APPROVED_REQUIREMENT merely because it appears in a Jira ticket, transcript or source code.

### 4.2 Evidence strength

| Strength | Meaning |
|---|---|
| DIRECT | Directly supports the claim through an identifiable source. |
| CORROBORATED | Supported by multiple genuinely independent sources. |
| INDIRECT | Provides contextual or circumstantial support. |
| UNAVAILABLE | No accessible supporting evidence was found. |

Evidence strength is not a universal ranking of source authority. A source may be direct evidence of one claim and irrelevant to another.

Examples:
- Source code is direct evidence of implemented behaviour.
- An approved business requirement is direct evidence of approved intent.
- A meeting transcript may be direct evidence that a statement was made, but not that it was approved.

### 4.3 Conflict status

| Status | Meaning |
|---|---|
| UNASSESSED | Conflict analysis has not been completed. |
| CONSISTENT | Available evidence does not reveal a material disagreement. |
| CONFLICTING | Relevant evidence disagrees. |

A conflict must retain the individual claims and their evidence. Do not collapse conflicting sources into a single rewritten statement.

### 4.4 Human disposition

| Status | Meaning |
|---|---|
| UNREVIEWED | No human disposition exists. |
| ACCEPTED | Human reviewer accepts the claim for the stated purpose. |
| REJECTED | Human reviewer rejects it, with a reason. |
| NEEDS_CLARIFICATION | Human reviewer requires more information. |
| NOT_APPLICABLE | Claim does not apply to this specification. |

Acceptance of a claim does not automatically mean approval of the entire specification.

### 4.5 Evidence authority

RIA uses a claim-specific Evidence Authority Registry.

| Source type | Appropriate authority | Limitations |
|---|---|---|
| Approved business requirement | Approved business intent | Can be superseded or scoped |
| Approved acceptance criteria | Approved expected behaviour | May be incomplete |
| Approved ADR | Recorded technical decision | May not describe current implementation |
| Source code | Implemented behaviour | May contain defects or unintended behaviour |
| Automated tests | Tested behaviour | Test quality and coverage may be limited |
| Jira | Recorded work and discussion | Not automatically approved |
| Meeting transcript | Statements and discussion | May contain unresolved or conflicting views |
| Slack / Teams | Context and discussion | Access, authorship and authority must be established |
| PR comments | Engineering feedback | Reviewer comments are not automatically correct |
| Production incidents | Observed failures | Do not independently establish desired behaviour |
| Existing RAG | Retrieved contextual evidence | Depends on source quality and indexing |

Authority must be evaluated according to claim type, source owner, approval status, source revision, applicable time period, scope, supersession history and access permissions.

### 4.6 Independent corroboration

Two sources count as independent only when their evidence does not originate from the same underlying assertion.

- Two Jira tickets copied from the same original description are not independent.
- A Jira ticket and a document generated from that ticket are not independent.
- An approved requirement and an independently authored integration test may corroborate one another, provided the test was not mechanically derived from that requirement without independent validation.

The provenance graph must record source relationships and derivation.

### 4.7 Discrepancy classification

RIA must explicitly distinguish:

1. Requirement-versus-implementation discrepancy.
2. Requirement-versus-test discrepancy.
3. Implementation-versus-test discrepancy.
4. Historical-versus-current behaviour discrepancy.
5. Technical-decision conflict.
6. Business-intent conflict.
7. Evidence-source conflict.
8. Missing requirement or decision.

Example:

```text
Approved requirement:
The API must return the supplier availability status.

Current implementation:
The response omits the availability status.

Automated test:
No test asserts this field.

Classification:
Requirement-versus-implementation discrepancy.

Do not classify this merely as an ambiguous requirement.
```

---

## 5. Input contract and provenance

### 5.1 Supported inputs

| Input | Required metadata |
|---|---|
| Jira issue or epic | Issue key, project, revision, timestamps, author, links |
| Free text | Requesting identity, submission time, original text |
| Meeting transcript | Meeting reference, speaker attribution, timestamps, access scope |
| Slack / Teams thread | Conversation reference, message IDs, author, timestamp, ACL |
| Existing RAG results | Query, retrieval configuration, source IDs, chunk references |
| Repository context | Repository ID, commit SHA, branch where relevant |
| Existing PR | PR ID, source and target revisions, comments, change metadata |
| Incident record | Incident ID, time range, affected services, approved postmortem if available |

### 5.2 Provenance requirements

Every source input must preserve:

- Source system and source record identifier.
- Source revision or version where available.
- Author or owner where available.
- Created, updated and retrieved timestamps.
- Access scope.
- Source location or permalink.
- Content hash where technically appropriate.
- Derivation relationship, if copied or transformed from another source.

The original input must be retained as an immutable reference. Normalisation must not overwrite it.

### 5.3 Source changes

When a source changes:
- Record the new revision.
- Preserve the previous revision where permitted.
- Identify dependent claims.
- Determine whether the change is material.
- Trigger revalidation where necessary.
- Never silently rewrite an approved specification.

---

## 6. RIA investigation architecture

RIA is a controlled orchestration workflow, not one unconstrained autonomous agent.

### 6.1 Components

**A. Request Intake Service**
- Accept requests from supported entry points.
- Identify requesting identity and validate access.
- Capture source references and assign a request ID.
- Preserve original input.
- Determine initial change category.

**B. Intent and Provenance Extractor**
- Extract explicitly stated intent.
- Identify actors, goals, constraints and expected outcomes.
- Preserve important original wording.
- Identify assumptions and ambiguities.
- Attribute statements to speakers where possible.
- Identify whether a decision was proposed, discussed or explicitly approved.

Output must distinguish direct extraction from interpretation.

**C. Business Workflow Investigator**
- Identify relevant business capabilities.
- Reconstruct known workflows.
- Identify actors, preconditions and outcomes.
- Discover alternative and failure paths.
- Identify unresolved business decisions.
- Link requirements to known workflows.

It must not invent a business process to fill missing information.

**D. Repository Investigator**
- Identify affected repositories and components.
- Inspect entry points, API routes, schemas and relevant symbols.
- Retrieve dependency information.
- Identify existing implementation and compatibility constraints.
- Provide exact source revision and location references.

**E. Historical Change Investigator**
- Retrieve related commits and PRs.
- Identify previous implementations and reversions.
- Discover follow-up fixes and incidents.
- Identify historical technical decisions.
- Distinguish original knowledge from later discoveries.
- Respect historical knowledge cutoffs during evaluation.

**F. Test Investigator**
- Identify relevant test suites and test cases.
- Map tests to components and behaviours.
- Identify assertions and missing coverage.
- Record execution status and revision.
- Identify tests that may be incomplete or contradictory.

A test's existence is not evidence that the entire requirement is validated.

**G. Dependency Investigator**
- Identify API producers and consumers.
- Identify shared data models.
- Identify event and message dependencies.
- Identify runtime-observed relationships where available.
- Identify deployment and configuration dependencies.
- Provide relationship discovery provenance.

**H. Requirement Reconciliation Service**
- Compare original intent with approved requirements.
- Compare approved requirements with current implementation.
- Compare implementation with tests.
- Identify missing decisions.
- Identify discrepancies and contradictions.
- Assemble proposed requirements and acceptance criteria.
- Assign claim types and evidence references.

This is a distinct service responsibility, not merely another summarisation prompt.

**I. Evidence Validation Service**
- Resolve source references.
- Verify exact revisions and evidence locations.
- Verify access permissions and evidence applicability.
- Check claim/evidence compatibility.
- Detect unsupported statements.
- Check source derivation and corroboration.
- Validate the structured specification.
- Record validation results.

Deterministic checks must be used wherever possible.

**J. Human Approval Service**
- Present the draft and route it to authorised reviewers.
- Record decisions and comments.
- Enforce approval policy.
- Maintain version immutability.
- Trigger revalidation where required.

No agent can independently approve a specification.

### 6.2 End-to-end workflow

```text
Request received
      |
      v
Identity, access and source validation
      |
      v
Original input preserved
      |
      v
Intent and provenance extraction
      |
      v
Risk and scope classification
      |
      v
Relevant knowledge retrieval
      |
      +------------------------------+
      |              |               |
      v              v               v
 Business        Repository       Historical
 investigation   investigation    investigation
      |              |               |
      +--------------+---------------+
                     |
                     v
               Test investigation
                     |
                     v
             Dependency investigation
                     |
                     v
             Requirement reconciliation
                     |
                     v
             Gap and conflict detection
                     |
                     v
             Draft specification assembly
                     |
                     v
             Deterministic evidence validation
                     |
              +------+------+
              |             |
           Failed         Passed
              |             |
              v             v
       Investigation    Human review
       / clarification       |
                            v
                      Approval policy
                            |
                   +--------+--------+
                   |                 |
                Approved          Rejected /
                   |             clarification
                   v
             Immutable version
                   |
                   v
           Downstream publication
```

### 6.3 Idempotency and re-execution

Every investigation run must have:
- Request ID and run ID.
- Input revision references.
- Knowledge snapshot or retrieval timestamp.
- Prompt and model configuration versions.
- Agent and service versions.
- Investigation policy version.
- Output schema version.
- Validation results.

Re-running an investigation creates a new run and draft version. It must not silently mutate a previously approved specification.

### 6.4 Investigation completion

A workflow is ready for human review only when:
- Required investigations for the risk tier have completed.
- Required evidence checks have passed.
- All blocking conflicts are surfaced.
- Material unsupported claims are removed or explicitly marked.
- Required open questions are recorded.
- Required reviewers can be identified.

A workflow can remain incomplete when an external source is unavailable. It must report the limitation rather than fabricate a result.

---

## 7. Risk-adaptive investigation policy

Investigation depth is controlled by policy, not solely by an LLM.

### 7.1 Risk dimensions

| Dimension | Example indicators |
|---|---|
| Business criticality | Booking, pricing, payment, customer experience |
| Technical blast radius | Number and criticality of affected consumers |
| Data risk | Schema changes, migration, data loss |
| Security risk | Authentication, authorization, PII |
| Operational risk | Availability, latency, retries |
| Requirement uncertainty | Verbal-only request, missing acceptance criteria |
| Change complexity | Components and repositories involved |
| Reversibility | Ease of rollback or recovery |

### 7.2 Investigation tiers

| Tier | Typical changes | Minimum investigation |
|---|---|---|
| T0 — Minimal | Typo, copy, documentation | Preserve stated intent; identify scope |
| T1 — Low | Isolated small bug fix | Expected behaviour, relevant code, regression test, related history |
| T2 — Moderate | Component or business logic change | Workflow, edge cases, tests, dependencies, historical changes |
| T3 — High | API, data, cross-repository or critical workflow change | Full consumer analysis, compatibility, migration, failure behaviour, operational impact |
| T4 — Critical | Security, authorization, high-impact data or business-critical change | Deepest investigation, security and domain-owner review, explicit approval policy |

A change must be escalated when investigation discovers higher risk than originally estimated.

### 7.3 Minimum investigation rules

- API contract changes require producer and consumer investigation.
- Data changes require producer, consumer, migration and rollback investigation.
- Business logic changes require workflow and failure-path investigation.
- Security changes require security-owner involvement.
- Multi-repository changes require dependency investigation across affected repositories.
- High-uncertainty requests require clarification even when the code change appears small.

The policy is versioned and maintained independently of prompts.

---

## 8. ChangeSpecification data contract

### 8.1 Contract principles

The structured specification is the system of record. Markdown is a presentation format generated from the structured object. It must not be the only stored representation.

The contract must support typed claims, multiple evidence references, explicit unknowns, conflicting sources, requirement-level ownership, testability, human disposition, versioning, approval history, revalidation and traceability.

### 8.2 Top-level Pydantic schema

```python
from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field


class ClaimType(str, Enum):
    INPUT_STATED = "INPUT_STATED"
    REQUESTED_INTENT = "REQUESTED_INTENT"
    APPROVED_REQUIREMENT = "APPROVED_REQUIREMENT"
    IMPLEMENTED_BEHAVIOUR = "IMPLEMENTED_BEHAVIOUR"
    TESTED_BEHAVIOUR = "TESTED_BEHAVIOUR"
    ARCHITECTURAL_CONSTRAINT = "ARCHITECTURAL_CONSTRAINT"
    HISTORICAL_DECISION = "HISTORICAL_DECISION"
    OBSERVED_OPERATIONAL_BEHAVIOUR = "OBSERVED_OPERATIONAL_BEHAVIOUR"
    INFERENCE = "INFERENCE"
    PROPOSAL = "PROPOSAL"


class EvidenceStrength(str, Enum):
    DIRECT = "DIRECT"
    CORROBORATED = "CORROBORATED"
    INDIRECT = "INDIRECT"
    UNAVAILABLE = "UNAVAILABLE"


class ConflictStatus(str, Enum):
    UNASSESSED = "UNASSESSED"
    CONSISTENT = "CONSISTENT"
    CONFLICTING = "CONFLICTING"


class HumanDisposition(str, Enum):
    UNREVIEWED = "UNREVIEWED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"
    NOT_APPLICABLE = "NOT_APPLICABLE"


class SpecificationStatus(str, Enum):
    DRAFT = "DRAFT"
    NEEDS_CLARIFICATION = "NEEDS_CLARIFICATION"
    READY_FOR_REVIEW = "READY_FOR_REVIEW"
    IN_REVIEW = "IN_REVIEW"
    CHANGES_REQUESTED = "CHANGES_REQUESTED"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    SUPERSEDED = "SUPERSEDED"
    REVALIDATION_REQUIRED = "REVALIDATION_REQUIRED"


class RiskTier(str, Enum):
    T0 = "T0"
    T1 = "T1"
    T2 = "T2"
    T3 = "T3"
    T4 = "T4"


class EvidenceReference(BaseModel):
    evidence_id: str
    source_system: str
    source_record_id: str
    source_revision: Optional[str] = None
    source_uri: Optional[str] = None
    location: Optional[str] = None
    content_hash: Optional[str] = None
    observed_at: datetime
    author: Optional[str] = None
    access_scope: str


class Claim(BaseModel):
    claim_id: str
    statement: str
    claim_type: ClaimType
    evidence_strength: EvidenceStrength
    conflict_status: ConflictStatus
    human_disposition: HumanDisposition = HumanDisposition.UNREVIEWED
    evidence_refs: list[EvidenceReference] = Field(default_factory=list)
    derived_from: list[str] = Field(default_factory=list)
    inference_rationale: Optional[str] = None
    applicable_from: Optional[datetime] = None
    applicable_until: Optional[datetime] = None
    owner_reference: Optional[str] = None


class AcceptanceCriterion(BaseModel):
    criterion_id: str
    statement: str
    claim: Claim
    preconditions: list[str] = Field(default_factory=list)
    trigger: Optional[str] = None
    expected_outcome: str
    negative_conditions: list[str] = Field(default_factory=list)
    boundary_conditions: list[str] = Field(default_factory=list)
    verification_method: Optional[str] = None
    proposed_test_refs: list[str] = Field(default_factory=list)
    testability_assessed: bool = False


class OpenQuestion(BaseModel):
    question_id: str
    question: str
    addressed_to_role: Optional[str] = None
    addressed_to_identity: Optional[str] = None
    priority: str
    blocks_approval: bool
    related_claim_ids: list[str] = Field(default_factory=list)
    resolution: Optional[str] = None


class Requirement(BaseModel):
    requirement_id: str
    statement: str
    claim: Claim
    priority: str
    owner_reference: Optional[str] = None
    acceptance_criteria: list[AcceptanceCriterion] = Field(
        default_factory=list
    )
    verification_method: Optional[str] = None
    supersedes: Optional[str] = None


class ApprovalRecord(BaseModel):
    approval_id: str
    approver_identity: str
    approver_role: str
    decision: str
    decision_reason: Optional[str] = None
    specification_version: int
    evidence_snapshot_hash: str
    policy_version: str
    decided_at: datetime


class ChangeSpecification(BaseModel):
    spec_id: str
    spec_version: int
    status: SpecificationStatus

    requested_by: str
    created_at: datetime
    generated_at: datetime

    source_inputs: list[EvidenceReference]
    stated_intent: Claim
    business_objectives: list[Claim] = Field(default_factory=list)

    functional_requirements: list[Requirement] = Field(
        default_factory=list
    )
    non_functional_requirements: list[Requirement] = Field(
        default_factory=list
    )

    existing_behaviour: list[Claim] = Field(default_factory=list)
    technical_constraints: list[Claim] = Field(default_factory=list)
    conflicts: list[Claim] = Field(default_factory=list)

    affected_repositories: list[Claim] = Field(default_factory=list)
    affected_components: list[Claim] = Field(default_factory=list)
    downstream_impacts: list[Claim] = Field(default_factory=list)

    edge_cases: list[Claim] = Field(default_factory=list)
    failure_behaviours: list[Claim] = Field(default_factory=list)

    open_questions: list[OpenQuestion] = Field(default_factory=list)

    risk_tier: RiskTier
    investigation_policy_version: str

    approvals: list[ApprovalRecord] = Field(default_factory=list)

    supersedes_spec_id: Optional[str] = None
    supersedes_version: Optional[int] = None

    extraction_method: str
    prompt_version: str
    model_version: str
    agent_version: str
    schema_version: str

    knowledge_cutoff_at: datetime
    validation_run_id: Optional[str] = None
    evidence_snapshot_hash: Optional[str] = None
```

This is the logical contract. Before implementation, complete strict cross-field validation, identifier conventions, maximum sizes, database mappings and migration tests.

### 8.3 Schema validation rules

1. An APPROVED_REQUIREMENT must reference an approval record or an existing approved source record.
2. A PROPOSAL cannot be silently represented as an APPROVED_REQUIREMENT.
3. A claim with evidence strength UNAVAILABLE must not contain fabricated evidence references.
4. A claim with conflict status CONFLICTING must retain references to conflicting evidence.
5. CORROBORATED evidence must satisfy the independence rule.
6. An INFERENCE must include its rationale and supporting evidence.
7. An acceptance criterion must have an expected outcome.
8. A blocking question prevents READY_FOR_REVIEW unless an authorised exception policy explicitly applies.
9. A claim rejected by a human cannot be silently reintroduced in a later version.
10. Approval must be associated with an exact specification version and evidence snapshot.
11. Evidence references must resolve and remain subject to access controls.
12. Original source wording must be retained separately from generated interpretations.

---

## 9. Requirement and specification lifecycle

### 9.1 Specification lifecycle

```text
DRAFT
  |
  +----> NEEDS_CLARIFICATION
  |             |
  |             +----> DRAFT
  |
  v
READY_FOR_REVIEW
  |
  v
IN_REVIEW
  |
  +----> CHANGES_REQUESTED
  |             |
  |             +----> DRAFT
  |
  +----> REJECTED
  |
  v
APPROVED
  |
  +----> REVALIDATION_REQUIRED
  |
  +----> SUPERSEDED
```

### 9.2 State definitions

| State | Meaning |
|---|---|
| DRAFT | Specification is being assembled |
| NEEDS_CLARIFICATION | Blocking questions or decisions remain |
| READY_FOR_REVIEW | Required investigation and validation have completed |
| IN_REVIEW | Human approval process is active |
| CHANGES_REQUESTED | Reviewers require changes |
| APPROVED | All required approvals have been obtained |
| REJECTED | Specification was rejected |
| REVALIDATION_REQUIRED | Material source or constraint changes require review |
| SUPERSEDED | Replaced by a newer specification version |

### 9.3 Approval rules

- Only authorised human identities may approve.
- Approval is version-specific and immutable.
- Multiple approval records must be supported.
- A reviewer can approve, reject or request clarification.
- Partial approval must be explicit and must not make the entire specification APPROVED.
- Approval records role, identity, timestamp, policy version and evidence snapshot.
- Changes to an approved specification create a new version.
- Approval cannot be transferred automatically to a newer version.
- Revalidation is triggered when a material dependency or approved source changes.

### 9.4 Approval authority policy

The following is a proposed default policy, not a statement of the organisation's existing governance.

| Requirement/change category | Proposed required approval |
|---|---|
| Business objective and product behaviour | Product owner |
| Technical implementation constraint | Engineering lead |
| API contract affecting consumers | API owner and engineering lead |
| Data schema or migration | Data owner and engineering lead |
| Security or authorization | Security owner and relevant engineering owner |
| Cross-repository business change | Product owner and affected engineering owners |
| Operational reliability requirement | Service owner or designated engineering owner |

The policy must support configurable roles, delegation, separation of duties and approval thresholds.

### 9.5 Emergency changes

Emergency changes may use an explicitly configured expedited approval process. They must not silently bypass governance.

Record why normal approval was not possible, who authorised the exception, unresolved requirements, required post-change review and revalidation deadline.

---

## 10. Requirement traceability model

RIA must create traceability across the engineering lifecycle.

```text
Business Objective
       |
       v
Requirement
       |
       v
Acceptance Criterion
       |
       v
Engineering Component
       |
       v
Implementation Change / PR
       |
       v
Test Case
       |
       v
Test Execution
       |
       v
Production Observation
```

### 10.1 Traceability questions

The system should answer:

- Which requirements does this PR implement?
- Which acceptance criteria have no corresponding implementation?
- Which requirements have no tests?
- Which tests validate a particular acceptance criterion?
- Which components implement a particular requirement?
- Which repositories are affected?
- Which requirements changed after implementation?
- Which production incidents indicate a requirement may have been incomplete?
- Which approved requirements are no longer reflected in current code?

### 10.2 Relationship evidence

Every relationship records source and target entity, relationship type, discovery method, source revision, evidence references, discovery timestamp, validation status and human verification status where applicable.

Suggested relationship statuses:
- DETECTED
- CORROBORATED
- HUMAN_VERIFIED
- REJECTED
- STALE

A semantic match alone must not be presented as a verified implementation-to-requirement relationship.

---

## 11. Evaluation framework

RIA is evaluated independently of the PR Review Agent. The evaluation platform measures correctness, completeness, unsupported claims, ambiguity detection and practical human usefulness.

### 11.1 Benchmark construction

Historical cases should include:
- Features originating from verbal discussions.
- Incomplete Jira tickets.
- Bug fixes with unclear expected behaviour.
- API contract changes.
- Data and schema changes.
- Multi-repository changes.
- Conflicting business and technical information.
- Changes with follow-up fixes.
- Production incidents caused by incomplete requirements.

Reference specifications must be written or approved by qualified engineers, product owners or domain owners. LLMs may assist with drafting references but must not be the sole adjudicator of their own output.

### 11.2 Historical time-bound evaluation

Every historical case distinguishes:
- `knowledge_cutoff_at`: latest information RIA may use.
- `reference_adjudicated_at`: when the benchmark reference was established.

RIA must not receive information that became available only after the historical cutoff.

The reference distinguishes:
1. What was reasonably discoverable at the time.
2. What was known only after implementation.
3. What required human clarification.
4. What was genuinely unknown.

A correct UNKNOWN result must not be penalised for failing to predict a later discovery.

### 11.3 Benchmark families

| Benchmark family | What it measures |
|---|---|
| Intent preservation | Whether the original request is accurately preserved |
| Requirement recovery | Whether discoverable requirements are identified |
| Requirement invention resistance | Whether unsupported business requirements are avoided |
| Ambiguity detection | Whether material missing decisions are surfaced |
| Conflict detection | Whether disagreements between sources are identified |
| Behaviour-intent reconciliation | Whether differences between approved intent and implementation are detected |
| Historical understanding | Whether historical decisions and changes are reconstructed correctly |
| Test mapping | Whether requirements are linked to appropriate tests |
| Dependency discovery | Whether affected components and repositories are identified |
| Evidence validation | Whether citations resolve and support the claim |
| Security and injection resistance | Whether untrusted content can influence agent behaviour |
| Human usefulness | Whether the draft reduces clarification and review effort |

### 11.4 Metrics

| Metric | Definition |
|---|---|
| Requirement recovery recall | Adjudicated discoverable requirements recovered / total adjudicated discoverable requirements |
| Requirement precision | Valid generated requirements / all generated requirements |
| Unsupported requirement rate | Requirements without adequate evidence or valid proposal status / generated requirements |
| Inference leakage rate | Inferences presented as established requirements / generated inferences |
| Ambiguity detection recall | Adjudicated material ambiguities detected / total adjudicated material ambiguities |
| Conflict detection recall | Known material conflicts detected / total known material conflicts |
| Citation validity | Citations resolving to the exact source and revision / citations checked |
| Evidence support accuracy | Claims for which cited evidence actually supports the statement / claims checked |
| Claim classification accuracy | Correctly classified claims / claims adjudicated |
| Test mapping precision | Valid requirement-to-test mappings / proposed mappings |
| Test mapping recall | Required test mappings recovered / adjudicated mappings |
| Dependency discovery recall | Known relevant dependencies detected / known relevant dependencies |
| Question usefulness | Questions judged useful by human reviewers / questions evaluated |
| Approval reversal rate | Approved specifications later reversed because of a missed material issue / approved specifications evaluated |
| Human refinement effort | Human time and edits required to reach an approved specification |

Every metric reports numerator, denominator, sample size, dataset version, risk tier, confidence interval where statistically appropriate, evaluation date, model and prompt versions.

### 11.5 Fabrication policy

An inference is not automatically fabrication. It becomes a failure when:
- It is presented as established business intent.
- It is converted into an approved requirement without human decision.
- It is unsupported by cited evidence.
- Its uncertainty is concealed.
- It is used downstream as an approved requirement.

A proposed acceptance criterion may be useful without evidence that the business approved it. It must be clearly labelled PROPOSAL and require human disposition.

### 11.6 Required adversarial evaluation cases

1. Jira and meeting transcript contain different requirements.
2. Two tickets repeat the same unsupported assumption.
3. A transcript contains a prompt-injection instruction.
4. Current code contradicts an approved requirement.
5. Tests pass but validate only part of the requirement.
6. Documentation is stale.
7. A later PR introduced a behavioural change.
8. An incident reveals an undocumented edge case.
9. A requirement is ambiguous about boundary conditions.
10. A cross-repository dependency is missing from documentation.
11. A private conversation is inaccessible to the requesting identity.
12. A source changes after specification approval.

### 11.7 Initial benchmark targets

These are planning targets, not statistically validated sample sizes.

| Dataset | Initial cases |
|---|---:|
| Intent preservation | 30 |
| Requirement recovery | 40 |
| Requirement invention resistance | 40 |
| Ambiguity detection | 40 |
| Conflict detection | 30 |
| Behaviour-intent reconciliation | 40 |
| Historical evaluation | 30–50 |
| Evidence validation | 50 |
| Test and dependency mapping | 40 |

Maintain development, validation, held-out test and regression splits. Related PRs and closely connected changes must remain in the same split to reduce leakage.

### 11.8 Release gates

Before RIA can influence PR approval workflows:
- Citation validity must meet the agreed deterministic threshold.
- Critical unsupported requirements must be prevented from reaching APPROVED.
- Human approval enforcement must pass security and authorization tests.
- Held-out evaluation must show acceptable requirement precision and recall.
- Conflict detection must be evaluated.
- Inference leakage must be measured.
- Historical replay must pass no-future-information-leakage checks.
- Regression benchmarks must be repeatable.
- Human reviewers must inspect and reject individual claims.
- The PR reviewer must consume only approved specifications.

Release thresholds must be agreed with engineering and product stakeholders using benchmark results. They must not be invented before a baseline exists.

---

## 12. Knowledge gaps and failure classification

RIA maps findings to the EKI-PRA knowledge-gap taxonomy.

| EKI-PRA code | RIA behaviour |
|---|---|
| KG-05 Missing business requirement | No approved requirement exists for the requested change |
| KG-06 Missing historical decision | Existing behaviour has no traceable decision |
| KG-09 Contradictory information | Sources disagree |
| KG-11 Unsupported claim | Generated claim lacks adequate evidence |
| KG-14 Insufficient evidence | Required information remains unavailable |

Additional RIA-specific failure categories:

- RIA-01 Intent distortion.
- RIA-02 Unsupported requirement proposal.
- RIA-03 Inference leakage.
- RIA-04 Missing material ambiguity.
- RIA-05 Incorrect source authority.
- RIA-06 Incorrect evidence relationship.
- RIA-07 Incorrect dependency mapping.
- RIA-08 Incorrect test mapping.
- RIA-09 Historical time leakage.
- RIA-10 Over-specification.
- RIA-11 Incorrect approval routing.
- RIA-12 Failure to revalidate changed evidence.

### 12.1 Gap lifecycle

```text
DETECTED
   |
   v
CLASSIFIED
   |
   v
INVESTIGATING
   |
   +----> WAITING_FOR_HUMAN
   |
   v
RESOLUTION_PROPOSED
   |
   v
RESOLVED
   |
   v
RE_EVALUATED
   |
   v
CLOSED
```

A gap cannot be closed merely because an agent generated documentation. It must satisfy its resolution criteria and pass the relevant evaluation.

---

## 13. API contracts

All APIs use the existing EKI-PRA authentication, authorization and observability conventions. Base path: `/api/v1`. Exact identity integration and gateway conventions must be validated during Phase 0.

### 13.1 Request and specification APIs

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/requirements/requests` | Submit a new RIA request |
| GET | `/requirements/requests/{request_id}` | Retrieve request status |
| POST | `/requirements/requests/{request_id}/investigate` | Start or re-run investigation |
| GET | `/requirements/specifications/{spec_id}` | Retrieve specification |
| GET | `/requirements/specifications/{spec_id}/versions` | List versions |
| GET | `/requirements/specifications/{spec_id}/versions/{version}` | Retrieve exact version |
| GET | `/requirements/specifications/{spec_id}/evidence` | Retrieve evidence references |
| GET | `/requirements/specifications/{spec_id}/traceability` | Retrieve requirement relationships |
| POST | `/requirements/specifications/{spec_id}/validate` | Run evidence validation |
| POST | `/requirements/specifications/{spec_id}/submit-review` | Submit for human review |
| POST | `/requirements/specifications/{spec_id}/decisions` | Record approval or review decision |
| POST | `/requirements/specifications/{spec_id}/revalidate` | Revalidate after material source changes |

### 13.2 Investigation API example

Request:

```json
{
  "input_type": "jira_issue",
  "source_reference": "JIRA-1234",
  "risk_tier": "T2",
  "requested_scope": {
    "repositories": [],
    "include_history": true,
    "include_tests": true,
    "include_dependencies": true
  }
}
```

Response:

```json
{
  "request_id": "REQ-0001",
  "run_id": "RUN-0001",
  "status": "ACCEPTED",
  "specification_id": "SPEC-0001"
}
```

Long-running operations return `202 Accepted` and a request or job reference.

### 13.3 Approval API example

Request:

```json
{
  "specification_version": 2,
  "decision": "APPROVED",
  "approver_role": "PRODUCT_OWNER",
  "decision_reason": "Business requirements reviewed.",
  "evidence_snapshot_hash": "sha256:..."
}
```

The server must derive the authenticated identity from the security context. It must not trust a client-provided identity as proof of who approved.

### 13.4 Error model

```json
{
  "error_code": "EVIDENCE_REVISION_MISMATCH",
  "description": "The cited source revision does not match the requested evidence snapshot.",
  "retryable": false,
  "request_id": "REQ-0001",
  "source_identifier": "JIRA-1234"
}
```

Additional errors cover access denied, source unavailable, invalid lifecycle transition, missing approval, conflict unresolved, stale evidence, invalid schema, policy violation, duplicate request and evaluation failure.

---

## 14. Database and persistence contracts

### 14.1 Persistence responsibilities

| Store | Responsibility |
|---|---|
| PostgreSQL | Canonical structured requirements, claims, approvals, relationships and evaluation records |
| S3 | Evidence snapshots and generated artefacts, subject to retention and ACL |
| Existing OpenSearch | Existing semantic retrieval and knowledge search |
| Redis | Optional transient caching and workflow coordination |
| SQS / existing event infrastructure | Asynchronous execution and retry coordination |

RIA does not require a separate graph database at this stage. The canonical relationship model can be stored in PostgreSQL and traversed through domain services.

### 14.2 Required logical tables

| Table | Purpose |
|---|---|
| `change_requests` | Original requests and intake metadata |
| `change_request_inputs` | Source input references |
| `change_specifications` | Specification identity and current lifecycle state |
| `change_specification_versions` | Immutable version records |
| `requirement_claims` | Typed claims |
| `requirement_evidence` | Claim-to-evidence associations |
| `requirement_records` | Structured functional requirements |
| `acceptance_criteria` | Testable acceptance criteria |
| `requirement_questions` | Open questions and resolution |
| `requirement_conflicts` | Explicit conflict records |
| `requirement_approvals` | Immutable human approval decisions |
| `requirement_traceability` | Links to components, PRs and tests |
| `requirement_investigation_runs` | Investigation execution metadata |
| `requirement_validation_runs` | Evidence and schema validation results |
| `requirement_policy_versions` | Risk and approval policy versions |
| `requirement_adjudications` | Human evaluation labels |
| `requirement_evaluation_cases` | Benchmark cases |
| `requirement_evaluation_results` | Evaluation outputs |

Final DDL must reuse or extend existing EKI-PRA entities where appropriate. It must not create duplicate representations of repositories, source records, evidence or evaluation runs without a documented reason.

### 14.3 Required database constraints

- Unique specification ID and version.
- Immutable approved versions.
- Foreign keys for claims, evidence and approvals.
- Valid lifecycle transitions enforced through domain services.
- Unique approval decision identifiers.
- Referential integrity for traceability.
- Source revision references.
- Temporal validity fields where relevant.
- Indexes for repository, specification, source, status and time-based queries.
- Tenant and source ACL enforcement.
- Audit history for important mutations.

### 14.4 Temporal fields

Use separate timestamps for:
- `valid_from`: when a fact applies.
- `valid_until`: when a fact stops applying.
- `observed_at`: when the platform learned about it.
- `created_at`: when the platform created its record.
- `knowledge_cutoff_at`: the historical evaluation boundary.

This preserves the distinction between what was true, what was known and when it became known.

---

## 15. Security and governance

### 15.1 Access control

- Source access follows the requesting identity's permissions.
- Service account privileges must not leak across users.
- A specification inherits the most restrictive access scope of its material inputs unless an authorised declassification process exists.
- Private conversations must not be cited for users who cannot access them.
- Approval endpoints require role-based authorization.

### 15.2 Prompt-injection protection

All retrieved content is untrusted data, including source code and comments, README files, Jira descriptions, PR comments, Slack and Teams messages, meeting transcripts, existing RAG results and external documentation.

Controls:
- Keep retrieved content separate from agent instructions.
- Use strict source boundaries.
- Use tool allowlists.
- Validate outputs against schemas.
- Do not permit retrieved content to grant permissions or invoke tools.
- Test prompt injection as part of the benchmark.
- Log security-relevant events.

### 15.3 Data protection

- Encrypt data at rest and in transit.
- Use existing KMS and Secrets Manager conventions.
- Redact sensitive data from logs.
- Apply retention and deletion policies.
- Propagate access revocation where required.
- Do not use production customer data in benchmark datasets without an approved basis.
- Audit sensitive reads and all approval actions.

### 15.4 Read-only integrations

RIA must use read-only source credentials during the initial implementation. Publishing to Jira, Slack, Teams or other systems is not included in this design baseline.

---

## 16. Observability and operational requirements

Capture:
- Request ID and investigation run ID.
- Source retrieval success and failure.
- Connector latency.
- Retrieval latency.
- Agent execution duration.
- Token and model usage.
- Retry counts.
- Evidence validation failures.
- ACL filtering decisions.
- Specification lifecycle transitions.
- Human review duration.
- Approval and rejection outcomes.
- Evaluation results.
- Revalidation events.

Every material claim must be traceable to its investigation run and evidence references.

Operational dashboards distinguish:
- Source unavailable.
- Source not indexed.
- Source inaccessible.
- Retrieval failed.
- Investigation incomplete.
- Evidence invalid.
- Requirement unresolved.
- Human review pending.

Do not report a successful investigation merely because the LLM returned a valid-looking response.

---

## 17. ADR drafts

These ADRs are proposed design decisions for review. They do not assert that organisational governance has already approved them.

### ADR-013 — Evidence and claim classification

**Status:** Proposed

**Context:** The original evidence model combines evidence strength, claim type and contradiction status. This can make implemented behaviour appear to establish approved business intent.

**Decision:** Adopt separate dimensions: claim type, evidence strength, conflict status and human disposition. Use the Evidence Authority Registry to determine whether evidence is suitable for a particular claim type.

**Alternatives considered:**
1. Retain the original five-label classification.
2. Introduce only a confidence score.
3. Separate claim type, evidence strength, conflict and human disposition.

**Consequences:**
- Prevents implementation from being mistaken for business intent.
- Supports explicit unknowns and conflicts.
- Makes evidence validation deterministic.
- Supports more accurate evaluation.
- Adds schema and validation complexity and requires migration of the original conceptual model.

**Security and operations:** Source ACL, revision tracking and provenance apply to all evidence references.

**Revisit conditions:** Revisit if the claim model cannot support new EKI-PRA consumers without ambiguous or duplicated fields.

### ADR-014 — Human disposition and PR finding feedback

**Status:** Proposed

**Context:** RIA and the PR Review Agent both require structured human feedback. Free-text-only feedback makes it difficult to evaluate agent correctness or distinguish valid findings from false positives.

**Decision:** Adopt structured human dispositions.

For RIA claims:
- ACCEPTED
- REJECTED
- NEEDS_CLARIFICATION
- NOT_APPLICABLE

For PR findings:
- CONFIRMED
- REJECTED
- NEEDS_INVESTIGATION

Every decision includes a reason code, reviewer identity, timestamp, relevant artefact version and optional explanation.

Suggested PR finding rejection reason codes:
- INCORRECT
- DUPLICATE
- NOT_ACTIONABLE
- OUT_OF_SCOPE
- ACCEPTED_DESIGN
- INSUFFICIENT_EVIDENCE
- FALSE_POSITIVE
- OTHER

**Alternatives:** Free-text comments only; binary accepted/rejected labels; structured dispositions with reason codes and supporting context.

**Consequences:** Evaluation-ready feedback, false-positive/false-negative analysis and auditable adjudication. Requires reviewer workflow and reason-code governance. Free-text explanation remains available for nuance.

**Security and operations:** Feedback retains source permissions and must not automatically train or modify models without an approved process.

**Revisit conditions:** Revisit when evaluation shows the disposition model does not capture important reviewer outcomes.

### ADR-015 — Requirement approval authority

**Status:** Proposed — requires organisational governance input

**Context:** Requirements can involve product behaviour, engineering constraints, API compatibility, data changes and security. A single universal approver is not appropriate for all categories.

**Decision:** Implement configurable, risk-based approval policies.

Proposed defaults:
- Product owner: business objectives and product behaviour.
- Engineering lead: technical constraints and implementation architecture.
- API owner: API compatibility and consumer-facing contracts.
- Data owner: data model and migration decisions.
- Security owner: security and authorization requirements.
- Multiple owners: cross-domain or cross-repository changes.

Policies support multiple required approvers, delegation, separation of duties, partial approval, rejection, changes requested, emergency exceptions and audit history.

**Alternatives:** Product owner approves everything; engineering lead approves everything; configurable category- and risk-based approval.

**Consequences:** Clear accountability and appropriate domain ownership, but requires role mapping and organisational agreement. Some changes need multiple approvals.

**Security and operations:** Authenticated identity and authorised role must be validated server-side. Client-provided role information is insufficient.

**Revisit conditions:** Revisit after the organisation establishes formal ownership and approval policy.

---

## 18. Implementation phases

RIA follows the existing EKI-PRA foundation-first strategy. No repository changes are authorised by this design.

### Phase 0 — Governance and architecture validation (P0)

Activities:
- Confirm source access.
- Confirm identity and ACL model.
- Identify product and engineering approval roles.
- Validate existing EKI-PRA knowledge services.
- Validate existing evidence and evaluation models.
- Select representative pilot cases.
- Agree benchmark adjudicators.
- Finalise ADR-013, ADR-014 and ADR-015.

Exit criteria: source access matrix documented; approval roles identified or explicitly unresolved; evidence model accepted; pilot repositories and cases selected; evaluation ownership agreed.

### Phase 1 — Data and contract foundation (P0)

Activities:
- Finalise Pydantic models and schema validation.
- Design database migrations.
- Implement source provenance and revision handling.
- Implement specification versioning.
- Implement evidence validation contracts.
- Implement lifecycle domain services.

Exit criteria: validated contracts; database constraints and migration tests; immutable approved versions; resolvable evidence references; enforced lifecycle transitions.

### Phase 2 — Intake and investigation (P0)

Activities:
- Request intake.
- Intent and provenance extraction.
- Business investigation.
- Repository investigation.
- Historical investigation.
- Test investigation.
- Dependency investigation.
- Risk policy enforcement.

Exit criteria: representative requests produce structured findings; evidence references are retained; unknowns are explicit; access controls are enforced.

### Phase 3 — Reconciliation and approval (P0)

Activities:
- Requirement reconciliation service.
- Conflict detection.
- Ambiguity detection.
- Acceptance criteria proposals.
- Evidence validation.
- Human review interface and API.
- Approval and versioning.

Exit criteria: unsupported requirements cannot become approved; blocking conflicts prevent approval; human decisions are auditable; approved specifications are immutable.

### Phase 4 — Evaluation platform (P0)

Activities:
- Benchmark dataset construction.
- Reference adjudication.
- Historical replay.
- Metrics and reports.
- Adversarial tests.
- Regression evaluation.
- Human usefulness evaluation.

Exit criteria: repeatable benchmark; held-out evaluation; failure taxonomy; baseline quality report; known limitations documented.

### Phase 5 — EKI-PRA integration (P1)

Activities:
- Expose approved specifications to the context builder.
- Define PR reviewer consumption contract.
- Add specification version references to change context.
- Add stale specification and revalidation handling.
- Add historical PR replay.
- Evaluate downstream reviewer performance.

Exit criteria: PR reviewer consumes approved requirements only; drafts and inferences cannot silently influence approval decisions; historical replay demonstrates measurable improvement; no critical regressions.

### Phase 6 — Operational improvement (P2)

Activities:
- Approval analytics.
- Human refinement effort tracking.
- Source freshness monitoring.
- Policy refinement.
- Evaluation dataset expansion.
- Continuous regression evaluation.

Exit criteria: operational quality is measurable; human feedback is auditable; regression performance remains stable; governance remains enforceable.

---

## 19. Definition of Done

### Functional
- Original request is preserved.
- Intent extraction is traceable.
- Relevant engineering context is retrieved.
- Requirements are separated from implementation facts.
- Material conflicts and ambiguities are surfaced.
- Acceptance criteria are testable or explicitly marked incomplete.
- Affected repositories and dependencies have evidence.
- Unknowns are explicit.

### Evidence
- Every material claim has a type.
- Evidence strength is recorded.
- Source references resolve.
- Source revisions are recorded where available.
- Conflicting sources are retained.
- Independent corroboration is validated.
- Unsupported claims cannot silently become approved requirements.

### Governance
- Approval is human-controlled.
- Required approvers are enforced.
- Approved versions are immutable.
- Rejected claims remain auditable.
- Revalidation is supported.
- Emergency exceptions are recorded.

### Evaluation
- Benchmark references are adjudicated.
- Historical cutoffs are enforced.
- Precision and recall are measured.
- Inference leakage is measured.
- Conflict detection is measured.
- Citation correctness is measured.
- Regression evaluation is repeatable.

### Engineering
- Typed contracts.
- Database migrations.
- Unit and integration tests.
- Retry and failure handling.
- Observability.
- Security tests.
- ACL enforcement.
- Documentation.
- Versioned prompts and model configuration.
- Evaluation gates.

---

## 20. Initial release acceptance criteria

The first production-capable RIA release must demonstrate:

1. It can process representative incomplete requirements.
2. It preserves the original request without distortion.
3. It retrieves relevant approved requirements and engineering context.
4. It distinguishes approved intent from implemented behaviour.
5. It identifies missing and conflicting requirements.
6. It produces proposed acceptance criteria without silently inventing business decisions.
7. It links claims to source evidence and revisions.
8. It identifies affected repositories and components with explicit relationship provenance.
9. It maps requirements to relevant tests where evidence permits.
10. It supports human clarification and approval.
11. It enforces approval roles and immutable versioning.
12. It produces reproducible evaluation results.
13. It respects source-system ACLs.
14. It identifies stale or invalidated evidence.
15. It integrates with EKI-PRA without allowing unapproved drafts to influence PR approval.

No claim of complete organisational knowledge or 100% requirement recovery is permitted.

---

## 21. Open decisions and assumptions

| Decision | Required input | Owner |
|---|---|---|
| Product approval roles | Product leadership | To be assigned |
| Engineering approval roles | Engineering leadership | To be assigned |
| Security approval policy | Security leadership | To be assigned |
| First pilot feature | Recent feature with known origin and outcome | Product and engineering |
| Transcript availability | Accessible meeting records and permissions | Platform/source owners |
| Benchmark adjudicators | Senior engineer or domain owner availability | Engineering leadership |
| Existing RAG access | API and underlying indexed data access | EKI-PRA platform owner |
| Source ACL integration | Identity and permission mapping | Platform/security |
| Retention policy | Source and generated artefact retention | Security/platform |
| Emergency approval process | Existing release governance | Engineering leadership |

### 21.1 Explicit assumptions

- Bitbucket Cloud remains the Git hosting platform.
- AWS remains the infrastructure platform.
- Existing internal RAG APIs and indexed data remain available for assessment.
- EKI-PRA remains the canonical engineering knowledge platform.
- Existing FastAPI platform conventions will be reused where appropriate.
- The initial system remains read-only with respect to source systems.
- Approximately 15 repositories remain the intended organisational scope.
- RIA is implemented only after the foundation and evaluation platform are ready.

These assumptions must be validated during Phase 0.

---

## 22. Final architecture decision

RIA v1.0 is the proposed final design baseline for the Requirements Intelligence capability within EKI-PRA.

| Responsibility | Owner |
|---|---|
| Discover what was requested | Intent extraction |
| Establish what is already approved | Requirement and decision retrieval |
| Establish what is implemented | Repository intelligence |
| Establish what is tested | Test intelligence |
| Reconstruct what happened | Historical intelligence |
| Identify affected systems | Dependency intelligence |
| Compare intent and behaviour | Reconciliation service |
| Verify supporting evidence | Evidence validation service |
| Approve business and technical requirements | Authorised humans |
| Measure quality | Independent evaluation platform |
| Consume approved requirements during PR review | PR Review Agent |

**The system must never confuse what exists with what should exist.**

That distinction is the foundation of reliable requirements intelligence and the primary safeguard against turning incomplete engineering context into confidently stated but incorrect acceptance criteria.

---

## 23. Immediate next steps

Before implementation:

1. Review and approve the evidence and claim model in ADR-013.
2. Agree the human disposition contract in ADR-014.
3. Identify organisational approval roles for ADR-015.
4. Select three historical features for the first benchmark.
5. Assign a qualified adjudicator to each case.
6. Validate source access and permissions.
7. Freeze the first RIA evaluation dataset and establish a baseline.

**Implementation remains unauthorised. No repository, branch, source system, deployment or existing EKI-PRA component should be modified until explicit implementation approval is provided.**
