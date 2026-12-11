<!-- Copied from the handbook by scripts/sync_references.py. Edit the handbook, not this file. -->
# Part 6 · Security and privacy: built in, not bolted on

*Security is a property of every block, not a final step. This part gives the threats that matter, the defaults that stop most of them, how to think about threats in your design, and the privacy and compliance basics.*

**Prince's note.** In December 2021, a flaw in Log4j, a logging library inside a huge share of the world's Java software, let attackers run code by getting a single crafted string logged (Log4Shell, CVE-2021-44228). Teams that knew what libraries they shipped patched in hours; others spent weeks finding out. Equifax's 2017 breach came through a known framework flaw left unpatched for about two months *(US GAO, 2018)*. **Most breaches use known weaknesses. Basic hygiene, done every time, stops most attacks.**

## Terms used in this part

| Term | Plain words | Why it matters |
|---|---|---|
| **Threat model** | A structured look at what could go wrong: what you're protecting, from whom, and how | Find design flaws before coding |
| **STRIDE** | A checklist of threat types: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege | Makes threat modelling systematic |
| **Attack surface** | Every way in: endpoints, forms, uploads, dependencies, admin tools | Smaller is safer |
| **Least privilege** | Every person, service and key gets only the access its job needs | Limits the damage of any mistake |
| **Defence in depth** | Several independent layers of protection | One failure isn't a breach |
| **Injection** | Untrusted input interpreted as code or commands (SQL, shell, HTML) | Classic, still common |
| **XSS / CSRF / SSRF** | Running attacker script in a user's browser / tricking a browser into sending a request / tricking your server into calling an internal address | Standard web attacks; frameworks block most if used correctly |
| **Secret** | A password, API key, token or private key | Never in code or logs |
| **SCA / SAST / DAST** | Scanning dependencies for known flaws / scanning your code / testing the running app | Automated checks in CI |
| **SBOM** | Software bill of materials: everything your software contains | Answer "are we affected?" in minutes |
| **SLSA** | A framework of levels for build and supply-chain integrity | Proves what you ship is what you built |
| **ASVS** | OWASP's Application Security Verification Standard: a checklist at three levels | A concrete definition of "secure enough" |
| **Encryption in transit / at rest** | Protecting data on the network (TLS) / on disk | Baseline expectation |
| **Personal data (PII)** | Information about an identifiable person | Laws apply: GDPR, DPDP, CCPA and others |
| **Data minimisation** | Collecting only what you need | What you don't hold can't leak |

---

## The 10 most common web application risks *(OWASP Top 10, 2025)*
1. **Broken access control**: users reaching data or actions they shouldn't.
2. **Security misconfiguration**: default passwords, open buckets, debug mode in production.
3. **Software supply chain failures**: vulnerable or malicious dependencies and build tools.
4. **Cryptographic failures**: weak or missing encryption, bad key handling.
5. **Injection**: SQL, command, template injection; XSS.
6. **Insecure design**: missing controls in the design itself.
7. **Authentication failures**: weak login, session and recovery flows.
8. **Software or data integrity failures**: unsigned updates, unsafe deserialisation.
9. **Security logging and alerting failures**: attacks nobody notices.
10. **Mishandling of exceptional conditions**: errors that fail open or leak details.

## The defaults that stop most attacks

| Area | Do this |
|---|---|
| **Access control** | Deny by default. Check permission on the server for every object on every request. Write tests that user A can't read or change user B's data. Use non-guessable IDs, but never rely on them alone |
| **Input and output** | Validate input against a schema at the boundary. Use parameterised queries / the ORM (never build SQL with string concatenation). Let the template engine escape output. Never pass user input to a shell, `eval` or deserialiser |
| **Authentication** | Use a proven library or provider (Part 3, Block 4). Argon2id for passwords. MFA available, required for admins. Rate-limit login and password reset. Generic error messages ("email or password incorrect") |
| **Sessions** | Secure, HttpOnly, SameSite cookies; rotate the session id on login; expire idle sessions; revoke on password change |
| **Secrets** | In a secret manager or environment variables; never in git, images or logs. A pre-commit and CI secret scanner (gitleaks, trufflehog). Rotate on any suspicion and on staff departures |
| **Transport** | HTTPS everywhere (HSTS); TLS 1.2+; internal traffic encrypted at size L+ |
| **Headers** | Content-Security-Policy, X-Content-Type-Options, frame protections (Referrer-Policy, etc.) |
| **Dependencies** | Lockfiles; automated alerts and update PRs; critical fixes within days; remove unused packages; pin CI actions by hash |
| **Configuration** | No default credentials; debug off in production; storage buckets private by default; least-privilege IAM roles per service |
| **Uploads** | Check type by content, not extension; limit size; store outside the web root (object storage); scan if others download them |
| **Server-side requests** | If your server fetches URLs users give, block internal addresses and cloud metadata endpoints (SSRF) |
| **Rate limiting** | On login, sign-up, password reset, expensive endpoints, and per API key |
| **Errors** | Users see a generic message and a reference id; details go to logs. Fail closed: on an error, deny |
| **Logging** | Log security events (logins, permission denials, admin actions) without secrets or unnecessary personal data; alert on unusual patterns |
| **Admin tools** | Behind SSO + MFA, separate from the public app where possible, every action audited |

