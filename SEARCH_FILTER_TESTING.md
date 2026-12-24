
# Search and Filtering — Implementation and Testing

## 1. Project Information

| Item | Details |
|---|---|
| Project | Community Recipe Sharing Platform |
| Developer | Chhatra Baral |
| Qualification | Level 5 Diploma in Web Application Development |
| Milestone | Project 3 — Backend Development |
| Implementation date | 23 December 2026 |
| Validation date | 24 December 2026 |
| Environment | Local Django development environment |
| Framework | Django 5.2.20 |

## 2. Purpose and Objectives

The search and filtering functionality improves recipe discovery by
allowing users to locate relevant records without manually browsing
the entire recipe collection.

The objectives are to:

- Improve the efficiency of recipe discovery.
- Allow users to search by recipe title, description and ingredients.
- Support filtering by recipe category.
- Allow search and category filtering to work together.
- Provide immediate and meaningful results feedback.
- Support keyboard navigation and responsive layouts.
- Handle invalid input and empty search results gracefully.

This enhancement strengthens the application's ability to locate
and display records from a relational database.

## 3. User Stories

| ID | User story |
|---|---|
| US11 | As a visitor, I want to search for recipes by name so that I can locate a specific dish. |
| US12 | As a visitor, I want to search by ingredients so that I can find recipes using available ingredients. |
| US13 | As a visitor, I want to filter recipes by category so that I can discover relevant meals. |
| US14 | As a visitor, I want to combine search and category filtering so that I can narrow my results. |
| US15 | As a visitor, I want clear feedback when no recipes match so that I can recover easily. |
| US16 | As a keyboard or mobile user, I want accessible search controls so that I can use the discovery functionality independently. |

## 4. Technical Implementation

### 4.1 Backend Query Logic

The homepage view uses the Django Object Relational Mapper (ORM)
to retrieve and filter recipe records.

Django Q objects support case-insensitive searching across:

- Recipe title.
- Recipe description.
- Recipe ingredients.

The search term is processed using the icontains lookup.

Leading and trailing whitespace is removed before filtering.

Category filtering is applied using the selected category's
primary key.

Category identifiers are checked against existing categories before
the filter is applied. Invalid category identifiers are ignored
and the selected category is reset.

Search and category filtering can be combined within the same
database query.

The select_related method retrieves associated category and author
information efficiently, reducing unnecessary related-object queries.

### 4.2 Frontend Implementation

The homepage includes:

- A labelled recipe search input.
- A labelled category dropdown.
- A Search recipes button.
- A Clear filters link.
- A dynamic result count.
- A dedicated no-results message.
- A recovery link for unsuccessful searches.

The search form uses the HTTP GET method.

Search parameters are represented in the URL, allowing filtered
results to be revisited and bookmarked.

The submitted search term and selected category are retained
when the results page is rendered.

### 4.3 Responsive Design and Accessibility

The interface uses custom CSS and responsive media queries.

On wider screens, the search input and category dropdown are
displayed alongside each other.

On smaller screens, the controls are arranged vertically.

Accessibility considerations include:

- Explicit form labels.
- A labelled search landmark.
- Visible keyboard focus indicators.
- Logical keyboard navigation.
- Meaningful button and link text.
- Readable result counts.
- Clear recovery instructions.
- Responsive controls suitable for smaller screens.

The functionality operates without requiring client-side JavaScript.

## 5. Implementation Files

| File | Responsibility |
|---|---|
| recipes/views.py | Database querying and filtering logic |
| recipes/templates/recipes/home.html | Search form, results and feedback |
| recipes/static/recipes/style.css | Responsive and accessible interface styling |
| recipes/tests.py | Automated search and filtering tests |

No database schema changes were required for this enhancement.

## 6. Manual Functional Testing

Testing was conducted on 23 December 2026 using Microsoft Edge
in the local development environment.

| ID | Test scenario | Expected outcome | Result |
|---|---|---|---|
| SF01 | Desktop interface | Search controls and results display correctly | PASS |
| SF02 | Search for momo | Matching recipe displayed | PASS |
| SF03 | Case-insensitive title search | Uppercase title matches lowercase search | PASS |
| SF04 | Unsuccessful search | Zero results and recovery instructions displayed | PASS |
| SF05 | Traditional Nepali Recipes category | Only recipes in the selected category displayed | PASS |
| SF06 | Search for momo within selected category | Correct matching recipe displayed | PASS |
| SF07 | Clear filters | Default recipe listing restored | PASS |
| SF08 | Search for salt | Recipes containing the search term displayed | PASS |
| SF09 | Mobile viewport at 375 x 812 pixels | Controls stack correctly and remain readable | PASS |
| SF10 | Keyboard navigation | Logical focus order and keyboard submission | PASS |

### Manual Testing Summary

- Total scenarios: 10
- Passed: 10
- Failed: 0

The mobile test used browser device emulation rather than a
physical mobile device.

Results were established through developer observations,
browser screenshots and manual interaction.

## 7. Dedicated Automated Testing

