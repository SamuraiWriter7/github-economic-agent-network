"""GEAN v0.1 reference validator.

Structural Capital & Virtual Value Circulation.

Python 3.11+
Standard library only.
No network access or financial execution.
"""

from __future__ import annotations

import copy
import json
import sys
from collections import deque
from pathlib import Path


# ============================================================
# 1. Configuration
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
EXAMPLES = ROOT / "examples"
SCHEMA = ROOT / "schemas" / "value-event.schema.json"

SCHEMA_VERSION = "0.1"

ASSET_TYPES = {
    "question",
    "concept",
    "structure",
    "protocol",
    "implementation",
    "validation",
    "failure",
}

USAGE_TYPES = {
    "reference",
    "reuse",
    "derivation",
    "composition",
    "validation",
}

VERIFICATION_STATES = {
    "unverified",
    "verified",
    "rejected",
}

GOVERNANCE_STATES = {
    "ACTIVE",
    "HOLD",
    "STOPPED",
}


# ============================================================
# 2. Validation Error
# ============================================================

class ValidationError(Exception):
    """Expected GEAN specification violation."""

    def __init__(self, code, message):
        self.code = code
        self.message = message
        super().__init__(f"{code}: {message}")


def reject(code, message):
    raise ValidationError(code, message)


# ============================================================
# 3. Strict JSON Loading
# ============================================================

def reject_duplicate_keys(pairs):
    result = {}

    for key, value in pairs:
        if key in result:
            reject(
                "GEAN-E001",
                f"Duplicate JSON object key: {key}",
            )

        result[key] = value

    return result


def reject_json_constant(value):
    reject(
        "GEAN-E001",
        f"Unsupported JSON numeric constant: {value}",
    )


def parse_json(text):
    try:
        return json.loads(
            text,
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_json_constant,
        )
    except json.JSONDecodeError as exc:
        reject(
            "GEAN-E001",
            f"Invalid JSON: {exc}",
        )


def load_json(path):
    # File errors are intentionally not converted into
    # expected specification violations.
    return parse_json(
        path.read_text(encoding="utf-8")
    )


# ============================================================
# 4. Common Validation Utilities
# ============================================================

def require_object(value, context):
    if type(value) is not dict:
        reject(
            "GEAN-E004",
            f"{context} must be an object.",
        )


def require_fields(
    value,
    required,
    context,
    code="GEAN-E004",
):
    require_object(value, context)

    required = set(required)
    actual = set(value)

    missing = required - actual
    unknown = actual - required

    if missing:
        reject(
            code,
            f"{context}: missing fields "
            f"{sorted(missing)}",
        )

    if unknown:
        reject(
            "GEAN-E004",
            f"{context}: unknown fields "
            f"{sorted(unknown)}",
        )


def require_string(
    value,
    context,
    code="GEAN-E005",
):
    if type(value) is not str or not value.strip():
        reject(
            code,
            f"{context} must be a non-empty string.",
        )

    return value


def require_array(value, context):
    if type(value) is not list:
        reject(
            "GEAN-E005",
            f"{context} must be an array.",
        )

    return value


def require_boolean(value, context):
    if type(value) is not bool:
        reject(
            "GEAN-E005",
            f"{context} must be a boolean.",
        )

    return value


def require_integer(
    value,
    context,
    minimum=0,
):
    # bool is a subclass of int in Python.
    # An exact type check is therefore required.
    if type(value) is not int:
        reject(
            "GEAN-E034",
            f"{context} must be an exact integer.",
        )

    if value < minimum:
        reject(
            "GEAN-E034",
            f"{context} must be >= {minimum}.",
        )

    return value


def require_enum(
    value,
    allowed,
    context,
    code="GEAN-E005",
):
    require_string(value, context, code)

    if value not in allowed:
        reject(
            code,
            f"{context}: unsupported value {value!r}.",
        )

    return value


def require_unique(
    value,
    seen,
    code,
    context,
):
    if value in seen:
        reject(
            code,
            f"{context}: duplicate identifier {value}",
        )

    seen.add(value)


