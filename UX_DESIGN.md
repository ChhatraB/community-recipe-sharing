# User Experience (UX) Design

## 1. Project Overview

The Community Recipe Sharing Platform is a responsive,
database-driven web application that enables users to
discover, create, manage and share recipes.

The user experience prioritises simplicity, accessibility,
consistent navigation, readability and secure interaction.

## 2. Target Audience

The application is designed for:

- Home cooks seeking recipe inspiration.
- Individuals interested in sharing recipes.
- Beginners looking for clear cooking instructions.
- Community members using mobile, tablet or desktop devices.
- Administrators responsible for managing platform content.

## 3. User Needs

The principal user needs include:

- Easy access to available recipes.
- Efficient recipe discovery through search and filtering.
- Ability to locate recipes using available ingredients.
- Clear feedback and recovery options when no recipes match.
- Clear recipe descriptions and cooking instructions.
- Consistent and intuitive navigation.
- Secure authentication.
- Convenient recipe creation and modification.
- Confirmation before permanent deletion.
- Responsive and accessible interfaces.
- Protection against unauthorised recipe modification.

## 4. Design Objectives

The interface aims to provide:

- Clear visual hierarchy.
- Consistent colours and typography.
- Readable content and descriptive headings.
- Predictable navigation and interaction.
- Meaningful feedback and validation.
- Visible keyboard focus indicators.
- User control over destructive actions.
- Responsive layouts across different screen sizes.

This document retrospectively records the implemented
design decisions and their rationale.

## 5. User Stories

| ID | User Story | Expected Outcome |
| --- | --- | --- |
| US01 | As a visitor, I want to browse recipes. | Discover available recipes easily. |
| US02 | As a visitor, I want to view recipe details. | Access ingredients and cooking instructions. |
| US03 | As a registered user, I want to log in securely. | Access authenticated functionality. |
| US04 | As an authenticated user, I want to create recipes. | Share recipes with the community. |
| US05 | As a recipe owner, I want to edit my recipes. | Maintain accurate recipe information. |
| US06 | As a recipe owner, I want to delete my recipes. | Remove unwanted content safely. |
| US07 | As a user, I want meaningful form validation. | Identify and correct invalid input. |
| US08 | As a recipe owner, I want my recipes protected. | Prevent unauthorised modifications. |
| US09 | As a mobile user, I want responsive layouts. | Access the platform across devices. |
| US10 | As an administrator, I want to manage content. | Maintain organised platform data. |
| US11 | As a visitor, I want to search by recipe name. | Locate a specific dish efficiently. |
| US12 | As a visitor, I want to search by ingredients. | Find recipes using available ingredients. |
| US13 | As a visitor, I want to filter by category. | Discover relevant meals. |
| US14 | As a visitor, I want to combine search and filtering. | Narrow the recipe results. |
| US15 | As a visitor, I want clear no-results feedback. | Recover from unsuccessful searches. |
| US16 | As a keyboard or mobile user, I want accessible search controls. | Use recipe discovery independently. |

## 6. Information Architecture

The application uses a structured navigation system
to support straightforward access to its core features.

### 6.1 Navigation Structure

```mermaid
flowchart TD
    A[Homepage] --> B[Recipe Details]
    A --> C[Login]
    C --> D[Authenticated Homepage]
    D --> E[Add New Recipe]
    D --> B
    B --> F[Edit Recipe - Owner]
    B --> G[Delete Confirmation - Owner]
    G --> H[Cancel and Return]
    G --> I[Confirm Deletion]
    H --> B
    I --> A
    D --> J[Logout]
    J --> A
    A --> K[Search and Category Filters]
    K --> L[Matching Recipe Results]
    K --> M[No Matching Recipes]
    L --> B
    L --> K
    M --> K
    M --> A
```

### 6.2 Navigation Rationale

- The homepage provides a central entry point.
- Search and category filtering improve recipe discovery.
- Result counts communicate the outcome of submitted searches.
- Clear filters and recovery links restore the default listing.
- Recipe details are accessible to visitors.
- Authentication protects recipe creation.
- Ownership controls protect editing and deletion.
- Confirmation pages reduce accidental data loss.
- Cancellation allows users to reconsider decisions.
- Logout provides a clear way to end a session.

