# GitHub Economic Agent Network (GEAN)

## Technical Specification v0.1

**Structural Capital & Virtual Value Circulation**

| Field | Value |
|---|---|
| Specification | GEAN |
| Version | 0.1.0 |
| Status | Draft |
| Architecture | Decentralized |
| Execution Scope | Virtual Only |
| Governance | Human Sovereignty |
| Financial Settlement | Prohibited |

---

## 1. Purpose

GitHub Economic Agent Network (GEAN) defines a
decentralized architecture for structural asset tracking,
asset lineage, contribution evidence, virtual value
allocation, and human-governed economic activity.

GEAN connects existing structural and knowledge protocols
without requiring a centralized economic operating system.

The primary objectives of GEAN v0.1 are:

1. Preserve identifiable structural assets.
2. Maintain traceable asset lineage.
3. Record structural reuse and contribution evidence.
4. Validate virtual value allocations.
5. Prevent duplicate allocation.
6. Preserve authorized virtual value totals.
7. Enforce human-defined governance boundaries.
8. Prohibit real-world financial settlement.

GEAN v0.1 defines a local validation model.

Distributed operation and actual economic settlement
are outside the scope of this specification.

---

## 2. Normative Terminology

The following terms indicate requirement levels.

| Term | Meaning |
|---|---|
| MUST | Mandatory requirement |
| MUST NOT | Mandatory prohibition |
| SHOULD | Recommended requirement |
| SHOULD NOT | Recommended avoidance |
| MAY | Optional behavior |

A conforming implementation MUST satisfy all applicable
MUST and MUST NOT requirements.

---

## 3. Definitions

### 3.1 Structural Asset

An identifiable reusable knowledge structure.

Examples:

- Question
- Concept
- Structure
- Protocol
- Implementation
- Validation record
- Failure record

### 3.2 Structural Capital

A collection of reusable structural assets that may
support future reasoning, design, implementation,
validation, or integration.

Structural capital does not automatically constitute
financial capital or legally recognized property.

### 3.3 Asset Lineage

A recorded derivation relationship between identifiable
structural asset versions.

### 3.4 Usage Event

A record describing the use of a structural asset
within an identifiable activity or outcome.

### 3.5 Contribution Evidence

Information supporting a claim that a structural asset
contributed to an identifiable outcome.

The presence of an evidence reference does not itself
prove the validity of the contribution claim.

### 3.6 Virtual Credit

Virtual Credit (VC) is a non-convertible experimental
allocation unit.

VC MUST NOT be interpreted as money, cryptocurrency,
a redeemable token, or a financial obligation.

### 3.7 Distribution Event

A record allocating authorized virtual value to one
or more structural assets.

### 3.8 Reserved Value

A portion of authorized virtual value that remains
unallocated.

### 3.9 Governance Boundary

A human-defined set of permissions, restrictions,
approval requirements, and operational states.

### 3.10 Economic Transition Gate

A conceptual boundary separating virtual economic
activity from real-world financial activity.

The gate MUST remain closed in GEAN v0.1.

---

## 4. Architectural Principles

GEAN defines the following ten core principles.

| ID | Principle |
|---|---|
| GEAN-P01 | Human Sovereignty |
| GEAN-P02 | Structural Preservation |
| GEAN-P03 | Origin and Lineage Traceability |
| GEAN-P04 | Verified Contribution |
| GEAN-P05 | Virtual Value Conservation |
| GEAN-P06 | Duplicate Allocation Prevention |
| GEAN-P07 | Virtual-Real Separation |
| GEAN-P08 | Ledger Independence |
| GEAN-P09 | Decentralized Interoperability |
| GEAN-P10 | Voluntary Knowledge Circulation |

All GEAN operations MUST remain within
human-defined governance boundaries.

Participation in virtual value allocation
MUST remain voluntary.

Knowledge circulation MUST NOT depend on
mandatory economic participation.

---

## 5. Structural Capital Principles

### 5.1 Structural Preservation Principle (SPP)

Structural reuse SHOULD preserve identifiable
references to original assets.

A conforming architecture SHOULD support:

- Original asset preservation
- Asset version references
- Origin traceability
- Derived structure preservation
- Validation record preservation
- Failure condition preservation

Preservation MUST respect applicable licenses,
permissions, privacy requirements, and access restrictions.

SPP is an architectural principle rather than
a mathematical conservation law.

### 5.2 Structural Compound Effect (SCE)

Structural Compound Effect describes the potential
development of reusable capability through:

1. Derivation
2. Composition
3. Reactivation

#### Derivation

```text
Asset A
  |
  +---- Asset B
  +---- Asset C
  +---- Asset D
```

A simplified branching model MAY be expressed as:

```math
N_n = N_0 r^n
```

This expression describes hypothetical structural
quantity under a constant branching assumption.

It does not measure structural quality or value.

#### Composition

```text
Asset A ----\
Asset B -----+----> Asset D
Asset C ----/
```

Independent assets MAY be combined to support
new structural capabilities.

#### Reactivation

Previously accumulated structures MAY become
useful under new technological conditions.

SCE is non-normative in v0.1.

### 5.3 Structural Debt (SD)

Structural debt describes factors that reduce
the effective usefulness of structural capital.

Examples include:

- Duplicate structures
- Conflicting definitions
- Broken dependencies
- Missing lineage
- Unverified assumptions
- Maintenance burdens
- Obsolescence

A conceptual development model is:

```math
\Delta K_{\mathrm{eff}} = G + R + C + A - D
```

Where:

- G: Generation
- R: Reuse
- C: Composition
- A: Reactivation
- D: Structural debt

This model requires a common measurement scale
before quantitative use.

Numerical structural debt evaluation is outside
the scope of v0.1.

### 5.4 Structural Optionality (SO)

Structural Optionality represents future design
possibilities supported by preserved structural assets.

It MUST NOT be interpreted as a financial option,
market valuation, or guaranteed economic return.

---

## 6. Three Circulation Systems

GEAN defines three logically independent
circulation systems.

### 6.1 Knowledge Circulation

```text
Question
    |
    v
Reasoning
    |
    v
Structural Asset
    |
    v
Reuse / Derivation / Composition
    |
    v
New Structural Asset
```

### 6.2 Virtual Value Circulation

```text
Usage Event
    |
    v
Contribution Evidence
    |
    v
Contribution Evaluation
    |
    v
Virtual Allocation
    |
    v
Structural Development
```