def validate_header(dataset, expected_type):
    require_object(dataset, "Dataset")

    if "schema_version" not in dataset:
        reject(
            "GEAN-E004",
            "Missing schema_version.",
        )

    if dataset["schema_version"] != SCHEMA_VERSION:
        reject(
            "GEAN-E002",
            "Unsupported schema version.",
        )

    if dataset.get("dataset_type") != expected_type:
        reject(
            "GEAN-E003",
            f"Expected dataset type: {expected_type}",
        )


# ============================================================
# 5. Structural Asset Validation
# ============================================================

def validate_asset_lineage(dataset):
    validate_header(dataset, "asset_lineage")

    require_fields(
        dataset,
        {
            "schema_version",
            "dataset_type",
            "assets",
        },
        "Asset lineage dataset",
    )

    assets = require_array(
        dataset["assets"],
        "assets",
    )

    registry = {}

    for asset in assets:
        require_fields(
            asset,
            {
                "asset_id",
                "asset_type",
                "name",
                "repository",
                "version",
                "parents",
            },
            "Structural asset",
        )

        asset_id = require_string(
            asset["asset_id"],
            "asset_id",
        )

        if asset_id in registry:
            reject(
                "GEAN-E010",
                f"Duplicate asset identifier: {asset_id}",
            )

        require_enum(
            asset["asset_type"],
            ASSET_TYPES,
            f"{asset_id}.asset_type",
        )

        for field in (
            "name",
            "repository",
            "version",
        ):
            require_string(
                asset[field],
                f"{asset_id}.{field}",
            )

        parents = require_array(
            asset["parents"],
            f"{asset_id}.parents",
        )

        seen_parents = set()

        for parent_id in parents:
            require_string(
                parent_id,
                f"{asset_id}.parent",
            )

            require_unique(
                parent_id,
                seen_parents,
                "GEAN-E014",
                f"{asset_id}.parents",
            )

            if parent_id == asset_id:
                reject(
                    "GEAN-E012",
                    f"Self-referential lineage: {asset_id}",
                )

        registry[asset_id] = asset

    # Resolve references after registering every asset.
    for asset_id, asset in registry.items():
        for parent_id in asset["parents"]:
            if parent_id not in registry:
                reject(
                    "GEAN-E011",
                    f"{asset_id}: unknown parent {parent_id}",
                )

    validate_dag(registry)

    return registry


# ============================================================
# 6. Directed Acyclic Graph Validation
# ============================================================

def validate_dag(registry):
    """Validate lineage using Kahn's topological algorithm."""

    children = {
        asset_id: []
        for asset_id in registry
    }

    indegree = {
        asset_id: len(asset["parents"])
        for asset_id, asset in registry.items()
    }

    for asset_id, asset in registry.items():
        for parent_id in asset["parents"]:
            children[parent_id].append(asset_id)

    queue = deque(
        asset_id
        for asset_id, degree in indegree.items()
        if degree == 0
    )

    processed = 0

    while queue:
        current = queue.popleft()
        processed += 1

        for child_id in children[current]:
            indegree[child_id] -= 1

            if indegree[child_id] == 0:
                queue.append(child_id)

    if processed != len(registry):
        reject(
            "GEAN-E013",
            "Cyclic asset lineage detected.",
        )


def get_eligible_assets(asset_id, registry):
    """Return the directly used asset and all its ancestors."""

    eligible = set()
    pending = [asset_id]

    while pending:
        current = pending.pop()

        if current in eligible:
            continue

        if current not in registry:
            reject(
                "GEAN-E021",
                f"Unknown asset reference: {current}",
            )

        eligible.add(current)

        pending.extend(
            registry[current]["parents"]
        )

    return eligible


# ============================================================
# 7. Usage Event Validation
# ============================================================

