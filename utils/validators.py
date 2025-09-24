
def parse_bool(s: str | None) -> bool | None:
    if s is None:
        return None
    s = s.strip().lower()
    if s in ("1", "true", "t", "yes", "y", "on"):
        return True
    if s in ("0", "false", "f", "no", "n", "off"):
        return False
    raise ValueError(f"Invalid boolean: {s}")
