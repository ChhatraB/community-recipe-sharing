
# Security Audit and Production Verification

## Community Recipe Sharing Platform

**Developer:** Chhatra Baral
**Qualification:** Level 5 Diploma in Web Application Development
**Project:** Backend Development Milestone Project
**Audit Date:** 22 December 2026
**Environment:** Render production deployment and local Django development

**Live Website:** https://community-recipe-sharing.onrender.com/

**Repository:** https://github.com/ChhatraB/community-recipe-sharing

---

## 1. Purpose of the Security Audit

This security audit evaluates the implementation and effectiveness of security controls within the Community Recipe Sharing Platform.

The audit focuses on:

- Protection of sensitive configuration and credentials.
- Secure development and deployment practices.
- Authentication and author-based authorisation.
- Protection against unauthorised data modification.
- HTTPS enforcement and production security headers.
- Cross-site request forgery protection.
- Session cookie security.
- Repository security and version control.
- Credential rotation and post-rotation verification.

The objective is to demonstrate responsible backend development and provide documented evidence of security-conscious implementation.

---

## 2. Environment Variable Management

Sensitive configuration is managed through environment variables rather than hardcoded production credentials.

The application uses environment variables to configure:

| Configuration | Purpose |
|---|---|
| SECRET_KEY | Django cryptographic signing and security |
| DATABASE_URL | Production PostgreSQL database connection |
| DEBUG | Development and production debugging behaviour |
| ALLOWED_HOSTS | Restriction of permitted hostnames |
| SECURE_SSL_REDIRECT | HTTPS redirection configuration |
| SECURE_HSTS_SECONDS | HTTP Strict Transport Security duration |

Local environment variables are loaded using python-dotenv.

Production environment variables are managed through the Render hosting dashboard.

Production credential values are intentionally excluded from this documentation.

---

## 3. Git Repository Security

### 3.1 Sensitive File Exclusions

The project's `.gitignore` excludes sensitive and environment-specific files, including:

- `.env`
- `.env.*`
- `.venv/`
- `venv/`
- `env/`
- `db.sqlite3`
- `db.sqlite3-journal`
- Python cache files
- Local editor configuration
- Generated static files
- Log files

These exclusions reduce the risk of accidentally committing sensitive configuration, local database content and unnecessary development files.

### 3.2 Repository Verification

The following checks were performed on 22 December 2026.

| Check | Result |
|---|---|
| Inspect tracked files for sensitive filenames | Pass |
| Verify environment file exclusion | Pass |
| Verify SQLite database exclusion | Pass |
| Verify virtual environment exclusion | Pass |
| Search available Git history for selected sensitive filenames | Pass |
| Search Python and selected configuration files for credential-related keywords | Reviewed |
| Inspect relevant settings and test configuration | Reviewed |

No matching sensitive files were identified by the targeted tracked-file and filename-history checks.

Credential-related keyword searches identified legitimate references within application configuration and automated testing files.

The production secret key is obtained from an environment variable.

Test credentials are synthetic values used within the automated testing environment.

### 3.3 Verification Commands

The following commands supported the repository review:

```powershell
git status
git ls-files
git check-ignore -v .env db.sqlite3 .venv/
git log --all --oneline -- .env db.sqlite3
```

Additional targeted filename and keyword searches were performed against tracked files and available Git history.

### 3.4 Scope and Limitations

These checks represent a targeted repository security review.

They do not constitute a comprehensive secret scan of every historical commit, Git object, file type or external repository copy.

A dedicated automated secret-scanning tool would provide additional assurance.

---

## 4. Production Security Configuration

The production application is deployed through Render using Django, Gunicorn and PostgreSQL.

The following configuration was reviewed:

| Security Setting | Production Configuration |
|---|---|
| DEBUG | False |
| ALLOWED_HOSTS | Restricted to the production hostname |
| SECRET_KEY | Environment variable |
| DATABASE_URL | Environment variable |
| SECURE_SSL_REDIRECT | True |
| SESSION_COOKIE_SECURE | True |
| CSRF_COOKIE_SECURE | True |
| SECURE_HSTS_SECONDS | 3600 |