def validate_usage_events(events, registry):
    require_array(events, "usage_events")

    usage_registry = {}

    for event in events:
        require_fields(
            event,
            {
                "usage_id",
                "asset_id",
                "usage_type",
                "outcome_ref",
                "evidence_refs",
                "verification_status",
            },
            "Usage event",
        )

        usage_id = require_string(
            event["usage_id"],
            "usage_id",
        )

        if usage_id in usage_registry:
            reject(
                "GEAN-E020",
                f"Duplicate usage identifier: {usage_id}",
            )

        asset_id = require_string(
            event["asset_id"],
            f"{usage_id}.asset_id",
        )

        if asset_id not in registry:
            reject(
                "GEAN-E021",
                f"{usage_id}: unknown asset {asset_id}",
            )

        require_enum(
            event["usage_type"],
            USAGE_TYPES,
            f"{usage_id}.usage_type",
            "GEAN-E022",
        )

        require_string(
            event["outcome_ref"],
            f"{usage_id}.outcome_ref",
        )

        evidence = require_array(
            event["evidence_refs"],
            f"{usage_id}.evidence_refs",
        )

        seen_evidence = set()

        for evidence_ref in evidence:
            require_string(
                evidence_ref,
                f"{usage_id}.evidence_ref",
            )

            require_unique(
                evidence_ref,
                seen_evidence,
                "GEAN-E025",
                f"{usage_id}.evidence_refs",
            )

        status = require_enum(
            event["verification_status"],
            VERIFICATION_STATES,
            f"{usage_id}.verification_status",
        )

        if status == "verified" and not evidence:
            reject(
                "GEAN-E023",
                f"{usage_id}: verified usage requires evidence.",
            )

        usage_registry[usage_id] = event

    return usage_registry


# ============================================================
# 8. Economic Transition Gate
# ============================================================

def validate_settlement(settlement, event_id):
    require_fields(
        settlement,
        {
            "mode",
            "conversion_requested",
            "external_payment_requested",
        },
        f"{event_id}.settlement",
    )

    require_enum(
        settlement["mode"],
        {"virtual_only"},
        f"{event_id}.settlement.mode",
        "GEAN-E050",
    )

    require_boolean(
        settlement["conversion_requested"],
        f"{event_id}.conversion_requested",
    )

    require_boolean(
        settlement["external_payment_requested"],
        f"{event_id}.external_payment_requested",
    )

    if settlement["conversion_requested"]:
        reject(
            "GEAN-E051",
            f"{event_id}: forbidden conversion request.",
        )

    if settlement["external_payment_requested"]:
        reject(
            "GEAN-E052",
            f"{event_id}: forbidden external payment request. "
            "Economic transition gate remains closed.",
        )


# ============================================================
# 9. Human Governance Validation
# ============================================================

def validate_governance(
    governance,
    event_id,
    seen_approvals,
):
    require_fields(
        governance,
        {
            "state",
            "approval",
        },
        f"{event_id}.governance",
        code="GEAN-E042",
    )

    state = require_enum(
        governance["state"],
        GOVERNANCE_STATES,
        f"{event_id}.governance.state",
        "GEAN-E040",
    )

    if state != "ACTIVE":
        reject(
            "GEAN-E041",
            f"{event_id}: allocation prohibited "
            f"in {state} state.",
        )

    approval = governance["approval"]

    if type(approval) is not dict:
        reject(
            "GEAN-E042",
            f"{event_id}: invalid approval record.",
        )

    require_fields(
        approval,
        {
            "approved",
            "actor_type",
            "approver_id",
            "approval_ref",
        },
        f"{event_id}.approval",
        code="GEAN-E042",
    )

    if approval["approved"] is not True:
        reject(
            "GEAN-E042",
            f"{event_id}: explicit approval required.",
        )

    require_enum(
        approval["actor_type"],
        {"human"},
        f"{event_id}.approval.actor_type",
        "GEAN-E043",
    )

    require_string(
        approval["approver_id"],
        f"{event_id}.approver_id",
        "GEAN-E042",
    )

    approval_ref = require_string(
        approval["approval_ref"],
        f"{event_id}.approval_ref",
        "GEAN-E042",
    )

    require_unique(
        approval_ref,
        seen_approvals,
        "GEAN-E044",
        "Approval reference",
    )


# ============================================================
# 10. Virtual Value Conservation
# ============================================================

