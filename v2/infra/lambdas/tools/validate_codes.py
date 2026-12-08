"""Gateway tool: validate ICD-10, CPT/HCPCS, POS, modifier codes and NPIs against format rules and reference data."""

from __future__ import annotations

from typing import Any

from common import db

from .codes import CPT, HCPCS, ICD10, MODIFIER, POS, normalize_code, normalize_icd10, npi_is_valid

MAX_CODES = 60

# Allowlisted reference tables and their selected columns; _lookup never takes identifiers from callers.
_REF_TABLES = {
    "ref_icd10": "code, description",
    "ref_procedure": "code, description, max_units_per_day",
    "ref_pos": "code, description",
    "ref_modifier": "code, description",
}


def _placeholders(names: dict[str, Any]) -> str:
    """Comma-separated bind placeholders (:c0, :c1, ...) built from generated parameter names only."""
    return ", ".join(":" + n for n in names)


def _lookup(table: str, codes: list[str]) -> dict[str, dict[str, Any]]:
    if not codes:
        return {}
    cols = _REF_TABLES[table]
    names = {f"c{i}": c for i, c in enumerate(codes)}
    # Identifiers come from _REF_TABLES and placeholders from generated names; every code value is a bound parameter.
    sql = f"SELECT {cols} FROM {table} WHERE code IN ({_placeholders(names)})"  # nosec B608
    rows = db.query(sql, names)
    return {r["code"]: r for r in rows}


def handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    icd = sorted({normalize_icd10(c) for c in event.get("icd10_codes") or [] if c})[:MAX_CODES]
    procs = sorted({normalize_code(c) for c in event.get("procedure_codes") or [] if c})[:MAX_CODES]
    pos = sorted({normalize_code(c) for c in event.get("pos_codes") or [] if c})[:MAX_CODES]
    mods = sorted({normalize_code(c) for c in event.get("modifiers") or [] if c})[:MAX_CODES]
    npis = sorted({str(n).strip() for n in event.get("npis") or [] if n})[:MAX_CODES]

    icd_ref = _lookup("ref_icd10", [c for c in icd if ICD10.match(c)])
    proc_ref = _lookup("ref_procedure", [c for c in procs if CPT.match(c) or HCPCS.match(c)])
    pos_ref = _lookup("ref_pos", [c for c in pos if POS.match(c)])
    mod_ref = _lookup("ref_modifier", [c for c in mods if MODIFIER.match(c)])
    providers = {}
    valid_npis = [n for n in npis if npi_is_valid(n)]
    if valid_npis:
        names = {f"n{i}": n for i, n in enumerate(valid_npis)}
        # Placeholders come from generated names; every NPI value is a bound parameter.
        sql = f"SELECT provider_id, npi, name, in_network FROM providers WHERE npi IN ({_placeholders(names)})"  # nosec B608
        rows = db.query(sql, names)
        providers = {r["npi"]: r for r in rows}

    def result(code, ok_format, ref):
        row = ref.get(code)
        return {"code": code, "valid_format": ok_format, "in_reference_set": row is not None, **(row or {})}

    return {
        "icd10": [result(c, bool(ICD10.match(c)), icd_ref) for c in icd],
        "procedures": [
            result(c, bool(CPT.match(c) or HCPCS.match(c)), proc_ref)
            | {"code_system": "HCPCS" if HCPCS.match(c) else "CPT"}
            for c in procs
        ],
        "place_of_service": [result(c, bool(POS.match(c)), pos_ref) for c in pos],
        "modifiers": [result(c, bool(MODIFIER.match(c)), mod_ref) for c in mods],
        "npis": [{"npi": n, "check_digit_valid": npi_is_valid(n), "provider": providers.get(n)} for n in npis],
        "note": "Reference sets are a demo subset; a well-formed code missing from them is a warning, not an error.",
    }