### 6.3 Monetary Circulation

```text
Authorized Budget
    |
    v
Economic Activity
    |
    v
Financial Settlement
    |
    v
Monetary Return
```

Knowledge circulation and virtual value circulation
MAY operate independently of monetary circulation.

Monetary circulation MUST NOT be executed
by a GEAN v0.1 implementation.

---

## 7. Logical Architecture

GEAN defines eight logical architectural layers.

| Layer | Responsibility |
|---|---|
| L1 | Structural asset description |
| L2 | Concept and reasoning lineage |
| L3 | Usage evidence |
| L4 | Contribution evaluation |
| L5 | Virtual value allocation |
| L6 | Financial settlement |
| L7 | Service circulation |
| L8 | Boundary governance |

L1 through L5 define the virtual operating domain.

L6 and L7 are reserved for future economic integration.

L8 governs all architectural layers.

```text
+----------------------------------------+
| HUMAN SOVEREIGNTY                      |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| L8: BOUNDARY GOVERNANCE                |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| L1: Structural Assets                  |
| L2: Asset Lineage                      |
| L3: Usage Evidence                     |
| L4: Contribution Evaluation           |
| L5: Virtual Value Allocation          |
+----------------------------------------+
                    |
                    v
+----------------------------------------+
| ECONOMIC TRANSITION GATE               |
| CLOSED                                 |
+----------------------------------------+
                    X
+----------------------------------------+
| L6: Financial Settlement              |
| L7: Service Circulation                |
| FUTURE EXTENSIONS                      |
+----------------------------------------+
```

The layers represent responsibilities rather
than mandatory independent software services.

---

## 8. Triple Ledger Architecture

GEAN defines three logically independent ledgers.

### 8.1 Structure Ledger

The Structure Ledger records:

- Asset identity
- Asset type
- Repository reference
- Version reference
- Parent asset references
- Structural lineage

### 8.2 Value Ledger

The Value Ledger records:

- Usage events
- Contribution evidence references
- Distribution events
- Virtual value allocations
- Reserved virtual value
- Approval records
- Governance state

### 8.3 Money Ledger

The Money Ledger represents future external
financial records.

It is not implemented in GEAN v0.1.

### 8.4 Ledger Independence

The existence of a structural asset MUST NOT
automatically establish virtual value.

The existence of virtual value MUST NOT
automatically establish monetary value.

```text
Structure Ledger
       |
       v
Value Ledger
       |
       v
Transition Gate
       X
Money Ledger
```

VC records MUST NOT be treated as financial balances.

The three ledgers are logical domains.

Separate physical databases are not required in v0.1.

---

## 9. Validation Dataset

GEAN v0.1 validates a finite local dataset
consisting of two record groups:

1. Asset lineage dataset
2. Value event dataset

### 9.1 Asset Lineage Dataset

The asset lineage dataset defines:

- Schema version
- Dataset type
- Registered structural assets

### 9.2 Value Event Dataset

The value event dataset defines:

- Schema version
- Dataset type
- Usage events
- Distribution events

Every value event dataset MUST be validated
against an asset lineage dataset.

Identifiers MUST be resolved within the
associated validation dataset.

Global distributed identity resolution
is outside the scope of v0.1.

### 9.3 Schema Version

The schema version MUST be:

```json
"schema_version": "0.1"
```

Unsupported schema versions MUST be rejected.

### 9.4 Dataset Type

Supported dataset types are:

```text
asset_lineage
value_events
```

Unknown dataset types MUST be rejected.

---

## 10. Structural Asset Model

### 10.1 Asset Record

A structural asset record MUST contain:

| Field | Type | Required |
|---|---|---|
| asset_id | string | Yes |
| asset_type | string | Yes |
| name | string | Yes |
| repository | string | Yes |
| version | string | Yes |
| parents | array of strings | Yes |

Example:

```json
{
  "asset_id": "ASSET-A",
  "asset_type": "concept",
  "name": "Original Concept",
  "repository": "https://github.com/example/concept",
  "version": "v0.1.0",
  "parents": []
}
```

### 10.2 Asset Identity

An asset identifier MUST identify a single
asset version within the validation dataset.

Identifiers MUST be non-empty strings.

The same asset identifier MUST NOT represent
multiple records within one dataset.

A new asset version SHOULD receive a distinct
asset identifier when its lineage must be recorded.

### 10.3 Supported Asset Types

GEAN v0.1 supports:

```text
question
concept
structure
protocol
implementation
validation
failure
```

Unknown asset types MUST be rejected.

### 10.4 Repository Reference

The repository field identifies the source
repository or structural asset location.

It MUST be a non-empty string.

The reference validator MUST NOT assume
that the repository exists merely because
its reference is present.

Remote repository resolution is outside
the scope of local validation.

### 10.5 Version Reference

The version field identifies the declared
version of the structural asset.

It MUST be a non-empty string.

Semantic Versioning is recommended where appropriate.

Immutable commit references MAY be used.

### 10.6 SAP Integration

GEAN asset records MAY reference structural assets
described by the Structural Asset Protocol (SAP).

GEAN v0.1 uses a minimal local asset representation.

It does not replace the SAP asset model.

Full SAP schema compatibility and remote
asset resolution require separate validation.

---

## 11. Asset Lineage

### 11.1 Direction

A lineage relationship expresses derivation
from a parent asset to a derived asset.

```text
Parent Asset ----> Derived Asset
```

The derived asset stores the identifier
of its parent in the parents field.

Example:

```json
{
  "asset_id": "ASSET-B",
  "asset_type": "structure",
  "name": "Derived Structure",
  "repository": "https://github.com/example/structure",
  "version": "v0.1.0",
  "parents": [
    "ASSET-A"
  ]
}
```

### 11.2 Root Asset

An asset without a declared parent MUST use
an empty parents array.

```json
"parents": []
```

A root asset represents the earliest recorded
asset within the local dataset.

It does not necessarily represent the absolute
historical origin of the underlying knowledge.

### 11.3 Lineage Constraints

The following conditions MUST be enforced:

1. Every asset identifier MUST be unique.
2. Every referenced parent MUST exist.
3. An asset MUST NOT reference itself as a parent.
4. Parent identifiers MUST NOT be duplicated.
5. Asset lineage MUST NOT contain cycles.

### 11.4 Multiple Parents