## Threat modelling: 1 hour that saves months
For every new system and every significant feature *(Adam Shostack's four questions)*:
1. **What are we building?** Draw the data flow: users, components, stores, external systems, trust boundaries.
2. **What can go wrong?** Walk each flow with STRIDE.
3. **What are we going to do about it?** A control per credible threat, or an accepted risk with an owner.
4. **Did we do a good job?** Review after building; test the controls.

Focus first on: anywhere money moves, personal data is stored, permissions are decided, or external input is parsed.

## Supply chain
- Know what you ship: generate an SBOM at build time (Syft, CycloneDX tools) at size L+.
- Build in CI from a clean environment; sign artefacts and container images (Sigstore/cosign); deploy only signed artefacts *(SLSA)*.
- Review new dependencies: maintenance activity, popularity, licence, install scripts. Beware typo-squatted package names.
- Protect your source: MFA for everyone with repo access; branch protection; least-privilege CI tokens.

## Security testing in the pipeline
| Check | When | Examples |
|---|---|---|
| Secret scanning | Pre-commit and CI | gitleaks, trufflehog, GitHub secret scanning |
| Dependency scanning (SCA) | Every build + daily | Dependabot, Renovate, osv-scanner, Snyk |
| Static analysis (SAST) | Every PR | Semgrep, CodeQL |
| Container/image scanning | Every image build | Trivy, Grype |
| Dynamic testing (DAST) | Against staging, regularly | OWASP ZAP |
| Penetration test | Before big launches; yearly at L+ | External specialists |

Use **OWASP ASVS** as the checklist: Level 1 for most apps, Level 2 for apps handling sensitive data, Level 3 for the most critical.

## Privacy
- **Collect only what you need**, and say why in plain language.
- **Know where every copy lives** (a data map): databases, backups, logs, analytics, third-party services.
- **Retention:** delete on a schedule; support user deletion and export requests where law requires.
- **Third parties:** a data processing agreement with every vendor that touches personal data.
- **Laws to check where your users are:**
  - GDPR (EU/UK): lawful basis, rights to access/delete/export, breach notice within 72 hours to the authority;
  - India's DPDP Act (2023);
  - US state laws such as CCPA/CPRA (California);
  - sector rules: health (HIPAA in the US), payments (PCI DSS), children's data (COPPA in the US), finance regulators.
- **Privacy by design:** pseudonymise analytics; mask personal data in non-production environments; encrypt sensitive fields.

## Compliance at enterprise size (XL)
Enterprise buyers often ask for **SOC 2** (US) or **ISO/IEC 27001** (international). They require written policies, access reviews, change management, vendor management, incident response, and evidence that you follow them. Build the habits early (reviews, IaC, audit logs, least privilege) and the audit is mostly collecting evidence you already have.

## The size dial for security
| S | M | L | XL |
|---|---|---|---|
| HTTPS, no secrets in git, updates on, proven auth library, permission checks, backups | + MFA, dependency alerts, secret scanner, security headers, rate limits, threat model for risky features | + SAST/DAST in CI, SBOM, signed builds, central logging of security events, yearly pen test, ASVS L2 | + SOC 2 / ISO 27001, security team, bug bounty, red team, formal vendor and access reviews |

## Costly mistakes
1. Permission checks only in the UI.
2. Secrets committed to git (they stay in history even after deletion: rotate them).
3. Rolling your own crypto or login.
4. Unpatched dependencies.
5. Logs full of tokens and personal data.
6. Public storage buckets.
7. Production data copied to laptops and test environments.

Sources: OWASP Top 10 (2025), OWASP ASVS, OWASP Cheat Sheet Series; NIST SP 800-63B; Shostack, *Threat Modeling: Designing for Security* (2014); SLSA (slsa.dev); US GAO, Equifax data breach report (2018); CISA guidance on Log4Shell (2021); GDPR; India DPDP Act 2023.
