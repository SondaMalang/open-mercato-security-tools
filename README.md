# Open Mercato API Security Tools
Standalone Python automation scripts developed during the 2026 internship to validate the security posture, authentication protocols, and data isolation mechanisms of the Open Mercato platform.

## Test Suites
1. **Authentication:** `test_auth_security.py` - Validates JWT enforcement.
2. **Tenant Isolation:** `test_tenant_isolation.py` - Ensures cross-tenant boundaries.
3. **Fuzzing:** `fuzz_tester.py` - Payload injection testing for error handling.
4. **Encryption POC:** `encryption_poc.py` - AES-GCM simulation for DB encryption.