The application separates development and production security behaviour.

The following Django settings enable secure cookies when debugging is disabled:

```python
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG
```

This allows local development while enforcing secure cookie transmission in production.

Production cookie behaviour was independently checked through HTTP response headers and browser Developer Tools.

---

## 5. HTTPS and Transport Security

### 5.1 HTTPS Availability

The following command was executed against the production website:

```powershell
curl.exe -I https://community-recipe-sharing.onrender.com/
```

**Test Date:** 22 December 2026
**Test Time:** 22:21 UTC

**Actual Result:**

```text
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
```

**Result:** PASS

The production application responded successfully through HTTPS.

### 5.2 HTTP to HTTPS Redirection

The following command was executed:

```powershell
curl.exe -I http://community-recipe-sharing.onrender.com/
```

**Test Date:** 22 December 2026
**Test Time:** 22:25 UTC

**Actual Result:**

```text
HTTP/1.1 301 Moved Permanently
Location: https://community-recipe-sharing.onrender.com/
```

**Result:** PASS

Requests using an insecure HTTP address were redirected to the secure HTTPS production address.

The observed behaviour confirms HTTPS enforcement at the deployed service level.

---

## 6. Production Security Headers

The production homepage response was inspected using curl.

| Security Header | Observed Value | Result |
|---|---|---|
| Strict-Transport-Security | max-age=3600 | Pass |
| X-Content-Type-Options | nosniff | Pass |
| X-Frame-Options | DENY | Pass |
| Referrer-Policy | same-origin | Pass |
| Cross-Origin-Opener-Policy | same-origin | Pass |

### 6.1 Security Rationale

**Strict-Transport-Security**

Instructs compatible browsers to use HTTPS for subsequent requests during the configured period.

**X-Content-Type-Options**

Reduces risks associated with browsers interpreting content as an unintended MIME type.

**X-Frame-Options**

Prevents the application from being embedded within frames, reducing clickjacking risks.

**Referrer-Policy**

Restricts referrer information when navigating to another origin.

**Cross-Origin-Opener-Policy**

Provides additional isolation between browsing contexts from different origins.

The presence of these headers demonstrates appropriate deployment security controls within the tested scope.

---

## 7. Cross-Site Request Forgery Protection

Django's CSRF protection is used to protect state-changing form submissions.

Relevant application operations include:

- User login.
- User logout.
- Recipe creation.
- Recipe editing.
- Recipe deletion.

### 7.1 Production CSRF Cookie Verification

The production login page response was inspected on 22 December 2026 at 22:28 UTC.

The cookie value was redacted before recording the result.

```text
HTTP/1.1 200 OK

Set-Cookie: csrftoken=[REDACTED];
Path=/;
SameSite=Lax;
Secure
```

| Verification | Result |
|---|---|
| Login page available | Pass |
| CSRF cookie issued | Pass |
| Secure attribute present | Pass |
| SameSite=Lax present | Pass |
| Cookie path configured | Pass |

### 7.2 Login Page Cache Protection

The production login page returned the following cache-control configuration:

```text
Cache-Control: max-age=0, no-cache, no-store,
must-revalidate, private
```

**Result:** PASS

This configuration reduces the risk of sensitive login page responses being retained in inappropriate caches.

Cookie attribute verification supports the security review but does not replace functional testing of CSRF enforcement.

---

## 8. Session Cookie Security

Authenticated session cookie attributes were inspected using Microsoft Edge Developer Tools.

### 8.1 Testing Method

1. Open the production website.
2. Authenticate using the demonstration recipe account.
3. Open browser Developer Tools.
4. Navigate to Application and Cookies.
5. Inspect the session cookie attributes.
6. Record only the security attributes.

### 8.2 Results