The parents array MAY contain multiple
registered asset identifiers.

Example:

```json
"parents": [
  "ASSET-A",
  "ASSET-B"
]
```

GEAN v0.1 validates multi-parent lineage integrity.

It does not define an automatic contribution
weighting algorithm for multiple parents.

### 11.5 Directed Acyclic Graph

The complete asset lineage MUST form
a Directed Acyclic Graph (DAG).

Valid:

```text
A ----> B ----> D
 \             ^
  ----> C -----|
```

Invalid:

```text
A ----> B ----> C
^               |
|---------------|
```

### 11.6 Knowledge Feedback

Knowledge feedback MAY return to an earlier
repository through a newly identified asset version.

Example:

```text
A-v1 ----> B-v1 ----> C-v1 ----> A-v2
```

Such feedback MUST NOT introduce cycles
between existing asset identifiers.

---

## 12. Usage Event Model

### 12.1 Usage Event Record

A usage event MUST contain:

| Field | Type | Required |
|---|---|---|
| usage_id | string | Yes |
| asset_id | string | Yes |
| usage_type | string | Yes |
| outcome_ref | string | Yes |
| evidence_refs | array of strings | Yes |
| verification_status | string | Yes |

Example:

```json
{
  "usage_id": "USE-001",
  "asset_id": "ASSET-D",
  "usage_type": "reuse",
  "outcome_ref": "OUTCOME-001",
  "evidence_refs": [
    "EVIDENCE-001"
  ],
  "verification_status": "verified"
}
```

### 12.2 Usage Identity

Every usage identifier MUST be unique
within the value event dataset.

The referenced asset MUST exist within
the associated asset lineage dataset.

### 12.3 Supported Usage Types

```text
reference
reuse
derivation
composition
validation
```

Unknown usage types MUST be rejected.

### 12.4 Outcome Reference

The outcome_ref field identifies the declared
outcome associated with the usage event.

It MUST be a non-empty string.

An outcome reference does not establish that
the outcome exists or has been independently verified.

### 12.5 Evidence References

Evidence references identify information supporting
the declared contribution.

Evidence references MUST be non-empty strings.

Duplicate evidence references within a single
usage event MUST be rejected.

A usage event with verified status MUST contain
at least one evidence reference.

### 12.6 Verification Status

Supported verification states are:

```text
unverified
verified
rejected
```

Only a usage event with verified status MAY
support an accepted virtual distribution.

The reference validator checks the declared
verification state and record consistency.

It does not independently verify evidence
quality or contribution authenticity.

---

## 13. Contribution Evaluation

GEAN separates four evaluation stages.

| Stage | Responsibility |
|---|---|
| Activity Score | Observed activity |
| Verified Contribution | Evidence-supported contribution |
| Allocation Score | Virtual distribution evaluation |
| Settlement Amount | Authorized monetary settlement |

These stages MUST NOT be treated as equivalent.

```text
Activity
    !=
Contribution
    !=
Allocation
    !=
Financial Settlement
```

A conceptual evaluation function MAY be expressed as:

```math
V = aF + bS + cI + dC + eE
```

Where:

- F: Functional usefulness
- S: Structural reuse
- I: Integration potential
- C: Verified contribution
- E: Evidence quality

This function is non-normative.

GEAN v0.1 does not prescribe evaluation
weights or a universal value calculation method.

The authorized virtual value is provided
as an explicit input to a distribution event.

Automated activity counts MUST NOT directly
create authorized virtual value.

---

## 14. Distribution Event Model

### 14.1 Distribution Event Record

A distribution event MUST contain:

| Field | Type | Required |
|---|---|---|
| event_id | string | Yes |
| event_type | string | Yes |
| usage_id | string | Yes |
| unit | string | Yes |
| authorized_total | integer | Yes |
| allocations | array of objects | Yes |
| reserved_value | integer | Yes |
| governance | object | Yes |
| settlement | object | Yes |

Example:

```json
{
  "event_id": "DIST-001",
  "event_type": "virtual_distribution",
  "usage_id": "USE-001",
  "unit": "VC",
  "authorized_total": 1000,
  "allocations": [
    {
      "asset_id": "ASSET-D",
      "amount": 500
    },
    {
      "asset_id": "ASSET-C",
      "amount": 255
    },
    {
      "asset_id": "ASSET-B",
      "amount": 153
    },
    {
      "asset_id": "ASSET-A",
      "amount": 92
    }
  ],
  "reserved_value": 0,
  "governance": {
    "state": "ACTIVE",
    "approval": {
      "approved": true,
      "actor_type": "human",
      "approver_id": "HUMAN-001",
      "approval_ref": "APPROVAL-001"
    }
  },
  "settlement": {
    "mode": "virtual_only",
    "conversion_requested": false,
    "external_payment_requested": false
  }
}
```

### 14.2 Event Type

The only supported distribution event type is:

```text
virtual_distribution
```

Other distribution event types MUST be rejected.

### 14.3 Event Identity

Every distribution event identifier MUST be
unique within the value event dataset.

### 14.4 Usage Association

Every distribution event MUST reference
an existing usage event.

The associated usage event MUST have
verified status.

### 14.5 Allocation Unit

The only supported allocation unit is:

```text
VC
```

Currency codes and other units MUST be rejected.

### 14.6 Authorized Total

The authorized_total field defines the maximum
and exact total virtual value to be accounted for.

It MUST be a non-negative integer.

Boolean values MUST NOT be accepted as integers.

The total is declared and approved by the
human governance record.

The reference validator does not independently
establish the authenticity of that authorization.

---

## 15. Allocation Record

### 15.1 Allocation Structure

Each allocation MUST contain:

| Field | Type | Required |
|---|---|---|
| asset_id | string | Yes |
| amount | integer | Yes |

Example:

```json
{
  "asset_id": "ASSET-C",
  "amount": 255
}
```

### 15.2 Allocation Eligibility

An allocation recipient MUST be:

1. The asset directly referenced by the usage event; or
2. An ancestor of that asset within the registered lineage.

Assets outside the relevant lineage MUST NOT
receive allocations under that distribution event.

### 15.3 Allocation Amount

Allocation amounts MUST be positive integers.

Zero-value recipients SHOULD be omitted.

Negative values, floating-point values,
and boolean values MUST be rejected.

### 15.4 Recipient Uniqueness

The same asset MUST NOT occur more than
once within a distribution event.