## 7. User Journeys

### 7.1 Discovering a Recipe

Homepage → Select Recipe → View Recipe Details

### 7.2 Creating a Recipe

Login → Add New Recipe → Complete Form → Save Recipe

### 7.3 Updating a Recipe

Login → Own Recipe → Edit Recipe → Save Changes

### 7.4 Deleting a Recipe

Login → Own Recipe → Delete Recipe → Review Confirmation
→ Confirm Deletion or Cancel

### 7.5 Searching and Filtering Recipes

Homepage - Explore Recipes - Enter Search Term
Select Optional Category - Search Recipes
Review Results - Open Recipe Details

### 7.6 Recovering from an Unsuccessful Search

Search Recipes > No Matching Recipes
Revise Search Criteria or Clear Filters
Browse Available Recipes

These journeys document the implemented application
structure and support evaluation of navigation,
usability, security and user control.

## 8. Retrospective Wireframes

The following simplified wireframes represent the
implemented application layouts.

### 8.1 Homepage

```text
+--------------------------------------+
| Community Recipes       Navigation   |
+--------------------------------------+
|                                      |
|         Welcome / Hero Section       |
|          Explore Recipes             |
|                                      |
+--------------------------------------+
|           Available Recipes          |
|                                      |
| Search Recipes     Category Filter   |
| [Search term]      [All categories]  |
|                                      |
| [Search recipes]   [Clear filters]   |
|                                      |
|          Recipe Result Count         |
|                                      |
|  Recipe Card        Recipe Card      |
|  Recipe Card        Recipe Card      |
|                                      |
+--------------------------------------+
|               Footer                 |
+--------------------------------------+
```

### 8.2 Recipe Detail Page

```text
+--------------------------------------+
| Logo                    Navigation   |
+--------------------------------------+
|           Recipe Title               |
|           Category / Author          |
+--------------------------------------+
| Cooking Time | Servings | Category   |
+--------------------------------------+
|          About This Recipe           |
+--------------------------------------+
| Ingredients  | Cooking Instructions  |
+--------------------------------------+
| Manage Recipe - Authorised Users     |
| Edit Recipe       Delete Recipe      |
+--------------------------------------+
|               Footer                 |
+--------------------------------------+
```

### 8.3 Recipe Form

```text
+--------------------------------------+
|              Navigation              |
+--------------------------------------+
|          Add / Edit Recipe           |
+--------------------------------------+
| Recipe Title                         |
| Category                             |
| Description                          |
| Ingredients                          |
| Instructions                         |
| Cooking Time                         |
| Servings                             |
|                                      |
| Save Recipe / Save Changes           |
+--------------------------------------+
```

### 8.4 Delete Confirmation Page

```text
+--------------------------------------+
|              Navigation              |
+--------------------------------------+
|           Delete Recipe              |
+--------------------------------------+
|          Confirm Deletion            |
|                                      |
|          Recipe Summary              |
|                                      |
|          Permanent Deletion Warning  |
|                                      |
|          Cancel and Return           |
|          Yes, Delete Recipe          |
+--------------------------------------+
|               Footer                 |
+--------------------------------------+
```

## 9. Visual Design Rationale

### 9.1 Colour Scheme

The application uses a green-based colour palette
with warm neutral backgrounds and contrasting accents.

| Colour | Purpose |
| --- | --- |
| Dark green | Branding, navigation and visual consistency |
| Green | Primary actions and positive associations |
| Warm cream | Comfortable reading background |
| Gold | Visual emphasis and prominent actions |
| Red | Destructive actions and deletion warnings |
| White | Content cards and clear separation |

The green palette reflects freshness, food and
community. Red distinguishes destructive actions,
supported by explicit warning text.

### 9.2 Typography

The interface uses readable typography, descriptive
headings and consistent text hierarchy.

Larger headings identify page purposes, while smaller
headings organise supporting information.

### 9.3 Layout and Visual Hierarchy

The interface uses:

- Consistent navigation and page structure.
- Clearly separated content sections.
- Cards for grouped recipe information.
- Meaningful spacing and alignment.
- Prominent primary action buttons.
- Distinct styling for destructive actions.

These decisions support readability, usability
and predictable interaction.