| Session Cookie Attribute | Observed Result | Status |
|---|---|---|
| HttpOnly | Enabled | Pass |
| Secure | Enabled | Pass |
| SameSite | Lax | Pass |

### 8.3 Security Rationale

The HttpOnly attribute restricts JavaScript access to the session cookie.

The Secure attribute restricts cookie transmission to HTTPS connections.

The SameSite attribute helps reduce cross-site request risks.

Actual authentication cookie values are excluded from the assessment documentation.

---

## 9. Authentication and Authorisation

The application uses Django's built-in authentication framework.

Security controls include:

- Authentication requirements for recipe creation.
- Author-based restrictions for recipe editing.
- Author-based restrictions for recipe deletion.
- Conditional display of author-specific controls.
- Server-side authorisation checks.
- Login redirection for unauthenticated users.
- Confirmation before recipe deletion.

Authorisation is enforced by backend logic rather than relying solely on the visibility of frontend controls.

Unauthorised users must not be able to modify another user's recipe by manually entering an edit or delete URL.

These behaviours are supported by automated regression testing and documented production testing.

See:

- [Production Testing](PRODUCTION_TESTING.md)
- [Automated Test Results](automated-test-results.txt)
- [Final Regression Test Results](final-regression-test-results.txt)
- [Security Regression Test Results](security-regression-test-results.txt)

---

## 10. Database Security and Integrity

The application uses a relational database architecture.

SQLite is used for local development, while PostgreSQL is used in production.

Database security and integrity controls include:

- Environment-based production database configuration.
- Django ORM for database interactions.
- Foreign key relationships.
- Server-side form validation.
- Author-based data modification restrictions.
- Protected category relationships.
- Separation of development and production databases.

Django ORM reduces exposure to common SQL injection risks when its standard query interfaces are used appropriately.

The database structure and relationships are documented separately.

See [Database Design and ERD](DATABASE_DESIGN.md).

---

## 11. Credential Rotation and Incident Response

During the security review, a potential exposure of production configuration information was identified.

The following corrective actions were confirmed by the developer on 22 December 2026:

| Corrective Action | Status |
|---|---|
| Generate and replace Django SECRET_KEY | Developer confirmed |
| Replace PostgreSQL password | Developer confirmed |
| Update production DATABASE_URL | Developer confirmed |
| Invalidate previous PostgreSQL credentials | Developer confirmed |

Production credentials are not reproduced in this document.

The credential replacement and invalidation actions are based on developer confirmation rather than independent inspection of the database provider's credential records.

Following the reported credential rotation, production functionality was checked to confirm continued application availability.

### 11.1 Post-Rotation Functional Verification

| Test ID | Test Scenario | Result |
|---|---|---|
| SR01 | Production homepage loads | Pass |
| SR02 | Existing Fresh Fruit Salad recipe remains available | Pass |
| SR03 | Recipe ingredients and instructions display | Pass |
| SR04 | Demonstration account authentication works | Pass |
| SR05 | Add New Recipe form opens | Pass |
| SR06 | User logout works | Pass |

**Total checks:** 6
**Passed:** 6
**Failed:** 0

These checks were completed manually by the developer.

The results demonstrate continued application functionality following the reported credential changes.

### 11.2 Lessons Learned

Sensitive configuration and authentication information must never be included in public screenshots, source code, repository commits or assessment submissions.

If credentials are potentially exposed, hiding their values afterwards is insufficient.

Appropriate corrective action includes credential replacement, invalidation of previous credentials and verification of continued application functionality.

Future security evidence will contain redacted values or security attributes only.

---

## 12. Automated Security and Regression Testing

The application includes automated tests covering:

- Database models.
- Recipe page functionality.
- CRUD operations.
- Authentication.
- Authorisation and security.
- Form validation.

The latest full automated regression test run on 22 December 2026 produced:

```text
Found 33 test(s).
System check identified no issues (0 silenced).

Ran 33 tests in 17.924s

OK
```

