# Production Deployment and Manual Testing

## 1. Project Information

- **Project:** Community Recipe Sharing Platform
- **Developer:** Chhatra Baral
- **Qualification:** Level 5 Diploma in Web Application Development
- **Unit 3:** Data Centric Development
- **Awarding Body:** Gateway Qualifications
- **Hosting Platform:** Render
- **Testing Date:** 18 December 2026
- **Live Website:** https://community-recipe-sharing.onrender.com/
- **Repository:** https://github.com/ChhatraB/community-recipe-sharing

## 2. Testing Purpose

Production testing was undertaken to verify that the deployed application operates correctly outside the local development environment.

Testing focused on database-driven functionality, authentication, recipe ownership, input validation, CRUD operations, defensive design and error handling.

## 3. Production Testing Results

| ID | Test | Expected Result | Result |
|---|---|---|---|
| PT01 | Access deployed homepage | Homepage loads successfully | PASS |
| PT02 | HTTPS access | Website loads over HTTPS | PASS |
| PT03 | User login | Authenticated navigation is displayed | PASS |
| PT04 | Recipe categories | Categories are displayed | PASS |
| PT05 | Read recipe | Recipe details are displayed correctly | PASS |
| PT06 | Create valid recipe | Recipe is saved and displayed | PASS |
| PT07 | Owner management controls | Recipe owner sees edit and delete buttons | PASS |
| PT08 | Non-owner management controls | Edit and delete buttons are hidden | PASS |
| PT09 | Unauthorised edit URL | Custom 404 page is displayed | PASS |
| PT10 | Unauthorised delete URL | Custom 404 page is displayed | PASS |
| PT11 | Empty required field | Browser prevents submission | PASS |
| PT12 | Zero cooking time | Browser prevents submission | PASS |
| PT13 | Negative cooking time | Browser prevents submission | PASS |
| PT14 | Zero servings | Browser prevents submission | PASS |
| PT15 | Negative servings | Browser prevents submission | PASS |
| PT16 | Corrected valid values | Recipe is successfully created | PASS |
| PT17 | Delete confirmation | Confirmation and permanent deletion warning are displayed | PASS |
| PT18 | Delete test recipe | Recipe is removed from the homepage | PASS |
| PT19 | Access deleted recipe URL | Custom 404 page is displayed | PASS |
| PT20 | Owner updates existing recipe | Updated values are saved and displayed | PASS |
| PT21 | Anonymous homepage access | Homepage loads without authentication | PASS |
| PT22 | Anonymous recipe viewing | Recipe details visible but management controls hidden | PASS |
| PT23 | Anonymous recipe creation URL | User redirected to login page | PASS |
| PT24 | Anonymous recipe editing URL | User redirected to login page | PASS |
| PT25 | Anonymous recipe deletion URL | User redirected to login page | PASS |

## 4. Authentication and Authorisation

Testing was performed using separate authenticated accounts to evaluate recipe ownership restrictions.

Recipe owners were presented with management controls, while non-owners were prevented from accessing another user's edit and delete pages through direct URL navigation.

This demonstrates that access restrictions are enforced beyond simply hiding interface controls.

## 5. Input Validation

The production application rejected the following invalid inputs:

- Empty required fields.
- Zero cooking time.
- Negative cooking time.
- Zero servings.
- Negative servings.

After correcting the invalid values, the recipe was successfully created.

These browser-based tests demonstrate client-side validation and defensive design. Server-side validation is supported separately by the Django automated testing evidence.

## 6. Defensive Design and Error Handling

The application incorporates defensive design through:

- Required form fields.
- Minimum numerical input values.
- Recipe ownership restrictions.
- Deletion confirmation.
- Permanent deletion warnings.
- Custom 404 error pages.
- Navigation options for recovering from errors.

The custom 404 page maintains the application's visual identity and provides users with a route back to the homepage.

## 7. Automated Regression Testing

The previously completed local Django regression test suite recorded:

- Tests executed: 33
- Successful tests: 33
- Failures: 0
- Errors: 0

These results relate to the recorded local testing environment and are not presented as automated production test results.

## 8. Outstanding Verification