A dedicated RecipeSearchTests class was added to recipes/tests.py.

The tests use Django TestCase and isolated test data.

Two recipe categories and two recipes are created specifically
for the automated test scenarios.

| ID | Automated test | Result |
|---|---|---|
| AS01 | Unfiltered recipe listing | PASS |
| AS02 | Search by title | PASS |
| AS03 | Case-insensitive searching | PASS |
| AS04 | Search by ingredients | PASS |
| AS05 | Search by description | PASS |
| AS06 | Category filtering | PASS |
| AS07 | Combined search and category filtering | PASS |
| AS08 | No matching recipes | PASS |
| AS09 | Invalid category handling | PASS |
| AS10 | Search whitespace handling | PASS |
| AS11 | Retention of filter values in template context | PASS |
| AS12 | Empty search and category parameters | PASS |

### 7.1 Dedicated Test Execution

Command:

    python manage.py test recipes.tests.RecipeSearchTests

Recorded result on 23 December 2026:

    Found 12 test(s).
    Creating test database for alias 'default'...
    System check identified no issues (0 silenced).
    ............
    ----------------------------------------------------------------------
    Ran 12 tests in 0.435s

    OK
    Destroying test database for alias 'default'...

All 12 dedicated automated tests passed.

## 8. Full Regression Testing

Following the implementation of search and filtering,
the complete automated test suite was executed.

Command:

    python manage.py test

Recorded result on 23 December 2026:

    Found 48 test(s).
    Creating test database for alias 'default'...
    System check identified no issues (0 silenced).
    ................................................
    ----------------------------------------------------------------------
    Ran 48 tests in 13.789s

    OK
    Destroying test database for alias 'default'...

| Test area | Number of tests |
|---|---:|
| Database models | 5 |
| Page functionality | 4 |
| CRUD operations and success feedback | 7 |
| Authentication | 5 |
| Security and ownership | 7 |
| Form validation | 8 |
| Search and filtering | 12 |
| Total | 48 |

All 48 tests passed.

No regressions were identified within the automated test coverage.

## 9. Python Code Quality

Flake8 validation was performed using:

    python -m flake8 config recipes manage.py --exclude=migrations,__pycache__ --statistics --count

Three initial formatting violations were identified:

- E302: Insufficient blank lines between classes.
- W293: Whitespace on an empty line.
- W292: Missing newline at the end of the file.

These formatting issues were corrected.

The subsequent Flake8 result was:

    0

The Git whitespace check also completed without errors:

    git diff --check

Automatically generated migrations and Python cache directories
were excluded from the Flake8 validation scope.

## 10. HTML Validation

### 10.1 External Validator Availability

On 24 December 2026, the official W3C validator services
remained suspended following a reported infrastructure
security incident.

The previously recorded outage evidence is available in:

[W3C validator outage evidence](docs/screenshots/10-w3c-validator-outage.png)

An alternative HTML validation tool was used to avoid
delaying project verification.

### 10.2 Alternative Validation Tool

Tool: HTML-Validate

Version: 11.30.0

The recommended validation configuration was used with the
no-trailing-whitespace rule disabled.

This exception addresses whitespace introduced by Django
template rendering.

Actual rendered HTML was captured from the local Django
development server rather than validating unprocessed
Django templates.

### 10.3 Validation Results

| File | Scenario | Exit code | Result |
|---|---|---:|---|
| homepage.html | Default listing | 0 | PASS |
| search.html | Recipe search | 0 | PASS |
| category.html | Category filtering | 0 | PASS |
| combined.html | Combined search and filtering | 0 | PASS |
| no-results.html | Empty search results | 0 | PASS |

All five rendered HTML scenarios passed the configured
HTML-Validate checks.

These results do not constitute official W3C validation.

## 11. CSS Validation

Tool: Stylelint

Version: 18.2.0

The complete custom stylesheet was checked on
24 December 2026 using the following eight rules:

- block-no-empty
- color-no-invalid-hex
- declaration-block-no-duplicate-properties
- property-no-unknown
- selector-pseudo-class-no-unknown
- selector-pseudo-element-no-unknown
- unit-no-unknown
- at-rule-no-unknown

Validation result:

    Exit code: 0

The stylesheet passed all eight configured rules.

This is scoped alternative CSS validation and does not
replace comprehensive official W3C CSS validation.

## 12. Local Session Warning Investigation

During local development, the Django server reported
a Session data corrupted warning.

A stale or invalid browser session was considered a possible
cause.

The precise cause was not conclusively established.

On 24 December 2026, a fresh private browser session was
used to investigate authentication behaviour.

| ID | Verification | Result |
|---|---|---|
| SS01 | Public homepage access | PASS |
| SS02 | Login page access | PASS |
| SS03 | Successful login and redirect | PASS |
| SS04 | Authenticated username displayed | PASS |
| SS05 | Protected recipe creation page access | PASS |
| SS06 | Return to homepage | PASS |
| SS07 | Logout and return to public homepage | PASS |