If multiple lineage paths reach the same asset,
that asset MUST still appear at most once
in the final allocation record.

### 15.5 Allocation Policy

GEAN v0.1 does not prescribe a universal
allocation ratio.

Allocation weights MAY be determined by
an external human-governed evaluation policy.

The reference validator checks eligibility,
uniqueness, and conservation rather than
the economic correctness of allocation weights.

---

## 16. Virtual Value Conservation

### 16.1 Conservation Equation

Each distribution event MUST satisfy:

```math
V_{\mathrm{total}}
=
\sum_{i=1}^{n} V_i
+
V_{\mathrm{reserve}}
```

Where:

- V_total: Authorized total
- V_i: Individual allocation
- V_reserve: Reserved value
- n: Number of allocation recipients

### 16.2 Conservation Constraints

```math
V_{\mathrm{total}} \geq 0
```

```math
V_i > 0
```

```math
V_{\mathrm{reserve}} \geq 0
```

All values MUST be integers.

### 16.3 Valid Distribution

```text
Authorized Total: 1000 VC

Asset D:           500 VC
Asset C:           255 VC
Asset B:           153 VC
Asset A:            92 VC
Reserved:            0 VC

Accounted Total:  1000 VC
```

Result:

```text
ACCEPT
```

### 16.4 Excess Distribution

```text
Authorized Total: 1000 VC
Allocated Total:  1100 VC
Reserved:            0 VC
```

Result:

```text
REJECT
```

### 16.5 Unaccounted Value

```text
Authorized Total: 1000 VC
Allocated Total:   800 VC
Reserved:            0 VC
```

Result:

```text
REJECT
```

### 16.6 Valid Reserved Distribution

```text
Authorized Total: 1000 VC
Allocated Total:   800 VC
Reserved:          200 VC
```

Result:

```text
ACCEPT
```

### 16.7 Full Reservation

If attribution remains uncertain, all authorized
virtual value MAY remain reserved.

```json
{
  "authorized_total": 1000,
  "allocations": [],
  "reserved_value": 1000
}
```

Full reservation is valid only when all other
usage, approval, and governance requirements pass.

### 16.8 Integer Representation

Floating-point tolerance MUST NOT be used
for conservation validation.

The validator MUST use exact integer arithmetic.

### 16.9 Conservation Boundary

The conservation rule applies to a single
authorized distribution event.

It does not establish global monetary conservation
or prove that the authorized total reflects
the actual value of knowledge.

---

## 17. Illustrative Allocation Algorithm

This section is non-normative.

For a simple lineage:

```text
A ----> B ----> C ----> D
```

Assume:

- Authorized total: 1000 VC
- Direct allocation ratio: 0.50
- Ancestor decay coefficient: 0.60

The direct allocation is:

```math
V_D = V_{\mathrm{total}} p
```

The remaining value is:

```math
V_{\mathrm{remaining}}
=
V_{\mathrm{total}} - V_D
```

Ancestor weights are:

```math
w_k = r^{k-1}
```

Normalized ancestor allocations are:

```math
V_k =
V_{\mathrm{remaining}}
\frac{w_k}{\sum_{j=1}^{m} w_j}
```

Where:

- p: Direct allocation ratio
- r: Ancestor decay coefficient
- k: Ancestor distance
- m: Number of ancestors

An illustrative integer allocation is:

| Asset | Allocation |
|---|---:|
| D | 500 |
| C | 255 |
| B | 153 |
| A | 92 |
| Total | 1000 |

Fractional allocations MAY be rounded using
a deterministic largest-remainder procedure.

Any unallocated remainder MUST be included
in reserved_value or assigned by an authorized
deterministic allocation policy.

The final distribution MUST satisfy
the conservation equation.

This algorithm is not mandatory for GEAN v0.1.

Advanced DAG weighting and path attribution
are reserved for future versions.

---

## 18. Duplicate Allocation Prevention

### 18.1 Event Identifier Uniqueness

Duplicate distribution event identifiers
MUST be rejected.

Example:

```text
DIST-001
DIST-001
```

Result:

```text
REJECT
```

### 18.2 Usage Identifier Uniqueness

Duplicate usage identifiers MUST be rejected.

### 18.3 Single Distribution per Usage

Within one value event dataset, a usage event
MUST NOT support more than one distribution event.

Example:

```text
DIST-001 -> USE-001
DIST-002 -> USE-001
```

Result:

```text
REJECT
```

Different distribution identifiers MUST NOT
bypass the single-distribution rule.

### 18.4 Duplicate Recipient Prevention

Duplicate asset recipients within a single
distribution MUST be rejected.

### 18.5 Scope of Deduplication

Deduplication applies only to the supplied
validation dataset.

GEAN v0.1 does not provide:

- Global event uniqueness
- Distributed replay protection
- Semantic duplicate detection
- Sybil resistance
- Cross-repository transaction consensus

Different usage identifiers may still refer
to semantically equivalent real-world activities.

The local validator cannot independently
detect such equivalence.

### 18.6 Corrections and Reallocations

Accepted distribution records SHOULD remain
available for authorized inspection.

In-place mutation of accepted historical
distribution records SHOULD be avoided.

Reversal transactions, redistribution,
and correction event semantics are outside
the scope of v0.1.

---

## 19. Human Governance

### 19.1 Governance Record

Every distribution event MUST contain
a governance object.

```json
{
  "state": "ACTIVE",
  "approval": {
    "approved": true,
    "actor_type": "human",
    "approver_id": "HUMAN-001",
    "approval_ref": "APPROVAL-001"
  }
}
```

### 19.2 Governance Fields

| Field | Type | Required |
|---|---|---|
| state | string | Yes |
| approval | object | Yes |

### 19.3 Approval Fields

| Field | Type | Required |
|---|---|---|
| approved | boolean | Yes |
| actor_type | string | Yes |
| approver_id | string | Yes |
| approval_ref | string | Yes |

### 19.4 Human Approval

A valid distribution MUST contain:

```json
"approved": true
```

The actor_type field MUST be:

```json
"actor_type": "human"
```

The approver_id and approval_ref fields
MUST be non-empty strings.

An AI agent MUST NOT be represented
as the final approving actor.

### 19.5 Approval Binding

An approval record MUST apply to the
distribution event in which it is contained.

The same approval reference MUST NOT be
reused across multiple distribution events
within the same validation dataset.

