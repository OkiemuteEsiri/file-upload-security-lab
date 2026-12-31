"""Local-only file acceptance, content validation, quarantine and storage controls assessment."""
from engine import Rule, exact, main

TITLE = 'File Upload Security Assessment Lab'
SCHEMA = {'size_bytes': int, 'max_size_bytes': int, 'extension_allowed': bool, 'content_type_matches': bool, 'observed_acceptance': bool, 'content_inspected': bool, 'quarantine_required': bool, 'quarantine_enforced': bool, 'isolated_storage': bool, 'download_authorization': bool}
RULES = (
    Rule('UPL-01', 'File acceptance policy', 'High', 'Acceptance of policy-violating content can expose application and storage components.', 'Reject invalid type, size or content evidence at the application boundary.'),
    Rule('UPL-02', 'Content inspection', 'High', 'Trusting superficial metadata may permit unexpected or harmful content.', 'Independently inspect accepted content and reject mismatches.'),
    Rule('UPL-03', 'Quarantine control', 'High', 'Unreviewed uploads may become available before required safety checks finish.', 'Enforce a quarantine and explicit release gate where policy requires it.'),
    Rule('UPL-04', 'Storage isolation', 'High', 'Unsafe placement of uploaded files can expose the application to unexpected content handling.', 'Keep uploads outside executable/public application paths and access them through controlled handlers.'),
    Rule('UPL-05', 'Download authorization', 'Medium', 'Unauthenticated or unauthorized retrieval may expose uploaded documents.', 'Check authorization for each stored object before download.'),
)

def evaluate(observation: dict) -> dict[str, bool]:
    o = exact(observation, SCHEMA, "observation")
    if o["size_bytes"] < 0 or o["max_size_bytes"] <= 0 or o["max_size_bytes"] > 10**12:
        raise ValueError("invalid size policy")
    expected=(o["size_bytes"]<=o["max_size_bytes"] and o["extension_allowed"] and o["content_type_matches"])
    return {"UPL-01":expected or not o["observed_acceptance"],
            "UPL-02":o["content_inspected"],"UPL-03":not o["quarantine_required"] or o["quarantine_enforced"],
            "UPL-04":o["isolated_storage"],"UPL-05":o["download_authorization"]}

if __name__ == "__main__":
    raise SystemExit(main(RULES, evaluate, TITLE))
