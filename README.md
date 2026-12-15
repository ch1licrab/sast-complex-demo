# Multi-Tier SAST Evaluation Application

A layered Python/Flask service designed to evaluate inter-procedural taint tracking, context sensitivity, and false-positive filtering in Static Application Security Testing (SAST) tools.

## Architecture
- `app/api/`: HTTP route handlers receiving untrusted request inputs.
- `app/services/`: Business logic layer propagating data across module boundaries.
- `app/repositories/`: Data persistence layer containing both vulnerable sinks and parameterized controls.
- `app/utils/`: Validation, encoding, and parser utilities.

## Tested Security Categories
1. **Multi-Hop Injection & Taint Propagation:** Untrusted inputs traverse route handlers, service classes, and utility wrappers before reaching SQL, OS command, and template sinks.
2. **Server-Side Request & Parser Flaws:** Unvalidated outbound HTTP requests (SSRF) and unsafe XML/YAML parsing configurations.
3. **Cryptographic & Token Weaknesses:** Hardcoded signing secrets, unverified JWT signature decoding, and weak hashing primitives.