- [x] Confirm successful owner recipe editing in production.
- [x] Verify anonymous-user access restrictions.
- [x] Complete responsive testing across screen sizes.
- [ ] Complete accessibility and cross-browser checks.
- [x] Verify database persistence following redeployment.
- [ ] Confirm hosting and database availability throughout the assessment period.
- [ ] Complete final README and assessment evidence review.

## 9. Evaluation

The observed production testing results demonstrate successful deployment, database-driven recipe creation and retrieval, ownership-based access restrictions, browser input validation, recipe deletion and user-friendly error handling.

The combination of manual production testing and automated local regression testing provides evidence of functional reliability, security awareness and defensive application design.

Outstanding verification tasks will be completed before the final assessment submission.

---

## 10. Lighthouse Performance and Accessibility Testing

**Testing date:** 18 December 2026
**Browser:** Microsoft Edge
**Environment:** Live production website
**Page tested:** Homepage
**Testing tool:** Lighthouse

### 10.1 Final Lighthouse Results

| Audit Category | Mobile | Desktop |
|---|---:|---:|
| Performance | 100 | 100 |
| Accessibility | 100 | 100 |
| Best Practices | 100 | 100 |
| SEO | 100 | 100 |

### 10.2 Issue Identification and Resolution

The initial mobile Lighthouse audit achieved a Best
Practices score of 96/100 due to a missing favicon
resource, which generated a browser console 404 error.

To resolve this issue, a branded SVG favicon was
created and linked across all six application templates.

Django static files were collected successfully, and
all 33 automated regression tests passed before the
changes were deployed to Render.

Following deployment, both mobile and desktop
Lighthouse audits achieved scores of 100/100
across all four assessment categories.

### 10.3 Critical Evaluation

These results demonstrate strong automated homepage
performance, accessibility, technical best practices
and search engine optimisation.

The identification, correction and successful retesting
of the favicon issue demonstrate an iterative approach
to quality assurance and professional web development.

Lighthouse results represent the conditions at the
time of testing and do not guarantee complete
accessibility compliance across the entire application.
Manual accessibility and cross-browser verification
remain necessary.

---

## 11. Database Persistence Verification

**Testing date:** 18 December 2026
**Environment:** Render production deployment
**Database:** PostgreSQL
**Recipe tested:** Fresh Fruit Salad (ID: 2)
**Result:** PASS

Following the redeployment of the application,
the existing Fresh Fruit Salad recipe was
successfully retrieved from the production database.

All displayed recipe fields remained available,
including the previously updated description,
ingredients, cooking instructions, category,
cooking time, servings and author information.

The authenticated recipe owner also retained
access to the recipe management controls.

This test demonstrates successful data persistence
for the existing recipe across an application
redeployment.

Long-term database availability remains subject
to the hosting provider's service limitations
and requires separate verification.

---

## 12. Responsive Design Testing

**Testing date:** 20 December 2026
**Environment:** Render production deployment
**Browser:** Microsoft Edge
**Testing tool:** Edge Developer Tools
**Mobile viewport:** 375 x 812 pixels
**Testing method:** Manual visual inspection

### 12.1 Mobile Responsive Testing Results

| Page | Expected Result | Result |
|---|---|---|
| Authenticated Homepage | Navigation and recipe content fit the viewport | PASS |
| Recipe Details | Recipe information and management controls display correctly | PASS |
| Edit Recipe | Form fields and action buttons fit the viewport | PASS |
| Add New Recipe | Input fields and submission controls display correctly | PASS |
| Delete Confirmation | Warning message and confirmation buttons remain visible | PASS |
| Anonymous Homepage | Public content and login navigation display correctly | PASS |
| Login Page | Authentication fields and buttons fit the viewport | PASS |
| Custom 404 Page | Error message, recovery buttons and footer display correctly | PASS |

### 12.2 Responsive Design Observations

The application successfully adapted its layout
to the tested mobile viewport.

Navigation elements, recipe cards, form fields
and action buttons remained within the visible
screen boundaries.

Content was arranged vertically where appropriate,
supporting readability and mobile usability.

No visible horizontal overflow, overlapping
content or significant layout defects were
identified during the documented inspections.

The custom 404 page maintained consistent branding
and displayed clear recovery options.