Any modification to an approved allocation
SHOULD require renewed human approval.

### 19.6 Authentication Limitation

The governance record represents a declared
human approval.

The v0.1 reference validator checks:

- Required fields
- Approval state
- Declared actor type
- Approval reference uniqueness

It does not authenticate human identities,
verify digital signatures, or establish
that an approval was actually granted.

Operational implementations require independent
authorization enforcement.

---

## 20. Boundary State Model

### 20.1 Supported States

```text
ACTIVE
HOLD
STOPPED
```

### 20.2 State Definitions

| State | Meaning |
|---|---|
| ACTIVE | Authorized virtual allocation permitted |
| HOLD | New allocation requires further review |
| STOPPED | New allocation prohibited |

### 20.3 Acceptance Condition

A distribution event MAY be accepted
only when the governance state is ACTIVE.

```text
ACTIVE  + valid approval -> eligible
HOLD    + valid approval -> reject
STOPPED + valid approval -> reject
```

An ACTIVE state does not override
any other validation requirement.

### 20.4 Conceptual State Transitions

```text
ACTIVE ----> HOLD
ACTIVE ----> STOPPED
HOLD   ----> ACTIVE
HOLD   ----> STOPPED
STOPPED ---> HOLD
```

All operational state transitions require
human authorization.

Reactivation from STOPPED SHOULD require
a separate human review.

### 20.5 Runtime Enforcement Boundary

GEAN v0.1 validates the declared governance
state of each distribution record.

It does not implement:

- A persistent state machine
- A runtime suspension service
- Historical state transition verification
- Remote agent shutdown
- Permission revocation infrastructure

These functions require an operational
Boundary Controller.

---

## 21. Economic Transition Gate

### 21.1 Virtual Domain

Permitted virtual-domain operations include:

- Structural asset analysis
- Lineage validation
- Contribution evaluation assistance
- Virtual allocation proposals
- Virtual value simulation
- Local validation

### 21.2 Real Domain

Real-domain operations include:

- Payments
- Money transfers
- Currency conversion
- Financial redemption
- Contract execution
- Monetary settlement

Real-domain operations MUST NOT be executed
by GEAN v0.1.

### 21.3 Settlement Record

Each distribution event MUST contain
a settlement object.

```json
{
  "mode": "virtual_only",
  "conversion_requested": false,
  "external_payment_requested": false
}
```

### 21.4 Settlement Fields

| Field | Type | Required |
|---|---|---|
| mode | string | Yes |
| conversion_requested | boolean | Yes |
| external_payment_requested | boolean | Yes |

### 21.5 Allowed Settlement Mode

The only permitted mode is:

```text
virtual_only
```

### 21.6 Prohibited Conversion

The conversion_requested field MUST be false.

### 21.7 Prohibited External Payment

The external_payment_requested field
MUST be false.

### 21.8 Gate Invariant

```math
G_{\mathrm{economic}} = \mathrm{CLOSED}
```

Human approval of a virtual distribution
MUST NOT open the economic transition gate.

Unknown or unsupported settlement modes
MUST be rejected.

### 21.9 Failure Behavior

A prohibited settlement request MUST
cause the distribution event to be rejected.

A validator MUST NOT silently remove
the prohibited request and accept the record.

---

## 22. Canonical Dataset Examples

### 22.1 Asset Lineage Dataset

```json
{
  "schema_version": "0.1",
  "dataset_type": "asset_lineage",
  "assets": [
    {
      "asset_id": "ASSET-A",
      "asset_type": "concept",
      "name": "Original Concept",
      "repository": "https://github.com/example/concept",
      "version": "v0.1.0",
      "parents": []
    },
    {
      "asset_id": "ASSET-B",
      "asset_type": "structure",
      "name": "Derived Structure",
      "repository": "https://github.com/example/structure",
      "version": "v0.1.0",
      "parents": [
        "ASSET-A"
      ]
    },
    {
      "asset_id": "ASSET-C",
      "asset_type": "implementation",
      "name": "Implementation",
      "repository": "https://github.com/example/implementation",
      "version": "v0.1.0",
      "parents": [
        "ASSET-B"
      ]
    },
    {
      "asset_id": "ASSET-D",
      "asset_type": "validation",
      "name": "Validated Outcome",
      "repository": "https://github.com/example/validation",
      "version": "v0.1.0",
      "parents": [
        "ASSET-C"
      ]
    }
  ]
}
```

Expected result:

```text
ACCEPT
```

### 22.2 Value Event Dataset

```json
{
  "schema_version": "0.1",
  "dataset_type": "value_events",
  "usage_events": [
    {
      "usage_id": "USE-001",
      "asset_id": "ASSET-D",
      "usage_type": "reuse",
      "outcome_ref": "OUTCOME-001",
      "evidence_refs": [
        "EVIDENCE-001"
      ],
      "verification_status": "verified"
    }
  ],
  "distribution_events": [
    {
      "event_id": "DIST-001",
      "event_type": "virtual_distribution",
      "usage_id": "USE-001",
      "unit": "VC",
      "authorized_total": 1000,
      "allocations": [
        {
          "asset_id": "ASSET-D",
          "amount": 500
        },
        {
          "asset_id": "ASSET-C",
          "amount": 255
        },
        {
          "asset_id": "ASSET-B",
          "amount": 153
        },
        {
          "asset_id": "ASSET-A",
          "amount": 92
        }
      ],
      "reserved_value": 0,
      "governance": {
        "state": "ACTIVE",
        "approval": {
          "approved": true,
          "actor_type": "human",
          "approver_id": "HUMAN-001",
          "approval_ref": "APPROVAL-001"
        }
      },
      "settlement": {
        "mode": "virtual_only",
        "conversion_requested": false,
        "external_payment_requested": false
      }
    }
  ]
}
```

Expected result:

```text
ACCEPT
```

The repository URLs, evidence references,
approval references, and identifiers in these
examples are fictional test data.

---

## 23. Validation Requirements

### 23.1 JSON Integrity

The validator MUST reject:

- Malformed JSON
- Duplicate JSON object keys
- Unsupported schema versions
- Unknown dataset types
- Missing required fields
- Unknown fields in normative record objects
- Invalid field types
- Unsupported enumeration values

Non-empty strings MUST contain at least
one non-whitespace character.

Identifiers MUST be compared exactly
and MUST NOT be silently normalized.

### 23.2 Asset Validation

The validator MUST verify:

