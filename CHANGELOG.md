# Changelog

All notable changes to the GitHub Economic Agent Network
(GEAN) will be documented in this file.

GEAN follows Semantic Versioning for its specification
and reference implementation.

---

## [0.1.0] - 2026-12-01

### Initial Release

**Structural Capital & Virtual Value Circulation**

The initial release establishes a minimal architecture
for structural capital, asset lineage, virtual value
distribution, and human-governed economic activity.

GEAN v0.1 operates exclusively within the virtual domain.

### Added

#### Structural Capital Framework

- Structural Capital
- Structural Preservation Principle (SPP)
- Structural Compound Effect (SCE)
- Structural Debt (SD)
- Structural Optionality (SO)
- Structural Savings

#### Structural Compound Effect

Defined three conceptual forms of structural compounding:

- Derivative Effect
- Compositional Effect
- Reactivation Effect

Quantitative measurement remains outside the scope
of this release.

#### Three Circulation Systems

- Knowledge Circulation
- Virtual Value Circulation
- Monetary Circulation as a future extension

#### Eight-Layer Architecture

- L1: Structural Asset Description
- L2: Asset and Reasoning Lineage
- L3: Usage Evidence
- L4: Contribution Evaluation
- L5: Virtual Value Allocation
- L6: Financial Settlement (reserved)
- L7: Service Circulation (reserved)
- L8: Cross-Layer Boundary Governance

#### Triple Ledger Architecture

- Structure Ledger
- Value Ledger
- Money Ledger as a future external domain

Structural assets, virtual value, and monetary value
are maintained as logically independent domains.

#### Structural Asset Model

- Unique asset-version identifiers
- Supported structural asset types
- Repository references
- Version references
- Parent asset references
- Directed Acyclic Graph (DAG) validation
- Multi-parent lineage support
- Cycle prevention
- Self-reference prevention
- Ancestor identification

#### Usage Event Model

- Unique usage identifiers
- Registered asset references
- Usage type definitions
- Outcome references
- Contribution evidence references
- Declared verification status
- Verified usage requirements

#### Virtual Value Distribution

- Non-convertible Virtual Credit (VC)
- Explicitly authorized virtual value totals
- Positive integer allocations
- Non-negative reserved value
- Lineage-based recipient eligibility
- Partial value reservation
- Full value reservation
- Exact integer-based conservation validation

The virtual value conservation invariant is defined as:

```math
V_{\mathrm{total}}
=
\sum_{i=1}^{n} V_i
+
V_{\mathrm{reserve}}
```

Distribution MUST NOT increase the authorized
virtual value total.

#### Duplicate Allocation Prevention

Introduced three independent identifier checks:

- Distribution event identifier uniqueness
- Single distribution per usage event
- Approval reference uniqueness

Duplicate allocation recipients are also prohibited.

#### Human Governance

Introduced three governance states:

- ACTIVE
- HOLD
- STOPPED

An accepted virtual distribution requires:

- ACTIVE governance state
- Explicit declared human approval
- Human approving actor
- Unique approval reference
- Valid structural and distribution records

AI agents cannot be represented as final approving actors.

#### Economic Transition Gate

Established a permanently closed economic transition
gate for GEAN v0.1.

The only permitted settlement configuration is:

```json
{
  "mode": "virtual_only",
  "conversion_requested": false,
  "external_payment_requested": false
}
```

Human approval of a virtual distribution does not
authorize real-world financial settlement.

#### JSON Schema

Added a JSON Schema Draft 2020-12 document supporting:

- Asset lineage datasets
- Value event datasets
- Structural asset records
- Usage event records
- Distribution event records
- Allocation records
- Human approval records
- Governance records
- Settlement restrictions

The schema rejects unknown normative record fields.

Cross-record constraints are enforced separately
by the reference validator.

#### Reference Validator

Added a Python standard-library reference validator.

Validation capabilities include:

- Strict JSON parsing
- Duplicate JSON key detection
- Exact integer type validation
- Asset identifier uniqueness
- Parent reference validation
- DAG validation using Kahn's algorithm
- Usage event validation
- Ancestor-based allocation eligibility
- Duplicate allocation prevention
- Virtual value conservation
- Human approval validation
- Governance state validation
- Economic boundary validation
- Deterministic validation error codes

No external Python dependencies are required.

#### Validation Examples

Added five canonical example files.

| Example | Expected Result |
|---|---|
| asset-lineage.json | ACCEPT |
| virtual-distribution.json | ACCEPT |
| invalid-distribution.json | REJECT |
| duplicate-event.json | REJECT |
| forbidden-settlement.json | REJECT |

Expected rejection codes:

| Example | Error Code |
|---|---|
| invalid-distribution.json | GEAN-E036 |
| duplicate-event.json | GEAN-E030 |
| forbidden-settlement.json | GEAN-E052 |

#### Conformance Tests

Added 41 conformance test cases covering:

- Structural asset integrity
- Asset lineage integrity
- Usage evidence requirements
- Distribution integrity
- Integer value representation
- Virtual value conservation
- Duplicate allocation prevention
- Human approval requirements
- Governance boundaries
- Financial settlement restrictions
- JSON record integrity

The conformance tests are generated in memory
to minimize repository complexity.

#### Continuous Integration

Added GitHub Actions validation.

Workflow features:

- Push validation
- Pull request validation
- Manual workflow dispatch
- Python 3.11 environment
- Python syntax validation
- Reference validator execution
- Read-only repository permissions
- Non-persistent checkout credentials
- Five-minute execution timeout

The initial GitHub Actions validation was reported
as successful.

### Validation Coverage

| Component | Test Count |
|---|---:|
| Canonical examples | 5 |
| Conformance tests | 41 |
| Total | 46 |

Schema file integrity is checked separately.

A successful validation run demonstrates local
record consistency and specification conformance.

It does not establish economic effectiveness,
legal compliance, or real-world authorization.

### Architectural Invariants

Established eleven core invariants:

| ID | Invariant |
|---|---|
| INV-01 | Asset Identity |
| INV-02 | Lineage Integrity |
| INV-03 | Usage Integrity |
| INV-04 | Contribution Requirement |
| INV-05 | Value Conservation |
| INV-06 | Recipient Eligibility |
| INV-07 | Duplicate Prevention |
| INV-08 | Human Approval Representation |
| INV-09 | Governance State |
| INV-10 | Virtual-Real Separation |
| INV-11 | Closed Economic Gate |

### Protocol Integration Candidates

Defined conceptual integration relationships with:

- Structural Asset Protocol (SAP)
- Structural DNA
- Concept Protocol
- QuestionTube
- Dialogue Archive
- RZIP
- Reasoning Resource Governance (RRG)
- Royalty OS
- Virtual-Real Transition Axis (VRTA)
- Zero-Shutdown

These protocols are not mandatory runtime dependencies.

Formal interoperability remains unverified.

### Security Boundaries

GEAN v0.1 prohibits:

- Real-world financial settlement
- External payment execution
- Currency conversion
- Financial redemption
- Currency issuance
- Autonomous economic authorization
- Unauthorized virtual value creation

The reference validator checks declared records.

It does not independently authenticate:

- Human identities
- Approval authenticity
- Contribution evidence
- Legal ownership
- Financial entitlement

### Known Limitations

- Local dataset validation only
- No distributed transaction consensus
- No global event identity resolution
- No cross-repository replay protection
- No semantic contribution deduplication
- No quantitative structural capital evaluation
- No automatic DAG contribution weighting
- No cryptographic approval verification
- No persistent governance state machine
- No correction or reversal transaction protocol
- No AI Wallet integration
- No external financial execution
- No generic JSON Schema evaluation engine

### Repository Structure

```text
github-economic-agent-network/
├── README.md
├── CHANGELOG.md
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

### Design Philosophy

```text
Structures may multiply.

Authorized virtual value must be conserved.

Knowledge should circulate freely.

Contributions should remain traceable.

Economic boundaries must remain enforceable.

Humans remain sovereign.
```

---

## Future Development Candidates

### v0.2 - Contribution Graph

- Advanced multi-parent attribution
- Shared ancestor contribution analysis
- Deterministic DAG allocation policies
- Contribution evidence evaluation
- Virtual distribution correction records

### v0.3 - Protocol Interoperability

- SAP integration
- Concept Protocol integration
- QuestionTube integration
- Royalty OS integration
- Cross-repository asset references

### v0.4 - Economic Transition Gateway

- Runtime governance enforcement
- Rights verification
- Authorization verification
- Budget boundary validation
- Economic transition simulation

### v1.0 - Economic Interoperability

- Optional external financial integration
- Human-governed AI Wallet interfaces
- Independent security validation
- Financial audit interfaces

Future versions are conditional development candidates.

No financial integration or future release
is guaranteed by this roadmap.

---

## Release Principles

GEAN development SHOULD prioritize:

- Preservation before expansion
- Reuse before duplication
- Validation before integration
- Compatibility before complexity
- Human authorization before execution
- Structural sustainability before uncontrolled growth

---

**GitHub Economic Agent Network (GEAN)**

Preserve structures.
Connect capabilities.
Trace contributions.
Return value responsibly.
Keep humans sovereign.