| Test Summary | Result |
|---|---|
| Total automated tests | 33 |
| Passed | 33 |
| Failed | 0 |
| Success rate | 100% |

This regression run preceded the evening production security verification.

The 100% success rate applies to the executed automated test suite and does not represent complete code coverage or a guarantee that every security vulnerability has been eliminated.

---

## 13. Final Security Verification Summary

| Security Area | Outcome |
|---|---|
| Sensitive file exclusions | Verified |
| Environment-based credentials | Verified |
| Targeted Git history review | Completed |
| Production DEBUG disabled | Verified |
| Restricted production hostname | Reviewed |
| HTTPS availability | Pass |
| HTTP to HTTPS redirection | Pass |
| Production security headers | Pass |
| CSRF cookie security attributes | Pass |
| Session cookie security attributes | Pass |
| Authentication and authorisation | Tested |
| Credential replacement | Developer confirmed |
| Previous database credential invalidation | Developer confirmed |
| Post-rotation functionality | 6/6 passed |
| Latest automated regression suite | 33/33 passed |

No failures were observed in the recorded production security header, cookie attribute and post-rotation functionality checks.

---

## 14. Security Limitations and Future Improvements

Although the application demonstrates appropriate security controls within the tested scope, security remains an ongoing responsibility.

Recommended future improvements include:

1. Automated dependency vulnerability scanning.
2. Dedicated repository secret scanning.
3. Automated security checks within a CI/CD pipeline.
4. A reviewed Content Security Policy.
5. Login rate limiting and brute-force protection.
6. Multi-factor authentication where appropriate.
7. Regular credential management reviews.
8. Database backup and recovery testing.
9. Production monitoring and security alerting.
10. Review of HSTS duration after confirming long-term HTTPS deployment.
11. Independent penetration testing before wider commercial use.

The current HSTS duration is 3600 seconds.

A longer duration may be appropriate following further deployment review.

HSTS subdomain enforcement and preload configuration require separate consideration of domain ownership, hosting arrangements and HTTPS availability.

This audit does not claim comprehensive penetration testing, complete vulnerability elimination or production certification.

---

## 15. Assessment Relevance

This security audit supports evidence of:

- Secure backend application development.
- Responsible management of sensitive information.
- Appropriate use of environment variables.
- Separation of development and production configuration.
- Authentication and authorisation.
- Database integrity and secure configuration.
- Testing and documented verification.
- Professional deployment practices.
- Critical evaluation and reflective development.

The evidence contributes towards the relevant Pass, Merit and Distinction assessment requirements.

Final grading remains subject to the qualification specification and assessor evaluation.

---

## 16. Supporting Documentation

- [Main Project README](README.md)
- [Production Testing](PRODUCTION_TESTING.md)
- [Database Design and ERD](DATABASE_DESIGN.md)
- [UX Design Documentation](UX_DESIGN.md)
- [HTML Validation](HTML_VALIDATION.md)
- [CSS Validation](CSS_VALIDATION.md)
- [Python Validation](PYTHON_VALIDATION.md)
- [Automated Test Results](automated-test-results.txt)
- [Final Regression Test Results](final-regression-test-results.txt)
- [Security Regression Test Results](security-regression-test-results.txt)

---

## 17. Conclusion

The Community Recipe Sharing Platform demonstrates security-conscious backend development through environment-based configuration, relational database management, authentication, authorisation and secure production deployment.

Production verification confirmed HTTPS availability, secure redirection, appropriate security headers and secure cookie attributes.

Following reported credential replacement, all six manual production functionality checks passed.

The latest automated regression suite also passed all 33 tests.

The documented results provide evidence of responsible development, testing, incident response and critical evaluation within the defined audit scope.

Security controls should continue to be reviewed throughout the application's operational lifecycle.

---

**Developer:** Chhatra Baral

**Project:** Community Recipe Sharing Platform

**Qualification:** Level 5 Diploma in Web Application Development

**Last Updated:** 22 December 2026