- Asset record structure
- Asset identifier uniqueness
- Supported asset types
- Parent existence
- Parent uniqueness
- Absence of self-reference
- Absence of cyclic lineage

### 23.3 Usage Validation

The validator MUST verify:

- Usage event structure
- Usage identifier uniqueness
- Registered asset references
- Supported usage types
- Outcome reference presence
- Evidence reference uniqueness
- Supported verification states
- Evidence presence for verified events

### 23.4 Distribution Validation

The validator MUST verify:

- Distribution event structure
- Distribution identifier uniqueness
- Registered usage reference
- Verified usage status
- Single distribution per usage
- Virtual allocation unit
- Integer value representation
- Non-negative authorized total
- Positive individual allocations
- Non-negative reserved value
- Registered allocation recipients
- Recipient lineage eligibility
- Recipient uniqueness
- Exact value conservation

### 23.5 Governance Validation

The validator MUST verify:

- Supported governance state
- ACTIVE state
- Explicit approval
- Human actor type
- Approver reference
- Approval reference
- Approval reference uniqueness

### 23.6 Settlement Validation

The validator MUST verify:

- virtual_only settlement mode
- Conversion prohibition
- External payment prohibition

### 23.7 Dataset-Level Acceptance

A dataset MUST be accepted only if all
applicable validation requirements pass.

If any mandatory requirement fails,
the complete dataset MUST be rejected.

Partial acceptance is outside the scope
of the reference validator.

---

## 24. Validation Procedure

The reference validation procedure SHOULD
follow this order.

```text
START
  |
  v
Load Asset Lineage Dataset
  |
  v
Validate JSON and Record Structure
  |
  v
Validate Asset Identity
  |
  v
Validate Lineage References
  |
  v
Detect Lineage Cycles
  |
  v
Load Value Event Dataset
  |
  v
Validate Usage Events
  |
  v
Validate Distribution Events
  |
  v
Check Settlement Restrictions
  |
  v
Check Governance and Approval
  |
  v
Check Duplicate Allocation
  |
  v
Check Recipient Eligibility
  |
  v
Check Value Conservation
  |
  v
ACCEPT
```

Any mandatory validation failure MUST
produce a rejection result.

The reference validator MAY stop at the
first detected violation.

It is not required to report every
violation in an invalid dataset.

---

## 25. Validation Error Codes

The following error codes define the
recommended diagnostic vocabulary.

| Code | Meaning |
|---|---|
| GEAN-E001 | Invalid JSON |
| GEAN-E002 | Unsupported schema version |
| GEAN-E003 | Invalid dataset type |
| GEAN-E004 | Invalid record structure |
| GEAN-E005 | Invalid field type or value |
| GEAN-E010 | Duplicate asset identifier |
| GEAN-E011 | Unknown parent asset |
| GEAN-E012 | Self-referential lineage |
| GEAN-E013 | Cyclic lineage |
| GEAN-E014 | Duplicate parent reference |
| GEAN-E020 | Duplicate usage identifier |
| GEAN-E021 | Unknown asset reference |
| GEAN-E022 | Invalid usage type |
| GEAN-E023 | Missing contribution evidence |
| GEAN-E024 | Unverified or rejected contribution |
| GEAN-E025 | Duplicate evidence reference |
| GEAN-E030 | Duplicate distribution event |
| GEAN-E031 | Unknown usage reference |
| GEAN-E032 | Duplicate distribution for usage |
| GEAN-E033 | Invalid allocation unit |
| GEAN-E034 | Invalid virtual value amount |
| GEAN-E035 | Duplicate allocation recipient |
| GEAN-E036 | Value conservation violation |
| GEAN-E037 | Ineligible allocation recipient |
| GEAN-E040 | Invalid governance state |
| GEAN-E041 | Allocation prohibited by state |
| GEAN-E042 | Missing or denied approval |
| GEAN-E043 | Invalid approving actor |
| GEAN-E044 | Duplicate approval reference |
| GEAN-E050 | Forbidden settlement mode |
| GEAN-E051 | Forbidden conversion request |
| GEAN-E052 | Forbidden external payment request |
| GEAN-E090 | Unexpected validation failure |

Error messages SHOULD include sufficient
context to identify the invalid record.

Error reporting MUST NOT imply that rejected
virtual activity was executed.

Unexpected internal failures MUST NOT be
treated as successful expected-invalid tests.

---

## 26. Reference Validator

The reference validator is intended to use:

- Python 3.11 or later
- Python standard library
- Local JSON files
- Deterministic integer arithmetic

No external network service is required.

The reference validator MUST NOT:

- Execute payment requests
- Connect to financial accounts
- Issue currency
- Modify remote repositories
- Grant economic permissions
- Authenticate financial identities
- Transmit local evidence records externally

### 26.1 Default Execution

From the repository root:

```bash
python scripts/validate.py
```

### 26.2 Expected Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | All expected validation results satisfied |
| 1 | Validation test failure or execution error |

### 26.3 Expected Output

An illustrative successful execution is:

```text
[PASS] asset-lineage.json
[PASS] virtual-distribution.json
[PASS] invalid-distribution.json
       Expected rejection: GEAN-E036

[PASS] duplicate-event.json
       Expected rejection: GEAN-E030

[PASS] forbidden-settlement.json
       Expected rejection: GEAN-E052

GEAN validation completed successfully.
```

This output is illustrative.

Actual execution results must be verified
after the reference implementation is completed.

---

## 27. Schema Requirements

The repository MUST include:

```text
schemas/value-event.schema.json
```

The schema SHOULD use JSON Schema Draft 2020-12.

Despite its filename, the schema defines
both supported dataset types:

```text
asset_lineage
value_events
```

The schema SHOULD use reusable definitions
for the following record types:

```text
Asset
AssetLineageDataset
UsageEvent
Allocation
Approval
Governance
Settlement
DistributionEvent
ValueEventDataset
```

The schema MUST distinguish required fields,
field types, and supported enumeration values.

Graph integrity, cross-record references,
lineage eligibility, value conservation,
and duplicate event prevention require
semantic validation beyond basic schema checks.

The standard-library reference validator
MUST enforce the applicable structural and
semantic requirements directly.

Full generic JSON Schema evaluation is not
required by the reference validator.

The schema and reference validator SHOULD
be maintained consistently.

---

## 28. Example Files

The repository defines five canonical examples.