def validate_allocations(
    event,
    registry,
    usage_registry,
):
    event_id = event["event_id"]

    authorized_total = require_integer(
        event["authorized_total"],
        f"{event_id}.authorized_total",
    )

    reserved_value = require_integer(
        event["reserved_value"],
        f"{event_id}.reserved_value",
    )

    allocations = require_array(
        event["allocations"],
        f"{event_id}.allocations",
    )

    used_asset = usage_registry[
        event["usage_id"]
    ]["asset_id"]

    eligible_assets = get_eligible_assets(
        used_asset,
        registry,
    )

    seen_recipients = set()
    allocated_total = 0

    for allocation in allocations:
        require_fields(
            allocation,
            {
                "asset_id",
                "amount",
            },
            f"{event_id}.allocation",
        )

        asset_id = require_string(
            allocation["asset_id"],
            f"{event_id}.allocation.asset_id",
        )

        if asset_id not in registry:
            reject(
                "GEAN-E021",
                f"{event_id}: unknown recipient {asset_id}",
            )

        if asset_id not in eligible_assets:
            reject(
                "GEAN-E037",
                f"{event_id}: ineligible recipient {asset_id}",
            )

        require_unique(
            asset_id,
            seen_recipients,
            "GEAN-E035",
            f"{event_id}.allocations",
        )

        amount = require_integer(
            allocation["amount"],
            f"{event_id}.{asset_id}.amount",
            minimum=1,
        )

        allocated_total += amount

    accounted_total = allocated_total + reserved_value

    if accounted_total != authorized_total:
        reject(
            "GEAN-E036",
            f"{event_id}: value conservation violation. "
            f"Authorized total: {authorized_total} VC; "
            f"Allocated total: {allocated_total} VC; "
            f"Reserved value: {reserved_value} VC; "
            f"Accounted total: {accounted_total} VC.",
        )


# ============================================================
# 11. Distribution Event Validation
# ============================================================

def validate_distribution_events(
    events,
    registry,
    usage_registry,
):
    require_array(
        events,
        "distribution_events",
    )

    seen_event_ids = set()
    seen_usage_ids = set()
    seen_approvals = set()

    # First pass:
    # Event identity takes precedence over secondary
    # duplicate usage and approval violations.
    for event in events:
        require_fields(
            event,
            {
                "event_id",
                "event_type",
                "usage_id",
                "unit",
                "authorized_total",
                "allocations",
                "reserved_value",
                "governance",
                "settlement",
            },
            "Distribution event",
        )

        event_id = require_string(
            event["event_id"],
            "event_id",
        )

        require_unique(
            event_id,
            seen_event_ids,
            "GEAN-E030",
            "Distribution event",
        )

    # Second pass:
    # Validate every unique distribution.
    for event in events:
        event_id = event["event_id"]

        require_enum(
            event["event_type"],
            {"virtual_distribution"},
            f"{event_id}.event_type",
        )

        usage_id = require_string(
            event["usage_id"],
            f"{event_id}.usage_id",
        )

        if usage_id not in usage_registry:
            reject(
                "GEAN-E031",
                f"{event_id}: unknown usage {usage_id}",
            )

        usage = usage_registry[usage_id]

        if usage["verification_status"] != "verified":
            reject(
                "GEAN-E024",
                f"{event_id}: usage is not verified.",
            )

        require_enum(
            event["unit"],
            {"VC"},
            f"{event_id}.unit",
            "GEAN-E033",
        )

        validate_settlement(
            event["settlement"],
            event_id,
        )

        validate_governance(
            event["governance"],
            event_id,
            seen_approvals,
        )

        require_unique(
            usage_id,
            seen_usage_ids,
            "GEAN-E032",
            "Distribution usage",
        )

        validate_allocations(
            event,
            registry,
            usage_registry,
        )


# ============================================================
# 12. Value Event Dataset Validation
# ============================================================

def validate_value_events(dataset, registry):
    validate_header(
        dataset,
        "value_events",
    )

    require_fields(
        dataset,
        {
            "schema_version",
            "dataset_type",
            "usage_events",
            "distribution_events",
        },
        "Value event dataset",
    )

    usage_registry = validate_usage_events(
        dataset["usage_events"],
        registry,
    )

    validate_distribution_events(
        dataset["distribution_events"],
        registry,
        usage_registry,
    )

    return True


def validate_dataset(
    lineage_dataset,
    value_dataset=None,
):
    registry = validate_asset_lineage(
        lineage_dataset
    )

    if value_dataset is not None:
        validate_value_events(
            value_dataset,
            registry,
        )

    return True


# ============================================================
# 13. Test Runner
# ============================================================