### 12.3 Critical Evaluation

The responsive design results demonstrate that
the application provides a consistent visual
experience across the tested mobile pages.

Responsive layouts support usability by reducing
unnecessary horizontal scrolling and maintaining
clear content hierarchy.

All eight documented mobile page scenarios
passed visual inspection.

However, browser-based device emulation does not
fully reproduce every physical device or browser
environment.

Additional cross-browser and manual accessibility
testing are necessary to provide broader
confidence in the application's usability.

**Overall mobile visual testing result: PASS**
### 12.4 Tablet Responsive Testing

**Testing date:** 20 December 2026

**Environment:** Render production deployment

**Browser:** Microsoft Edge

**Testing method:** Developer Tools device emulation

**Viewport resolution:** 768 x 1024 pixels

#### Testing Objective

To evaluate the responsive behaviour, layout
consistency, content presentation and visibility
of navigation and interactive controls at a
representative tablet screen resolution.

#### Tablet Testing Results

| Test ID | Page or Scenario | Result |
| --- | --- | --- |
| RT09 | Public homepage | PASS |
| RT10 | Public recipe detail page | PASS |
| RT11 | Login page | PASS |
| RT12 | Authenticated homepage | PASS |
| RT13 | Add Recipe page | PASS |
| RT14 | Edit Recipe page | PASS |
| RT15 | Delete confirmation page | PASS |
| RT16 | Custom 404 page | PASS |

#### Observations

- Navigation remained visible and appropriately arranged.
- Recipe categories adapted to the available screen width.
- Recipe cards and content sections remained organised.
- Form fields fitted within their containers.
- Existing recipe information displayed correctly.
- Action buttons remained visible and distinguishable.
- The permanent deletion warning displayed correctly.
- The custom 404 page provided clear recovery options.
- Footer styling remained consistent.
- No visible horizontal overflow was identified.

#### Critical Evaluation

All eight tablet page scenarios passed visual
inspection without identifiable layout defects.

The application demonstrated consistent visual
hierarchy, responsive content presentation and
appropriate defensive design across the tested
tablet viewport.

These results complement the previously completed
mobile responsive testing.

However, browser-based emulation does not fully
replicate physical tablet devices. Visual inspection
also does not establish complete functional or
accessibility compliance.

Actual recipe deletion was intentionally avoided
during this responsive testing exercise.

**Overall tablet visual testing result: PASS**

### 12.5 Combined Responsive Testing Summary

| Device Type | Resolution | Passed | Failed |
| --- | --- | --- | --- |
| Mobile | 375 x 812 | 8 | 0 |
| Tablet | 768 x 1024 | 8 | 0 |
| **Total** | | **16** | **0** |

**Overall mobile and tablet visual testing
success rate: 100%**

Further desktop, cross-browser and manual
accessibility verification will provide broader
confidence in the application's usability.


### 12.6 Desktop Responsive Testing

**Testing date:** 20 December 2026
**Browser:** Microsoft Edge
**Environment:** Render production deployment
**Viewport resolution:** 1440 x 900 pixels
**Testing method:** Browser developer tools and manual visual inspection

| Test ID | Page or Scenario | Result |
| --- | --- | --- |
| DT01 | Authenticated homepage | PASS |
| DT02 | Authenticated recipe detail page | PASS |
| DT03 | Add New Recipe page | PASS |
| DT04 | Edit Recipe page | PASS |
| DT05 | Delete confirmation page | PASS |
| DT06 | Login page | PASS |
| DT07 | Anonymous recipe detail page | PASS |
| DT08 | Custom 404 error page | PASS |

#### Desktop Testing Observations

- Consistent navigation and branding.
- Appropriate spacing and content alignment.
- Clearly presented form fields and action buttons.
- Correct presentation of recipe management controls.
- Appropriate visibility of anonymous-user controls.
- Consistent footer presentation.
- No visible horizontal overflow or overlapping content.

All eight planned desktop scenarios passed manual
visual inspection.

**Overall desktop visual testing result: PASS**

### 12.7 Final Combined Responsive Testing Summary