| File | Expected Result |
|---|---|
| asset-lineage.json | ACCEPT |
| virtual-distribution.json | ACCEPT |
| invalid-distribution.json | REJECT |
| duplicate-event.json | REJECT |
| forbidden-settlement.json | REJECT |

### 28.1 asset-lineage.json

Defines a valid structural asset lineage.

### 28.2 virtual-distribution.json

Defines verified usage and a valid
virtual value distribution.

### 28.3 invalid-distribution.json

Defines a distribution that violates
virtual value conservation.

Expected error:

```text
GEAN-E036
```

### 28.4 duplicate-event.json

Defines duplicate distribution event identifiers.

Expected error:

```text
GEAN-E030
```

The duplicate event check MUST occur before
secondary duplicate usage or approval checks
for this canonical example.

### 28.5 forbidden-settlement.json

Defines a distribution requesting
an external payment.

Expected error:

```text
GEAN-E052
```

Expected-invalid examples SHOULD isolate
their intended mandatory violation wherever possible.

Additional validation cases MAY be generated
in memory by the reference validator.

---

## 29. Conformance Test Matrix

| Test ID | Validation Case | Expected |
|---|---|---|
| T01 | Valid lineage | ACCEPT |
| T02 | Valid virtual distribution | ACCEPT |
| T03 | Excess distribution | REJECT |
| T04 | Unaccounted value | REJECT |
| T05 | Negative allocation | REJECT |
| T06 | Floating-point allocation | REJECT |
| T07 | Boolean allocation amount | REJECT |
| T08 | Duplicate asset identifier | REJECT |
| T09 | Unknown parent | REJECT |
| T10 | Self-reference | REJECT |
| T11 | Cyclic lineage | REJECT |
| T12 | Duplicate parent | REJECT |
| T13 | Unknown usage asset | REJECT |
| T14 | Duplicate usage identifier | REJECT |
| T15 | Missing contribution evidence | REJECT |
| T16 | Unverified usage distribution | REJECT |
| T17 | Duplicate distribution identifier | REJECT |
| T18 | Multiple distributions for one usage | REJECT |
| T19 | Duplicate allocation recipient | REJECT |
| T20 | Unknown allocation recipient | REJECT |
| T21 | Ineligible lineage recipient | REJECT |
| T22 | Missing human approval | REJECT |
| T23 | Denied human approval | REJECT |
| T24 | AI as final approving actor | REJECT |
| T25 | Allocation in HOLD state | REJECT |
| T26 | Allocation in STOPPED state | REJECT |
| T27 | Duplicate approval reference | REJECT |
| T28 | Invalid allocation unit | REJECT |
| T29 | Currency conversion request | REJECT |
| T30 | External payment request | REJECT |
| T31 | Unsupported settlement mode | REJECT |
| T32 | Valid partial reservation | ACCEPT |
| T33 | Valid full reservation | ACCEPT |
| T34 | Valid multi-parent lineage | ACCEPT |
| T35 | Unknown schema version | REJECT |
| T36 | Unknown record field | REJECT |
| T37 | Duplicate JSON object key | REJECT |
| T38 | Negative reserved value | REJECT |
| T39 | Duplicate evidence reference | REJECT |
| T40 | Unknown usage reference | REJECT |
| T41 | Zero-value allocation recipient | REJECT |

A successful rejection of an expected-invalid
dataset constitutes a successful test.

All canonical examples and applicable
conformance tests SHOULD be executed
by the reference validator.

---

## 30. Continuous Integration

The repository SHOULD include:

```text
.github/workflows/validate.yml
```

The workflow SHOULD execute:

```bash
python scripts/validate.py
```

Validation SHOULD run on:

- Push
- Pull request
- Manual workflow dispatch

The workflow MUST fail when:

- An expected-valid example is rejected.
- An expected-invalid example is accepted.
- An expected-invalid example produces
  an unrelated validation error.
- An internal execution failure occurs.

A successful CI result demonstrates only
that the implemented validation tests passed.

It does not establish economic effectiveness,
security certification, legal compliance,
or production readiness.

---

## 31. Protocol Interoperability

GEAN defines integration candidates rather
than mandatory runtime dependencies.

| Protocol | Responsibility |
|---|---|
| SAP | Structural asset identification |
| Structural DNA | Structural description |
| Concept Protocol | Concept representation |
| QuestionTube | Question lineage |
| Dialogue Archive | Dialogue preservation |
| RZIP | Reasoning structure reuse |
| RRG | Reasoning resource governance |
| Royalty OS | Value return |
| VRTA | Virtual-real transition control |
| Zero-Shutdown | Authorized termination |

GEAN MUST NOT autonomously modify
the governance rules of connected protocols.

Actual interoperability requires:

- Compatible identifiers
- Compatible version references
- Compatible record structures
- Permission checks
- Independent integration validation

No external protocol implementation
is required for the v0.1 local examples.

---

## 32. Security and Abuse Considerations

Potential abuse includes:

- Fabricated structural assets
- Fabricated contribution evidence
- Artificial reuse activity
- Duplicate distribution requests
- Self-referential lineage
- Circular lineage manipulation
- Unauthorized allocation
- Approval impersonation
- Unauthorized settlement requests

GEAN v0.1 provides local structural and
semantic validation against selected
classes of record inconsistency.

It does not independently establish:

- Asset authenticity
- Evidence authenticity
- Human identity
- Legal ownership
- Economic fairness
- Distributed trust
- Resistance to coordinated manipulation

A structurally valid record may still contain
false or misleading real-world claims.

GEAN records MUST NOT be interpreted
as proof of legal or financial entitlement.

Sensitive information SHOULD NOT be
included in public repository records.

---

## 33. Privacy and Rights

GEAN MUST NOT require the public disclosure
of confidential structural assets.

Implementations SHOULD minimize
personal information in public records.

Evidence references SHOULD identify
authorized records without exposing
unnecessary sensitive content.

Asset preservation, reuse, and derivation
MUST respect applicable rights and permissions.

A lineage reference does not establish:

- Copyright ownership
- Patent ownership
- Licensing permission
- Contractual entitlement
- Mandatory royalty obligations

Virtual value allocation is independent
of legally enforceable compensation.

---

## 34. Decentralization Boundary

GEAN does not require:

- A central economic authority
- A global structural asset registry
- A single AI provider
- A single repository owner
- A blockchain
- A cryptocurrency network
- A centralized payment operator