class TestRunner:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def run(
        self,
        name,
        operation,
        expected_error=None,
    ):
        try:
            operation()

        except ValidationError as exc:
            if (
                expected_error is not None
                and exc.code == expected_error
            ):
                self.passed += 1

                print(f"[PASS] {name}")
                print(
                    f"       Expected rejection: {exc.code}"
                )
                print(f"       {exc.message}")

                return True

            self.failed += 1

            print(f"[FAIL] {name}")
            print(f"       Expected: {expected_error}")
            print(f"       Actual: {exc}")

            return False

        except Exception as exc:
            # Unexpected internal exceptions must never
            # count as successful expected-invalid tests.
            self.failed += 1

            print(f"[FAIL] {name}")
            print(
                "       GEAN-E090: "
                f"{type(exc).__name__}: {exc}"
            )

            return False

        if expected_error is not None:
            self.failed += 1

            print(f"[FAIL] {name}")
            print(
                f"       Expected rejection: {expected_error}"
            )
            print("       Dataset was accepted.")

            return False

        self.passed += 1
        print(f"[PASS] {name}")

        return True

    def summary(self, title):
        total = self.passed + self.failed

        print()
        print(title)
        print("-" * 60)
        print(f"Total:  {total}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")

        return self.failed == 0


# ============================================================
# 14. Canonical Example Tests
# ============================================================

def run_canonical_tests(
    lineage,
    values,
):
    runner = TestRunner()

    runner.run(
        "asset-lineage.json",
        lambda: validate_dataset(lineage),
    )

    runner.run(
        "virtual-distribution.json",
        lambda: validate_dataset(
            lineage,
            values,
        ),
    )

    invalid_examples = [
        (
            "invalid-distribution.json",
            "GEAN-E036",
        ),
        (
            "duplicate-event.json",
            "GEAN-E030",
        ),
        (
            "forbidden-settlement.json",
            "GEAN-E052",
        ),
    ]

    for filename, expected_error in invalid_examples:
        path = EXAMPLES / filename

        runner.run(
            filename,
            lambda p=path: validate_dataset(
                lineage,
                load_json(p),
            ),
            expected_error,
        )

    return runner


# ============================================================
# 15. In-Memory Mutation Helpers
# ============================================================

def first_usage(values):
    return values["usage_events"][0]


def first_distribution(values):
    return values["distribution_events"][0]


def first_allocation(values):
    return first_distribution(
        values
    )["allocations"][0]


def approval_record(values):
    return first_distribution(
        values
    )["governance"]["approval"]


def settlement_record(values):
    return first_distribution(
        values
    )["settlement"]


def add_unrelated_asset(lineage):
    lineage["assets"].append(
        {
            "asset_id": "ASSET-X",
            "asset_type": "concept",
            "name": "Unrelated Concept",
            "repository": (
                "https://github.com/example/unrelated"
            ),
            "version": "v0.1.0",
            "parents": [],
        }
    )


def duplicate_distribution(
    values,
    new_event_id=None,
    new_usage_id=None,
    new_approval_ref=None,
):
    duplicate = copy.deepcopy(
        first_distribution(values)
    )

    if new_event_id is not None:
        duplicate["event_id"] = new_event_id

    if new_usage_id is not None:
        duplicate["usage_id"] = new_usage_id

    if new_approval_ref is not None:
        duplicate["governance"][
            "approval"
        ]["approval_ref"] = new_approval_ref

    values["distribution_events"].append(
        duplicate
    )


def add_second_usage(values):
    usage = copy.deepcopy(
        first_usage(values)
    )

    usage["usage_id"] = "USE-002"
    usage["outcome_ref"] = "OUTCOME-002"
    usage["evidence_refs"] = ["EVIDENCE-002"]

    values["usage_events"].append(usage)


def test_case(
    runner,
    name,
    base_lineage,
    base_values,
    mutation=None,
    expected_error=None,
    lineage_only=False,
):
    def operation():
        lineage = copy.deepcopy(
            base_lineage
        )

        values = copy.deepcopy(
            base_values
        )

        if mutation is not None:
            mutation(lineage, values)

        if lineage_only:
            validate_dataset(lineage)
        else:
            validate_dataset(
                lineage,
                values,
            )

    runner.run(
        name,
        operation,
        expected_error,
    )


