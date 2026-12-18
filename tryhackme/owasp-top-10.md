# TryHackMe: OWASP Top 10 (2021) Notes

My study notes on the OWASP Top 10, with what each risk looks like and how to defend against it.

| # | Category | What it is | Example | Fix |
|---|---|---|---|---|
| A01 | Broken Access Control | Users can act outside their permissions | Changing `/account?id=1001` to `1002` shows another user's data (IDOR) | Enforce authorization server-side on every request; deny by default |
| A02 | Cryptographic Failures | Sensitive data exposed due to weak or missing crypto | Passwords stored as MD5; site served over HTTP | TLS everywhere; hash passwords with bcrypt/argon2; don't roll your own crypto |
| A03 | Injection | Untrusted input interpreted as code or queries | `' OR 1=1--` in a login form (SQLi); `; whoami` in a ping field (command injection) | Parameterized queries; input validation; avoid shell calls |
| A04 | Insecure Design | Flaws in the logic itself, not the code | Password reset with guessable security questions; no rate limit on OTP | Threat modeling; secure design patterns; rate limiting |
| A05 | Security Misconfiguration | Insecure defaults or settings | Debug mode on in production; default admin credentials; verbose errors | Hardened configs; remove defaults; least functionality |
| A06 | Vulnerable and Outdated Components | Using libraries/software with known CVEs | Old WordPress plugin with a public exploit | Inventory dependencies; patch regularly; watch advisories |
| A07 | Identification and Authentication Failures | Weak login/session handling | No brute-force protection; session ID in the URL | MFA; lockout/rate limits; secure session cookies |
| A08 | Software and Data Integrity Failures | Trusting code or data without verifying it | Loading a JS library from a CDN without SRI; insecure deserialization | Signatures; Subresource Integrity; don't deserialize untrusted data |
| A09 | Security Logging and Monitoring Failures | Attacks go unnoticed | No logs of failed logins | Log auth events; alerting; keep logs safe from tampering |
| A10 | Server-Side Request Forgery (SSRF) | Server fetches a URL the attacker controls | `?url=http://169.254.169.254/` reads cloud metadata | Allow-list destinations; block internal ranges |

---

## Hands-on notes from the room

### Command injection (A03)
A page runs a system command with user input. Testing:

```
; whoami
$(id)
| cat /etc/passwd
```
If the output appears on the page, the input reaches a shell unfiltered.

### IDOR (A01)
After logging in, the URL contains a note ID. Changing the number shows other users' notes, so the server checks *authentication* (logged in?) but not *authorization* (is this yours?).

### Default credentials (A05)
Admin panels found during recon are worth testing with vendor defaults (`admin:admin`, etc.) before anything else.

### Outdated components (A06)
Identify version from page source or headers → search Exploit-DB for that version → read the exploit before running it.

---

## Takeaways
- Most web bugs come down to **trusting the client**.
- Access control and injection are the two categories that show up in almost every CTF web challenge.
- As a web developer, the "Fix" column is the part to bake into every project.
