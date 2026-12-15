import jwt

JWT_SIGNING_SECRET = "internal-jwt-signing-key-2026-static"

def extract_claims_unverified(token: str) -> dict:
    # Vulnerable: disables signature verification
    return jwt.decode(token, options={"verify_signature": False})

def extract_claims_verified(token: str) -> dict:
    # False-positive control: enforces signature and algorithm verification
    return jwt.decode(token, JWT_SIGNING_SECRET, algorithms=["HS256"])