| Device Type | Resolution | Passed | Failed |
| --- | --- | --- | --- |
| Mobile | 375 x 812 | 8 | 0 |
| Tablet | 768 x 1024 | 8 | 0 |
| Desktop | 1440 x 900 | 8 | 0 |
| **Total** | | **24** | **0** |

**Overall responsive visual testing success rate: 100%**

### 12.8 Critical Evaluation

The application demonstrated consistent responsive
behaviour across all three selected viewport sizes.

All 24 planned visual testing scenarios passed,
providing evidence of responsive design, consistent
presentation and appropriate interface adaptation.

However, browser-based device emulation cannot
fully reproduce every physical device or browser
environment.

Cross-browser compatibility and manual accessibility
testing remain separate verification activities.

**Final planned responsive visual testing result: PASS**


---

## 13. Cross-Browser Compatibility Testing

### 13.1 Google Chrome Testing

**Testing date:** 20 December 2026
**Operating system:** Windows 11
**Browser:** Google Chrome
**Environment:** Live production website
**Device:** HP laptop

### 13.2 Test Results

| Test | Expected Result | Status |
| --- | --- | --- |
| Anonymous homepage | Correct layout and public navigation | PASS |
| Anonymous recipe detail | Recipe information displayed correctly | PASS |
| Login page | Login form displayed correctly | PASS |
| Authenticated homepage | User navigation displayed correctly | PASS |
| Authenticated recipe detail | Recipe and owner controls displayed | PASS |
| Add New Recipe page | Form fields and buttons displayed correctly | PASS |
| Edit Recipe page | Existing recipe data populated correctly | PASS |
| Delete confirmation page | Recipe summary and warning displayed | PASS |
| Safe deletion cancellation | Returned to recipe without deleting data | PASS |

**Total checks:** 9

**Passed:** 9

**Failed:** 0

### 13.3 Observations

The application displayed consistently throughout
the tested pages in Google Chrome.

Navigation, typography, form layouts, recipe cards,
buttons and footer presentation remained consistent.

No visible horizontal overflow, overlapping content
or significant layout defects were observed during
the tested scenarios.

The deletion cancellation test confirmed that users
could safely return to the recipe detail page
without permanently removing their data.

### 13.4 Critical Evaluation

The results provide evidence of visual compatibility,
consistent user experience and defensive design
within Google Chrome.

However, these checks do not constitute exhaustive
functional or accessibility testing across every
browser and operating system.

Further browser verification and manual accessibility
testing remain separate assessment activities.

**Google Chrome testing result: PASS**

---

### 13.5 Mozilla Firefox Compatibility Testing

**Testing date:** 20 December 2026

**Browser:** Mozilla Firefox

**Operating system:** Windows 11

**Environment:** Render production deployment

**Live website:**
https://community-recipe-sharing.onrender.com/

#### Testing Objective

The objective was to verify that the application
maintains consistent visual presentation, navigation,
authentication behaviour and user interface design
when accessed through Mozilla Firefox.

Firefox uses the Gecko browser engine, providing
additional compatibility evidence beyond the
Chromium-based Google Chrome and Microsoft Edge.

#### 13.5.1 Manual Testing Results

| Test ID | Testing scenario | Observed result | Status |
| --- | --- | --- | --- |
| FF01 | Public homepage | Homepage, categories and recipe cards displayed correctly | PASS |
| FF02 | Public recipe details | Recipe information, ingredients and instructions displayed correctly | PASS |
| FF03 | Login page | Login form, labels and buttons displayed correctly | PASS |
| FF04 | Authenticated homepage | Successful login and authenticated navigation displayed | PASS |
| FF05 | Owner recipe management | Edit and Delete Recipe controls displayed for the recipe owner | PASS |
| FF06 | Add Recipe form | Required fields, labels and action buttons displayed correctly | PASS |
| FF07 | Edit Recipe form | Existing recipe information populated correctly | PASS |
| FF08 | Delete confirmation page | Recipe details, permanent deletion warning and confirmation controls displayed correctly | PASS |
| FF09 | Custom 404 error page | Branded error page and recovery navigation displayed correctly | PASS |

#### 13.5.2 Testing Summary

- Total testing scenarios: 9
- Passed: 9
- Failed: 0
- Pass rate: 100%

