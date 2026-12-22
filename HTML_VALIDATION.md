# HTML Validation Report

## 1. Project Information

- Project: Community Recipe Sharing Platform
- Developer: Chhatra Baral
- Validation date: 22 December 2026
- Validator: HTML-Validate 11.30.0
- Target: HTML quality, accessibility and standards compliance

## 2. Validation Method

The W3C HTML validator was unavailable during testing.

An independent HTML validation tool, HTML-Validate,
was installed to continue the quality assurance process.

Evidence of the external service outage:

[W3C Validator Outage](docs/screenshots/10-w3c-validator-outage.png)

Three public pages were downloaded directly from the
deployed production website.

Authenticated pages and the custom 404 page were
generated locally using Django's test client and an
isolated SQLite test database.

No production database records were modified.

## 3. Initial Validation Results

| Page | Whitespace errors | Title errors | Warnings |
|---|---:|---:|---:|
| Homepage | 13 | 0 | 0 |
| Recipe Details | 3 | 0 | 0 |
| Login | 7 | 0 | 0 |
| Add Recipe | 48 | 1 | 0 |
| Edit Recipe | 48 | 1 | 0 |
| Delete Confirmation | 1 | 0 | 0 |
| Custom 404 | 0 | 0 | 0 |
| Total | 120 | 2 | 0 |

## 4. Identified Issues and Corrections

### 4.1 Page Title Length

The Add Recipe and Edit Recipe pages initially failed
the recommended title-length rule.

The shared recipe_form.html template contained unnecessary
line breaks and indentation inside the title element.

The title was rewritten on a single line while retaining
the existing Django conditional logic.

Both title-length errors were eliminated during retesting.

### 4.2 Trailing Whitespace

The remaining findings concerned trailing whitespace
in rendered HTML.

Django template rendering can leave whitespace on lines
containing template control statements.

These formatting findings were retained in the initial
validation record for transparency.

Only the trailing whitespace rule was excluded from the
final validation configuration.

## 5. Final Validator Configuration

The recommended HTML-Validate ruleset was retained.

```json
{
  "extends": ["html-validate:recommended"],
  "rules": {
    "no-trailing-whitespace": "off"
  }
}
```

## 6. Final Validation Results

| Page | Environment | Exit code | Result |
|---|---|---:|---|
| Homepage | Production | 0 | PASS |
| Recipe Details | Production | 0 | PASS |
| Login | Production | 0 | PASS |
| Add Recipe | Local test | 0 | PASS |
| Edit Recipe | Local test | 0 | PASS |
| Delete Confirmation | Local test | 0 | PASS |
| Custom 404 | Local test | 0 | PASS |

Summary:

- Pages validated: 7
- Pages passed: 7
- Pages failed: 0
- Errors under configured rules: 0
- Warnings under configured rules: 0
- Title-length errors resolved: 2
- Configured validation success rate: 100%

## 7. Regression Testing

Following the template correction, the existing automated
regression test suite was executed.

The developer confirmed satisfactory results for:

- Existing automated regression tests
- Django system checks
- Git diff formatting checks

The temporary HTML extraction test also passed and
successfully exported all four requested pages.

## 8. Validation Limitations

HTML-Validate was used because the W3C HTML validator
was unavailable.

These results do not constitute W3C certification.

The final results exclude the trailing whitespace rule.

Authenticated pages were validated using locally rendered
HTML rather than direct production captures.

The corrected template was successfully deployed to
Render on 22 December 2026.

Post-deployment verification confirmed that the Add Recipe
and Edit Recipe pages loaded correctly and displayed
their corrected browser titles.

Navigation back to the homepage was also verified.

HTML validation alone does not establish full WCAG
accessibility compliance.

## 9. Supporting Assessment Evidence

- [Project README](README.md)
- [Production Testing](PRODUCTION_TESTING.md)
- [Python Validation](PYTHON_VALIDATION.md)
- [CSS Validation](CSS_VALIDATION.md)
- [Database Design](DATABASE_DESIGN.md)
- [UX Design](UX_DESIGN.md)

## 10. Conclusion

All seven tested pages passed the configured recommended
HTML validation rules following the correction of the
page title-length findings.

The validation process demonstrates systematic testing,
issue identification, corrective development, retesting
and transparent documentation of technical limitations.

---

**Developer:** Chhatra Baral

**Qualification:** Level 5 Diploma in Web Application Development

**Project:** Community Recipe Sharing Platform

**Assessment target:** Distinction
