"""Turkish national ID (TC Kimlik No) validation."""

__all__ = ["validate_tckn"]


def validate_tckn(value):
    s = value.replace(" ", "")
    if not s.isdigit() or len(s) != 11:
        return {"valid": False, "reason": "must be 11 digits"}
    d = [int(c) for c in s]
    if d[0] == 0:
        return {"valid": False, "reason": "cannot start with 0"}
    tenth = ((d[0] + d[2] + d[4] + d[6] + d[8]) * 7 - (d[1] + d[3] + d[5] + d[7])) % 10
    if d[9] != tenth:
        return {"valid": False, "reason": "10th digit does not match", "expected_digit": tenth}
    eleventh = sum(d[:10]) % 10
    if d[10] != eleventh:
        return {"valid": False, "reason": "11th digit does not match", "expected_digit": eleventh}
    return {"valid": True, "reason": None}