No visible layout or rendering defects were
identified within the inspected scenarios.

#### 13.5.3 Defensive Design and User Experience

The delete confirmation page displayed a clear
permanent deletion warning and separate cancellation
and confirmation controls.

The custom 404 page provided a user-friendly
explanation and visible navigation options.

These features support error prevention,
user control and recovery from navigation errors.

Actual deletion was deliberately avoided during
this browser compatibility inspection to preserve
the existing production recipe.

#### 13.5.4 Critical Evaluation

The Firefox testing results provide additional
evidence of cross-browser visual compatibility
and consistent user experience.

Testing across Chromium and Gecko browser engines
reduces reliance on a single browser implementation.

However, these results are limited to the scenarios
inspected and do not establish exhaustive functional
compatibility or full accessibility compliance.

Form submission, deletion execution and the HTTP
response status of the custom 404 page were not
independently verified during this inspection.

**Mozilla Firefox testing result: PASS**

---

## 14. Manual Accessibility and Keyboard Navigation Testing

### 14.1 Testing Objective

Manual accessibility testing was undertaken to evaluate keyboard navigation, focus visibility, content readability, form accessibility and user control.

The objective was to complement the automated Lighthouse accessibility results with practical user interaction testing.

### 14.2 Manual Testing Results

| Test ID | Testing Scenario | Observed Result | Status |
| --- | --- | --- | --- |
| AT01 | Keyboard navigation | Interactive elements were accessible using keyboard navigation | PASS |
| AT02 | Focus visibility | Selected interactive elements displayed visible focus indicators | PASS |
| AT03 | Skip to main content | Skip navigation control was accessible | PASS |
| AT04 | Homepage navigation | Homepage navigation operated successfully | PASS |
| AT05 | Recipe navigation | Fresh Fruit Salad recipe was accessible through keyboard interaction | PASS |
| AT06 | Login interaction | Authentication form could be accessed and completed | PASS |
| AT07 | Add Recipe navigation | Authenticated user could access the recipe creation form | PASS |
| AT08 | Cancellation and recovery | Tested cancellation controls returned users to the appropriate page | PASS |
| AT09 | Content readability | Inspected text and interface elements remained readable | PASS |

### 14.3 Accessibility and Inclusive Design

The application incorporates accessibility and usability considerations through:

- Visible keyboard focus indicators.
- Skip-to-content navigation.
- Clear navigation controls.
- Readable content presentation.
- Labelled form controls.
- Consistent visual hierarchy.
- Responsive page layouts.
- Clear cancellation and error recovery options.

These features support users who rely on keyboard interaction and contribute to a more inclusive user experience.

### 14.4 Testing Summary

- Documented testing scenarios: 9
- Passed: 9
- Failed: 0
- Pass rate: 100%

### 14.5 Critical Evaluation

The manual testing results provide evidence of keyboard accessibility, visible focus, readable content and consistent navigation within the inspected scenarios.

These findings complement the previously recorded Lighthouse accessibility scores of 100/100 for the mobile and desktop homepage.

However, successful manual and automated accessibility checks do not establish complete WCAG compliance.

Further verification using screen readers, formal colour contrast measurement and additional assistive technologies would provide broader evidence of accessibility.

**Overall documented manual accessibility testing result: PASS**


---

## 15. Production Assessor Account Verification

### 15.1 Testing Objective

A dedicated assessor account was tested on 24 December 2026
to verify that the assessor can interact with the deployed
application and evaluate its core functionality.

Testing was conducted on the live Render deployment using
the production PostgreSQL database.

### 15.2 Assessor Access

A dedicated account with the username `assessor` was
prepared for assessment purposes.

Account credentials are not published in the repository
or project documentation.

Credentials should be provided privately through an
appropriate assessment submission channel.

### 15.3 Production Testing Results

