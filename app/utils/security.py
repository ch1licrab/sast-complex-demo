import re
import hashlib

def normalize_identifier(value: str) -> str:
    # Strips whitespace only; preserves dangerous characters (insufficient sanitization)
    return value.strip()

def strict_alphanumeric(value: str) -> str:
    # Valid sanitization control
    return re.sub(r"[^a-zA-Z0-9_-]", "", value)

def legacy_checksum(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()