### 9.4 User Control and Defensive Design

The deletion confirmation page displays the selected
recipe, explains the permanent consequences of
deletion and provides a cancellation option.

This design supports informed decision-making
and reduces the risk of accidental data loss.

## 10. Responsive Design

The application uses responsive CSS layouts to support
mobile, tablet and desktop users.

Responsive design decisions include:

- Flexible content containers.
- Responsive recipe card layouts.
- Adaptable navigation.
- Readable text across screen sizes.
- Accessible form controls.
- Appropriate spacing between interactive elements.

### 10.1 Responsive Testing

| Device | Viewport | Result |
| --- | --- | --- |
| Mobile | 375 x 812 | Pass |
| Tablet | 768 x 1024 | Pass |
| Desktop | 1440 x 900 | Pass |

A total of 24 responsive design checks were completed
successfully on 20 December 2026.

Cross-browser testing was also completed using
Microsoft Edge, Google Chrome and Mozilla Firefox.

### 10.2 Responsive Search and Filtering

The recipe discovery interface uses a responsive grid layout.

Search and category controls appear alongside each other on larger screens and stack vertically on smaller screens.

Action buttons adapt to narrow viewports, maintaining readability and convenient interaction.

Local mobile testing at 375 x 812 pixels confirmed readable controls, usable buttons and no observed horizontal overflow.

## 11. Accessibility

Accessibility considerations include:

- Semantic HTML elements.
- Descriptive page headings.
- Keyboard-accessible navigation.
- Visible keyboard focus indicators.
- Skip-to-main-content navigation.
- Descriptive form labels.
- Meaningful button text.
- Clear validation feedback.
- Explicit deletion warnings.
- Responsive and readable content.

### 11.1 Manual Accessibility Testing

Manual testing included keyboard navigation,
focus visibility, skip-link functionality, recipe
navigation, authentication, form interaction,
cancellation and content readability.

The recorded manual accessibility checks passed.

### 11.2 Lighthouse Testing

On 18 December 2026, the deployed homepage achieved
the following Lighthouse results after improvements.

| Category | Mobile | Desktop |
| --- | --- | --- |
| Performance | 100 | 100 |
| Accessibility | 100 | 100 |
| Best Practices | 100 | 100 |
| SEO | 100 | 100 |

These results represent the tested homepage at the
time of assessment and do not establish complete
WCAG compliance across the entire application.

### 11.3 Search Interface Accessibility

The search and filtering interface incorporates:

- Explicit labels for search and category controls.
- Semantic form elements and a search landmark.
- Visible keyboard focus indicators.
- Logical keyboard navigation order.
- Descriptive search and clear-filter actions.
- Retention of submitted search criteria.
- Visible result counts and no-results recovery guidance.

Local keyboard testing confirmed navigation through the search field, category selector, search button and clear-filter link.

These checks support accessible interaction but do not establish complete WCAG compliance or screen reader compatibility.

## 12. UX Testing and Supporting Evidence

The implemented user experience is supported by
automated and manual testing.

Supporting documentation:

- [Production testing](PRODUCTION_TESTING.md)
- [Automated test results](automated-test-results.txt)
- [Final regression test results](final-regression-test-results.txt)
- [Security regression testing](security-regression-test-results.txt)
- [Python validation](PYTHON_VALIDATION.md)
- [CSS validation](CSS_VALIDATION.md)
- [Database design](DATABASE_DESIGN.md)
- [User feedback testing](USER_FEEDBACK_TESTING.md)
- [Search and filtering testing](SEARCH_FILTER_TESTING.md)

On 22 December 2026, all 33 automated regression
tests passed following Python code quality improvements.

### 12.1 Search and Filtering Testing

The search enhancement was evaluated through the following recorded local testing activities.

| Testing Activity | Result |
| --- | --- |
| Dedicated automated search tests | 12/12 passed |
| Full automated regression suite | 48/48 passed |
| Manual search and filtering checks | 10/10 passed |
| Rendered HTML validation scenarios | 5/5 passed |
| Configured Stylelint rules | 8/8 passed |

The dedicated search tests are included within the 48 automated regression tests.

HTML validation used an alternative validator with a documented trailing-whitespace rule exception.