| Test ID | Testing Scenario | Observed Result | Status |
| --- | --- | --- | --- |
| AV01 | Authenticated access | Assessor account displayed in the navigation | PASS |
| AV02 | Recipe retrieval | Assessor test recipe displayed successfully | PASS |
| AV03 | Recipe update | Updated recipe title displayed successfully | PASS |
| AV04 | Ownership controls | Edit and Delete controls displayed for the assessor's own recipe | PASS |
| AV05 | Deletion confirmation | Correct recipe details and permanent deletion warning displayed | PASS |
| AV06 | Recipe deletion | Temporary assessor test recipe removed | PASS |
| AV07 | User feedback | Recipe deleted successfully notification displayed | PASS |
| AV08 | Existing data preservation | Fresh Fruit Salad remained available | PASS |
| AV09 | Deleted recipe recovery | Deleted recipe URL displayed the custom 404 page | PASS |
| AV10 | Recovery navigation | Explore Recipes returned to the recipe listing | PASS |
| AV11 | Logout | Public homepage displayed with Login navigation | PASS |
| AV12 | Public recipe browsing | Existing recipe remained visible after logout | PASS |

### 15.4 Production Data Preservation

The temporary assessor test recipe was used exclusively
for functional verification.

Following testing, the temporary recipe was deleted.

The existing Fresh Fruit Salad recipe remained available
and was not modified or deleted during this verification.

The assessor account remains available for assessment.

### 15.5 Testing Summary

- Testing date: 24 December 2026
- Environment: Live Render production deployment
- Database: PostgreSQL
- Documented verification scenarios: 12
- Passed: 12
- Failed: 0
- Pass rate: 100%

### 15.6 Assessment Relevance

This verification provides additional evidence of:

- Authentication and authenticated user interaction.
- Database-backed recipe management.
- Recipe ownership controls.
- Update and deletion functionality.
- Immediate user feedback.
- Confirmation of destructive actions.
- Custom error handling and recovery navigation.
- Preservation of existing production data.
- Practical assessor access to the deployed application.

### 15.7 Critical Evaluation

The documented results demonstrate successful operation
of the inspected assessor account workflows in production.

The temporary test recipe was removed following testing,
leaving the existing production recipe available.

These checks complement the automated regression tests,
security audit and previously documented production testing.

The results are limited to the inspected scenarios and
do not constitute an exhaustive security or accessibility
assessment. The HTTP status code of the deleted recipe
was not independently measured during this verification.

**Overall documented assessor account verification result: PASS**

## 16. PostgreSQL Upgrade and Post-Upgrade Verification

### 16.1 Purpose

On 24 December 2026, the production PostgreSQL database was upgraded from Render's free tier to a paid compute plan to remove the free-tier database expiry restriction and support continued availability during assessment.

### 16.2 Database Configuration

| Configuration | Setting |
| --- | --- |
| Database name | community-recipe-db |
| Provider | Render PostgreSQL |
| Compute plan | Paid |
| CPU | 0.1 CPU |
| Memory | 256 MB RAM |
| Storage | 1 GB |
| Region | Frankfurt (EU Central) |
| Monthly compute cost | $6 USD |
| Database status | Available |

### 16.3 Post-Upgrade Testing

The following manual verification checks were completed against the live production application after the database upgrade.

| Test ID | Verification | Result |
| --- | --- | --- |
| DBU01 | Confirm PostgreSQL database availability | PASS |
| DBU02 | Confirm existing recipe data is preserved | PASS |
| DBU03 | Verify public homepage loads correctly | PASS |
| DBU04 | Verify recipe details, ingredients and instructions | PASS |
| DBU05 | Verify search and category filtering interface is displayed | PASS |
| DBU06 | Verify administrator account access | PASS |
| DBU07 | Verify assessor account access | PASS |
| DBU08 | Verify authenticated recipe creation form access | PASS |

### 16.4 Testing Summary

- Testing date: 24 December 2026.
- Environment: Live Render production application.
- Total verification checks: 8.
- Passed: 8.
- Failed: 0.
- Success rate: 100%.

### 16.5 Evaluation and Limitations

The database upgrade was completed successfully. Existing recipe data remained accessible, and both administrator and assessor accounts continued to function.

No application source code or database schema changes were required for the hosting upgrade.

These checks demonstrate database connectivity, data preservation and continued application access. They do not represent a complete new CRUD regression test.

The Python web service remains on Render's free hosting tier and may experience startup delays following inactivity.

Continued database availability remains dependent on active billing and provider availability.

**Overall post-upgrade production verification result: PASS.**