The successful login and logout requests returned HTTP 302
redirects, followed by successful HTTP 200 page responses.

No further session corruption warnings appeared during
these checks.

A subsequent login submission returned HTTP 200 rather
than HTTP 302. Its outcome was not independently confirmed
and it was not counted as a successful login.

No security settings, credentials or database records were
changed during this investigation.

## 13. Testing Summary

| Verification area | Result |
|---|---|
| Dedicated automated search tests | 12/12 PASS |
| Full automated regression suite | 48/48 PASS |
| Manual search and filtering tests | 10/10 PASS |
| Rendered HTML scenarios | 5/5 PASS |
| Configured Stylelint rules | PASS |
| Flake8 violations | 0 |
| Django system issues | 0 |
| Git whitespace validation | PASS |
| Fresh-session authentication checks | PASS |

The dedicated search tests are included within the
48-test regression suite and are not additional to that total.

## 14. Production Verification

Production deployment and verification of the new search and filtering functionality were successfully completed on 24 December 2026.

The following checks were successfully completed on the live Render application:

- [x] Production homepage loads successfully.
- [x] Recipe title search returns correct results.
- [x] Ingredient search returns correct results.
- [x] Category filtering works correctly.
- [x] Combined search and category filtering works.
- [x] Unsuccessful searches display recovery instructions.
- [x] Clear filters restores the default listing.
- [x] Responsive search controls display correctly.
- [x] Existing recipe data remains available.
- [x] Existing authentication functionality remains operational.

All 10 production verification stages passed. Testing included title search, ingredient search, category filtering, combined filtering, unsuccessful searches, recovery navigation and mobile responsiveness at an emulated viewport of 375 x 812 pixels. The existing Fresh Fruit Salad recipe remained available.

## 15. Assessment Relevance

This enhancement provides supporting evidence for:

- Database-backed application development.
- Locating and displaying relational database records.
- Python programming and conditional logic.
- Django ORM query construction.
- Defensive input handling.
- Responsive frontend development.
- Accessible user interface design.
- User control and meaningful feedback.
- Automated and manual testing.
- Code quality and validation.
- Technical documentation and evaluation.

The evidence supports the relevant Pass, Merit and Distinction
assessment areas but does not independently establish an
awarded grade.

## 16. Limitations and Future Improvements

The current implementation meets the selected recipe
discovery objectives within the tested scope.

The following limitations remain:

- Official W3C validation is currently unavailable.
- Alternative HTML validation excludes trailing whitespace.
- Alternative CSS validation uses eight selected rules.
- Mobile testing used browser emulation.
- A comprehensive screen-reader audit has not been performed.
- Automated tests do not establish complete code coverage.
- The exact cause of the earlier local session warning
  has not been conclusively established.
- Production verification was completed successfully on 24 December 2026. Testing was limited to the available production dataset and selected browser scenarios.

Potential future improvements include:

- Recipe sorting by cooking time or date.
- Pagination for larger recipe collections.
- Dietary preference filtering.
- Advanced ingredient matching.
- Database query performance testing at scale.

## 17. Related Assessment Evidence

- [Project README](README.md)
- [Database design](DATABASE_DESIGN.md)
- [UX design](UX_DESIGN.md)
- [Production testing](PRODUCTION_TESTING.md)
- [Python validation](PYTHON_VALIDATION.md)
- [HTML validation](HTML_VALIDATION.md)
- [CSS validation](CSS_VALIDATION.md)
- [Security audit](SECURITY_AUDIT.md)
- [User feedback testing](USER_FEEDBACK_TESTING.md)

## 18. Conclusion

The search and filtering enhancement improves the practical
value of the Community Recipe Sharing Platform by enabling
users to locate relevant recipes efficiently.

The implementation combines relational database querying,
Django template rendering, responsive interface design,
defensive input handling and meaningful user feedback.

All 12 dedicated automated tests and all 48 regression
tests passed. The selected manual testing and alternative
validation checks also completed successfully.

The enhancement is ready for deployment verification,
subject to final repository review.

---

**Developer:** Chhatra Baral

**Project:** Community Recipe Sharing Platform

**Qualification:** Level 5 Diploma in Web Application Development

**Last updated:** 24 December 2026

## Appendix A: Final Pre-deployment Regression Verification

Date: 24 December 2026

Three consecutive full regression test runs were completed
successfully before staging the search enhancement.

| Regression run | Tests passed | Execution time |
| --- | --- | --- |
| Run 1 | 48/48 | 22.200 seconds |
| Run 2 | 48/48 | 14.543 seconds |
| Run 3 | 48/48 | 24.152 seconds |

Additional verification confirmed:

- Django system check: zero issues.
- Database migration check: no changes detected.
- Flake8 validation: zero violations, excluding migrations and cache directories.
- Git whitespace check: no errors.
- Automated test class counts: verified against Python source.

An additional regression run is recorded in
[Search Regression Test Results](search-regression-test-results.txt).

Production verification was completed successfully on 24 December 2026, with all 10 planned verification stages passed.