Production verification of the search enhancement was successfully completed on 24 December 2026, with all 10 planned verification stages passed. The live application was also tested at an emulated mobile viewport of 375 x 812 pixels.

Detailed evidence is available in [Search and Filtering Testing](SEARCH_FILTER_TESTING.md).

## 13. Evaluation and Future Improvements

The implemented interface supports the principal
user journeys through consistent navigation,
responsive layouts, authentication, recipe management
and confirmation of destructive actions.

Potential future improvements include:

- Advanced dietary preference filtering.
- Recipe sorting and pagination.
- Advanced ingredient matching.
- Recipe images with descriptive alternative text.
- Personal recipe favourites.
- Additional screen reader testing.
- Comprehensive WCAG accessibility evaluation.
- Usability testing with independent participants.

These improvements represent future development
opportunities rather than completed functionality.

## 14. Assessment Relevance

This documentation provides evidence of:

- User-centred design.
- Information architecture.
- User stories and user journeys.
- Retrospective wireframes.
- Visual design rationale.
- Responsive interface development.
- Accessibility considerations.
- Defensive design and user control.
- Testing and critical evaluation.

## 15. Conclusion

The Community Recipe Sharing Platform combines
database-driven functionality with a consistent,
responsive and user-focused interface.

The design prioritises straightforward navigation,
readable content, secure interaction and meaningful
user control.

---

**Developer:** Chhatra Baral

**Project:** Community Recipe Sharing Platform

**Qualification:** Level 5 Diploma in Web Application Development

**Original documentation date:** 22 December 2026

**Last updated:** 24 December 2026

---

## Appendix A: Implemented Interface Screenshots

The following screenshots were captured from the live
deployed application on 22 December 2026.

They provide retrospective visual evidence of the
implemented interface, user journeys, responsive design,
authentication, CRUD functionality and error prevention.

### A.1 Desktop Homepage

![Desktop homepage](docs/screenshots/01-homepage-desktop.png)

Demonstrates visual hierarchy, consistent navigation,
branding and recipe discovery.

### A.2 Recipe Details

![Recipe details](docs/screenshots/02-recipe-details.png)

Demonstrates the presentation of recipe information
retrieved from the relational database.

![Ingredients and instructions](docs/screenshots/02b-recipe-ingredients-instructions.png)

Demonstrates structured and readable recipe content.

### A.3 Authentication

![Login page](docs/screenshots/03-login-page.png)

Demonstrates the login interface used to authenticate
registered users.

### A.4 Recipe Creation

![Add recipe form](docs/screenshots/04-add-recipe.png)

Demonstrates the interface for creating new recipes.

### A.5 Recipe Editing

![Edit recipe upper section](docs/screenshots/05-edit-recipe.png)

![Edit recipe lower section](docs/screenshots/05b-edit-recipe-lower.png)

Demonstrates the populated editing form and the
interface for updating existing recipe information.

### A.6 Delete Confirmation

![Delete confirmation](docs/screenshots/06-delete-confirmation.png)

Demonstrates defensive design, user control and
confirmation before permanent deletion.

### A.7 Mobile Responsive Design

![Mobile homepage](docs/screenshots/07-mobile-homepage.png)

Demonstrates the responsive homepage using browser
device emulation at a viewport of 375 x 812 pixels.

### A.8 Custom 404 Error Page

![Custom 404 page](docs/screenshots/08-custom-404.png)

Demonstrates user-friendly error handling and
navigation recovery.

### A.9 Form Validation

![Form validation](docs/screenshots/09-form-validation.png)

Demonstrates client-side validation feedback that
helps prevent incomplete form submissions.

Server-side validation is evidenced separately
through the automated Django tests.

### A.10 Evidence Summary

These screenshots complement the documented user
stories, retrospective wireframes, database design
and functional testing evidence.

They demonstrate the implemented interface but do
not independently establish complete functionality,
security or accessibility compliance.

Further supporting evidence is available in:

- [Production Testing](PRODUCTION_TESTING.md)
- [Database Design](DATABASE_DESIGN.md)
- [Python Validation](PYTHON_VALIDATION.md)
- [CSS Validation](CSS_VALIDATION.md)
- [Project README](README.md)