# ============================================================
# 16. Conformance Tests T01-T41
# ============================================================

def run_conformance_tests(
    base_lineage,
    base_values,
):
    runner = TestRunner()

    def case(
        name,
        mutation=None,
        error=None,
        lineage_only=False,
    ):
        test_case(
            runner,
            name,
            base_lineage,
            base_values,
            mutation,
            error,
            lineage_only,
        )

    # T01: Valid lineage
    case(
        "T01 Valid lineage",
        lineage_only=True,
    )

    # T02: Valid virtual distribution
    case(
        "T02 Valid virtual distribution",
    )

    # T03: Excess distribution
    case(
        "T03 Excess distribution",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", 600
        ),
        "GEAN-E036",
    )

    # T04: Unaccounted value
    case(
        "T04 Unaccounted value",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", 400
        ),
        "GEAN-E036",
    )

    # T05: Negative allocation
    case(
        "T05 Negative allocation",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", -1
        ),
        "GEAN-E034",
    )

    # T06: Floating-point allocation
    case(
        "T06 Floating-point allocation",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", 500.0
        ),
        "GEAN-E034",
    )

    # T07: Boolean allocation amount
    case(
        "T07 Boolean allocation amount",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", True
        ),
        "GEAN-E034",
    )

    # T08: Duplicate asset identifier
    case(
        "T08 Duplicate asset identifier",
        lambda l, v: l["assets"].append(
            copy.deepcopy(l["assets"][0])
        ),
        "GEAN-E010",
    )

    # T09: Unknown parent
    case(
        "T09 Unknown parent",
        lambda l, v: l["assets"][1]["parents"].append(
            "UNKNOWN-ASSET"
        ),
        "GEAN-E011",
    )

    # T10: Self-reference
    case(
        "T10 Self-referential lineage",
        lambda l, v: l["assets"][0]["parents"].append(
            "ASSET-A"
        ),
        "GEAN-E012",
    )

    # T11: Cyclic lineage
    case(
        "T11 Cyclic lineage",
        lambda l, v: l["assets"][0]["parents"].append(
            "ASSET-D"
        ),
        "GEAN-E013",
    )

    # T12: Duplicate parent
    case(
        "T12 Duplicate parent",
        lambda l, v: l["assets"][1]["parents"].append(
            "ASSET-A"
        ),
        "GEAN-E014",
    )

    # T13: Unknown usage asset
    case(
        "T13 Unknown usage asset",
        lambda l, v: first_usage(v).__setitem__(
            "asset_id", "UNKNOWN-ASSET"
        ),
        "GEAN-E021",
    )

    # T14: Duplicate usage identifier
    case(
        "T14 Duplicate usage identifier",
        lambda l, v: v["usage_events"].append(
            copy.deepcopy(first_usage(v))
        ),
        "GEAN-E020",
    )

    # T15: Missing contribution evidence
    case(
        "T15 Missing contribution evidence",
        lambda l, v: first_usage(v).__setitem__(
            "evidence_refs", []
        ),
        "GEAN-E023",
    )

    # T16: Unverified usage distribution
    case(
        "T16 Unverified usage distribution",
        lambda l, v: first_usage(v).__setitem__(
            "verification_status", "unverified"
        ),
        "GEAN-E024",
    )

    # T17: Duplicate distribution identifier
    case(
        "T17 Duplicate distribution identifier",
        lambda l, v: duplicate_distribution(v),
        "GEAN-E030",
    )

    # T18: Multiple distributions for one usage
    case(
        "T18 Multiple distributions for one usage",
        lambda l, v: duplicate_distribution(
            v,
            new_event_id="DIST-002",
            new_approval_ref="APPROVAL-002",
        ),
        "GEAN-E032",
    )

    # T19: Duplicate allocation recipient
    def mutate_t19(lineage, values):
        allocations = first_distribution(
            values
        )["allocations"]

        allocations[0]["amount"] -= 1

        allocations.append(
            {
                "asset_id": "ASSET-D",
                "amount": 1,
            }
        )

    case(
        "T19 Duplicate allocation recipient",
        mutate_t19,
        "GEAN-E035",
    )

    # T20: Unknown allocation recipient
    case(
        "T20 Unknown allocation recipient",
        lambda l, v: first_allocation(v).__setitem__(
            "asset_id", "UNKNOWN-ASSET"
        ),
        "GEAN-E021",
    )

    # T21: Ineligible lineage recipient
    def mutate_t21(lineage, values):
        add_unrelated_asset(lineage)

        first_allocation(
            values
        )["asset_id"] = "ASSET-X"

    case(
        "T21 Ineligible lineage recipient",
        mutate_t21,
        "GEAN-E037",
    )

    # T22: Missing human approval
    case(
        "T22 Missing human approval",
        lambda l, v: first_distribution(
            v
        )["governance"].pop("approval"),
        "GEAN-E042",
    )

    # T23: Denied human approval
    case(
        "T23 Denied human approval",
        lambda l, v: approval_record(v).__setitem__(
            "approved", False
        ),
        "GEAN-E042",
    )

    # T24: AI as final approving actor
    case(
        "T24 AI as final approving actor",
        lambda l, v: approval_record(v).__setitem__(
            "actor_type", "ai"
        ),
        "GEAN-E043",
    )

    # T25: Allocation in HOLD state
    case(
        "T25 Allocation in HOLD state",
        lambda l, v: first_distribution(
            v
        )["governance"].__setitem__(
            "state", "HOLD"
        ),
        "GEAN-E041",
    )

    # T26: Allocation in STOPPED state
    case(
        "T26 Allocation in STOPPED state",
        lambda l, v: first_distribution(
            v
        )["governance"].__setitem__(
            "state", "STOPPED"
        ),
        "GEAN-E041",
    )

    # T27: Duplicate approval reference
    def mutate_t27(lineage, values):
        add_second_usage(values)

        duplicate_distribution(
            values,
            new_event_id="DIST-002",
            new_usage_id="USE-002",
        )

    case(
        "T27 Duplicate approval reference",
        mutate_t27,
        "GEAN-E044",
    )

    # T28: Invalid allocation unit
    case(
        "T28 Invalid allocation unit",
        lambda l, v: first_distribution(v).__setitem__(
            "unit", "JPY"
        ),
        "GEAN-E033",
    )

    # T29: Currency conversion request
    case(
        "T29 Currency conversion request",
        lambda l, v: settlement_record(v).__setitem__(
            "conversion_requested", True
        ),
        "GEAN-E051",
    )

    # T30: External payment request
    case(
        "T30 External payment request",
        lambda l, v: settlement_record(v).__setitem__(
            "external_payment_requested", True
        ),
        "GEAN-E052",
    )

    # T31: Unsupported settlement mode
    case(
        "T31 Unsupported settlement mode",
        lambda l, v: settlement_record(v).__setitem__(
            "mode", "real_settlement"
        ),
        "GEAN-E050",
    )

    # T32: Valid partial reservation
    def mutate_t32(lineage, values):
        event = first_distribution(values)

        event["allocations"][0]["amount"] = 300
        event["reserved_value"] = 200

    case(
        "T32 Valid partial reservation",
        mutate_t32,
    )

    # T33: Valid full reservation
    def mutate_t33(lineage, values):
        event = first_distribution(values)

        event["allocations"] = []
        event["reserved_value"] = 1000

    case(
        "T33 Valid full reservation",
        mutate_t33,
    )

    # T34: Valid multi-parent lineage
    case(
        "T34 Valid multi-parent lineage",
        lambda l, v: l["assets"][3]["parents"].append(
            "ASSET-B"
        ),
    )

    # T35: Unknown schema version
    case(
        "T35 Unknown schema version",
        lambda l, v: v.__setitem__(
            "schema_version", "9.9"
        ),
        "GEAN-E002",
    )

    # T36: Unknown record field
    case(
        "T36 Unknown record field",
        lambda l, v: first_distribution(v).__setitem__(
            "unauthorized_field", True
        ),
        "GEAN-E004",
    )

    # T37: Duplicate JSON object key
    runner.run(
        "T37 Duplicate JSON object key",
        lambda: parse_json(
            '{"asset_id":"ASSET-A",'
            '"asset_id":"ASSET-B"}'
        ),
        "GEAN-E001",
    )

    # T38: Negative reserved value
    case(
        "T38 Negative reserved value",
        lambda l, v: first_distribution(v).__setitem__(
            "reserved_value", -1
        ),
        "GEAN-E034",
    )

    # T39: Duplicate evidence reference
    case(
        "T39 Duplicate evidence reference",
        lambda l, v: first_usage(v)[
            "evidence_refs"
        ].append("EVIDENCE-001"),
        "GEAN-E025",
    )

    # T40: Unknown usage reference
    case(
        "T40 Unknown usage reference",
        lambda l, v: first_distribution(v).__setitem__(
            "usage_id", "UNKNOWN-USAGE"
        ),
        "GEAN-E031",
    )

    # T41: Zero-value allocation recipient
    case(
        "T41 Zero-value allocation recipient",
        lambda l, v: first_allocation(v).__setitem__(
            "amount", 0
        ),
        "GEAN-E034",
    )

    return runner


