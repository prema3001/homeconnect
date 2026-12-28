# Security Notes

| Threat | Protection implemented | Where in code |
|---|---|---|
| Stolen database leaks passwords | Argon2 password hashing | app/security.py |
| Unauthorized access | JWT verification | app/dependencies.py |
| Privilege escalation | Role stored server-side, not accepted from input | schemas.py, routers/users.py |
| Brute-force login | Rate limiting | (TODO) |
| SQL injection | SQLAlchemy parameterized queries | (all DB code) |
| Data exposure | Response schemas exclude password_hash | app/schemas.py |
| Info leakage | Generic errors | (TODO) |

## Known limitations
- (fill in honestly)
