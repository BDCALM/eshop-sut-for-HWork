"""
Pseudocode: AI-Driven API Test Generator for EShop SUT (Bloom-AI Level G9.5)
Maps 1-to-1 with the Self-Drawn Architecture Diagram in HW06/evidence/diagrams/
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any

@dataclass
class EndpointContract:
    method: str
    path: str
    auth_required: bool
    required_role: str                  # "public" | "user" | "admin"
    parameters: List[Dict[str, Any]]    # name, type, constraints, min, max, enum
    state_rules: Dict[str, List[str]]   # allowed state transitions (e.g., FR-10)
    security_rules: List[str]           # applicable SEC-01 .. SEC-07 IDs
    expected_schema: Dict[str, str]     # field -> expected JSON data type

@dataclass
class TestCase:
    tc_id: str
    category: str                       # "Domain/BVA" | "State" | "Security" | "Schema"
    title: str                          # Action + Function + Condition
    headers: Dict[str, str]
    payload: Dict[str, Any]
    expected_status: int
    assertions: List[str]
    audit_flag: str = "PENDING_HUMAN_AUDIT"


# ==============================================================================
# STAGE 1: Spec & Constraint Extraction
# ==============================================================================
def extract_endpoint_contract(api_spec_md: str, readme_srs_md: str, target_endpoint: str) -> EndpointContract:
    raw_api = parse_api_specification(api_spec_md, target_endpoint)
    business_rules = cross_reference_functional_rules(readme_srs_md, target_endpoint)
    security_policies = map_security_requirements(readme_srs_md, target_endpoint)

    return EndpointContract(
        method=raw_api.method,
        path=raw_api.path,
        auth_required=raw_api.requires_bearer_token,
        required_role=business_rules.required_role,
        parameters=merge_parameter_constraints(raw_api.body_schema, business_rules.validation_rules),
        state_rules=business_rules.state_machine,
        security_rules=security_policies,
        expected_schema=raw_api.response_schema
    )


# ==============================================================================
# STAGE 2: Multi-Dimensional Test Matrix Synthesis
# ==============================================================================
def analyze_domain_and_bva(contract: EndpointContract) -> List[TestCase]:
    cases = []
    nominal_payload = build_valid_nominal_payload(contract.parameters)

    # 1. Valid equivalence classes (Weak Normal combination)
    cases.append(create_test_case("Domain/BVA", "Valid nominal input", nominal_payload, expected_status=200))

    # 2. Invalid equivalence classes & 3-value BVA (One-Variable-at-a-Time / Single-Fault)
    for param in contract.parameters:
        if param["type"] in ("number", "string_length"):
            lb, ub = param["min"], param["max"]
            for boundary_val in [lb - 1, lb, lb + 1, ub - 1, ub, ub + 1]:
                mutated = mutate_single_field(nominal_payload, param["name"], boundary_val)
                exp_status = 200 if (lb <= boundary_val <= ub) else 400
                cases.append(create_test_case("Domain/BVA", f"BVA on {param['name']}={boundary_val}", mutated, exp_status))

        for invalid_val in generate_invalid_equivalence_representatives(param):
            mutated = mutate_single_field(nominal_payload, param["name"], invalid_val)
            cases.append(create_test_case("Domain/BVA", f"Invalid partition {param['name']}", mutated, expected_status=400))

    return cases


def analyze_state_transitions(contract: EndpointContract) -> List[TestCase]:
    if not contract.state_rules:
        return []
    cases = []
    for current_state, allowed_next_states in contract.state_rules.items():
        all_states = list(contract.state_rules.keys())
        for target_state in all_states:
            is_valid = target_state in allowed_next_states
            exp_status = 200 if is_valid else 400
            cases.append(create_test_case(
                "State",
                f"Transition {current_state} -> {target_state}",
                {"status": target_state},
                expected_status=exp_status
            ))
    return cases


def analyze_security_vectors(contract: EndpointContract) -> List[TestCase]:
    cases = []
    nominal_payload = build_valid_nominal_payload(contract.parameters)

    if "SEC-02" in contract.security_rules:
        cases.append(create_test_case("Security", "Missing Authorization header", nominal_payload, 401, auth="NONE"))
        cases.append(create_test_case("Security", "Malformed or expired JWT", nominal_payload, 401, auth="INVALID_JWT"))

    if "SEC-03" in contract.security_rules and contract.required_role == "admin":
        cases.append(create_test_case("Security", "Vertical privilege escalation with user JWT", nominal_payload, 403, auth="USER_JWT"))

    if "SEC-06" in contract.security_rules:
        escalated_payload = {**nominal_payload, "role": "admin"}
        cases.append(create_test_case("Security", "Mass assignment role=admin", escalated_payload, 400, auth="USER_JWT"))

    for param in contract.parameters:
        if param["type"] == "string":
            if "SEC-04" in contract.security_rules:
                xss_payload = mutate_single_field(nominal_payload, param["name"], "<script>alert(1)</script>")
                cases.append(create_test_case("Security", f"XSS injection in {param['name']}", xss_payload, 400))
            if "SEC-05" in contract.security_rules:
                sqli_payload = mutate_single_field(nominal_payload, param["name"], "' OR '1'='1")
                cases.append(create_test_case("Security", f"SQL injection in {param['name']}", sqli_payload, 400))

    return cases


def analyze_response_schema(contract: EndpointContract) -> List[TestCase]:
    nominal_payload = build_valid_nominal_payload(contract.parameters)
    schema_assertions = [
        "Verify Content-Type is application/json",
        f"Verify response keys and types match {contract.expected_schema}",
        "Verify sensitive fields (password, resetToken) are not leaked"
    ]
    return [create_test_case("Schema", "Verify response JSON contract", nominal_payload, 200, assertions=schema_assertions)]


# ==============================================================================
# STAGE 3: Self-Audit & Anti-Hallucination Gate
# ==============================================================================
def self_audit_gate(raw_cases: List[TestCase], contract: EndpointContract) -> List[TestCase]:
    audited_cases = []
    seen_signatures = set()

    for tc in raw_cases:
        signature = (tc.category, str(tc.headers), str(tc.payload))
        if signature in seen_signatures:
            continue  # Deduplicate identical test vectors
        seen_signatures.add(signature)

        # Enforce Single-Fault invariant on negative test cases
        if tc.expected_status >= 400 and count_invalid_fields(tc.payload, contract) > 1:
            continue

        # Flag cases where spec is silent on exact error code
        if is_spec_ambiguous(tc, contract):
            tc.audit_flag = "NEEDS_HUMAN_REVIEW"

        audited_cases.append(tc)

    return audited_cases


# ==============================================================================
# STAGE 4: Executable Artifact Emission & Human-in-the-Loop Entrypoint
# ==============================================================================
def generate_api_test_suite(api_spec_md: str, readme_srs_md: str, target_endpoint: str, student_id: str = "23120242"):
    contract = extract_endpoint_contract(api_spec_md, readme_srs_md, target_endpoint)

    raw_matrix = []
    raw_matrix.extend(analyze_domain_and_bva(contract))
    raw_matrix.extend(analyze_state_transitions(contract))
    raw_matrix.extend(analyze_security_vectors(contract))
    raw_matrix.extend(analyze_response_schema(contract))

    curated_cases = self_audit_gate(raw_matrix, contract)

    # Emit artifacts for Human Audit -> Postman/Newman Execution
    export_markdown_and_excel(curated_cases, output_dir="HW06/test-cases/")
    export_postman_collection(curated_cases, student_id=student_id, output_path="HW06/postman/")
    export_ddt_data_files(curated_cases, output_dir="HW06/postman/data/")

    return curated_cases