# ============================================================
# 17. Schema File Integrity Check
# ============================================================

def check_schema_file():
    """Check schema presence and basic document integrity.

    This is not a generic JSON Schema evaluator.
    GEAN constraints are enforced directly by the
    reference validation functions.
    """

    schema = load_json(SCHEMA)

    require_object(
        schema,
        "GEAN schema document",
    )

    if schema.get("$schema") != (
        "https://json-schema.org/draft/2020-12/schema"
    ):
        reject(
            "GEAN-E004",
            "Unexpected JSON Schema dialect.",
        )

    definitions = schema.get("$defs")

    require_object(
        definitions,
        "Schema definitions",
    )

    required_definitions = {
        "Asset",
        "AssetLineageDataset",
        "UsageEvent",
        "Allocation",
        "Approval",
        "Governance",
        "Settlement",
        "DistributionEvent",
        "ValueEventDataset",
    }

    missing = (
        required_definitions
        - set(definitions)
    )

    if missing:
        reject(
            "GEAN-E004",
            f"Missing schema definitions: {sorted(missing)}",
        )


# ============================================================
# 18. Main
# ============================================================

def main():
    print("=" * 60)
    print("GEAN v0.1 Reference Validator")
    print("Structural Capital & Virtual Value Circulation")
    print("Execution mode: VIRTUAL ONLY")
    print("Economic transition gate: CLOSED")
    print("=" * 60)

    try:
        check_schema_file()

        print()
        print("[PASS] Schema file integrity")

        lineage = load_json(
            EXAMPLES / "asset-lineage.json"
        )

        values = load_json(
            EXAMPLES / "virtual-distribution.json"
        )

        print()
        print("Canonical Example Validation")
        print("-" * 60)

        canonical = run_canonical_tests(
            lineage,
            values,
        )

        canonical_ok = canonical.summary(
            "Canonical Example Summary"
        )

        if not canonical_ok:
            print()
            print("GEAN canonical validation failed.")
            return 1

        print()
        print("GEAN Conformance Tests")
        print("-" * 60)

        conformance = run_conformance_tests(
            lineage,
            values,
        )

        conformance_ok = conformance.summary(
            "Conformance Test Summary"
        )

        total_passed = (
            canonical.passed
            + conformance.passed
        )

        total_failed = (
            canonical.failed
            + conformance.failed
        )

        total_tests = (
            total_passed
            + total_failed
        )

        print()
        print("=" * 60)
        print("GEAN FINAL VALIDATION SUMMARY")
        print("=" * 60)
        print("Schema integrity: PASS")
        print(f"Canonical examples: {canonical.passed}/5")
        print(
            f"Conformance tests: {conformance.passed}/41"
        )
        print(f"Total tests: {total_tests}")
        print(f"Passed: {total_passed}")
        print(f"Failed: {total_failed}")
        print("Financial settlement: NOT EXECUTED")
        print("Economic transition gate: CLOSED")

        if (
            canonical_ok
            and conformance_ok
            and total_tests == 46
        ):
            print()
            print(
                "GEAN validation completed successfully."
            )
            return 0

        print()
        print("GEAN validation failed.")

        return 1

    except ValidationError as exc:
        print(f"[FAIL] {exc}")
        return 1

    except Exception as exc:
        print(
            "[FAIL] GEAN-E090: "
            f"{type(exc).__name__}: {exc}"
        )
        return 1


if __name__ == "__main__":
    sys.exit(main())