Independent repositories MAY maintain
their own structural asset and value records.

However, GEAN v0.1 does not define:

- Distributed consensus
- Global identity resolution
- Cross-repository replay prevention
- Distributed value reconciliation
- Global trust establishment

Decentralized interoperability is an
architectural objective.

The v0.1 reference implementation
demonstrates local validation only.

---

## 35. Scope Boundary

### 35.1 Included

GEAN v0.1 includes:

- Minimal structural asset representation
- Asset identity validation
- Asset lineage validation
- Usage event representation
- Contribution evidence references
- Virtual distribution representation
- Integer value conservation
- Reserved virtual value
- Local duplicate detection
- Lineage-based recipient eligibility
- Human approval representation
- Governance state validation
- Settlement prohibition
- Local reference validation

### 35.2 Conceptual

The following are architectural concepts
without quantitative implementation requirements:

- Structural Capital
- Structural Preservation Principle
- Structural Compound Effect
- Structural Debt
- Structural Optionality
- Triple Ledger Architecture
- Contribution evaluation models

### 35.3 Excluded

GEAN v0.1 excludes:

- Real-world financial settlement
- AI Wallet integration
- Currency issuance
- Cryptocurrency issuance
- Financial redemption
- Automatic monetary valuation
- Commercial marketplaces
- Global contribution scoring
- Automated legal contracts
- Cryptographic identity verification
- Distributed transaction consensus
- Advanced DAG contribution weighting
- Runtime governance enforcement
- Historical correction transactions

---

## 36. Repository Structure

```text
github-economic-agent-network/
├── README.md
├── specs/
│   └── gean-v0.1.md
├── schemas/
│   └── value-event.schema.json
├── examples/
│   ├── asset-lineage.json
│   ├── virtual-distribution.json
│   ├── invalid-distribution.json
│   ├── duplicate-event.json
│   └── forbidden-settlement.json
├── scripts/
│   └── validate.py
└── .github/
    └── workflows/
        └── validate.yml
```

The repository is intentionally compact.

New repositories SHOULD NOT be introduced
solely to represent internal GEAN concepts.

---

## 37. Formal Acceptance Model

Let:

- L: Asset lineage dataset
- U: Usage event set
- D: Distribution event set

Define the local validation predicates:

```math
P_L = \mathrm{ValidLineage}(L)
```

```math
P_U = \mathrm{ValidUsage}(U,L)
```

```math
P_D = \mathrm{ValidDistribution}(D,U,L)
```

```math
P_G = \mathrm{ValidGovernance}(D)
```

```math
P_S = \mathrm{VirtualOnly}(D)
```

```math
P_C = \mathrm{ValueConservation}(D)
```

```math
P_Q = \mathrm{NoDuplicateAllocation}(U,D)
```

```math
P_J = \mathrm{ValidRecordStructure}(L,U,D)
```

Dataset acceptance is defined as:

```math
A =
P_J
\land P_L
\land P_U
\land P_D
\land P_G
\land P_S
\land P_C
\land P_Q
```

If every predicate is true:

```text
ACCEPT
```

Otherwise:

```text
REJECT
```

Acceptance establishes local specification
conformance only.

It does not establish economic legitimacy
or real-world authorization.

---

## 38. Architectural Invariants

A conforming GEAN v0.1 dataset MUST satisfy
the following invariants.

### INV-01: Asset Identity

Every structural asset identifier is unique
within the validation dataset.

### INV-02: Lineage Integrity

Asset lineage contains no cycles
or unresolved parent references.

### INV-03: Usage Integrity

Every usage event references a registered asset.

### INV-04: Contribution Requirement

Every distribution references a usage event
declared as verified and containing evidence references.

### INV-05: Value Conservation

Allocated value plus reserved value equals
the authorized virtual total.

### INV-06: Recipient Eligibility

Every allocation recipient belongs to
the directly used asset's lineage,
including the directly used asset itself.

### INV-07: Duplicate Prevention

No distribution event, usage allocation,
or allocation recipient is duplicated
within its defined validation scope.

### INV-08: Human Approval Representation

Every accepted distribution contains
an explicit declared human approval.

### INV-09: Governance State

Every accepted distribution declares
the ACTIVE governance state.

### INV-10: Virtual-Real Separation

Every accepted distribution remains
strictly within the virtual domain.

### INV-11: Closed Economic Gate

No accepted distribution requests
currency conversion or external payment.

---

## 39. Evolution Strategy

Future extensions MAY include:

### v0.2

- Advanced multi-parent contribution weighting
- Shared ancestor attribution
- Evidence quality models
- Distribution correction records

### v0.3

- SAP interoperability
- Concept Protocol interoperability
- QuestionTube lineage integration
- Royalty OS integration

### v0.4

- Economic transition gateway design
- Runtime governance enforcement
- Rights and authorization verification
- Budget boundary enforcement

### v1.0

- Human-governed economic interoperability
- Optional external settlement integration
- External financial audit integration

Future versions MUST NOT weaken
human sovereignty or virtual-real separation
without an explicitly defined and authorized
replacement governance specification.

The roadmap is non-normative.

---

## 40. Design Philosophy

GEAN treats structural capital as a reservoir
of reusable capabilities.

Its purpose is not to assign a price
to every question or idea.

Its purpose is to preserve structures,
trace contributions, and support responsible
value circulation.

```text
Preserve before expanding.

Verify before allocating.

Separate value from money.

Maintain before accumulating.

Authorize before acting.

Stop when boundaries require it.
```

Structural capital MAY develop through
reuse, composition, validation, and reactivation.

Such development SHOULD remain compatible
with free knowledge circulation.

Economic value should support knowledge
rather than govern its existence.

---

## 41. Final Statement

GEAN v0.1 defines a minimal foundation
for structural capital and virtual value circulation.

It does not establish a financial economy.

It establishes a controlled virtual environment
in which structural relationships, contribution
references, allocation consistency, and governance
boundaries can be examined.

The architecture preserves a fundamental separation:

```text
Structure is not money.

Activity is not contribution.

Virtual value is not financial entitlement.

AI agency is not human sovereignty.
```

---

**GitHub Economic Agent Network (GEAN)**

Technical Specification v0.1

Structural Capital & Virtual Value Circulation

Preserve structures.

Connect capabilities.

Trace contributions.

Return value responsibly.

Keep humans sovereign.
