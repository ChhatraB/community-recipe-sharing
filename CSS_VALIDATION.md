# CSS Validation and Visual Verification

## 1. Project Information

- **Project:** Community Recipe Sharing Platform
- **Developer:** Chhatra Baral
- **Validation date:** 22 December 2026
- **Validator:** W3C CSS Validation Service
- **Validation profile:** CSS Level 3 + SVG
- **File:** recipes/static/recipes/style.css
- **Validator URL:** https://jigsaw.w3.org/css-validator/

## 2. Validation Results

The custom stylesheet was uploaded directly to the W3C CSS Validation Service.

| Measurement | Result |
|---|---|
| CSS validation errors | 0 |
| CSS validation warnings | 2 |
| Overall validation result | PASS |

The validator displayed the confirmation message: "Congratulations! No Error Found."

## 3. Warning Analysis and Justification

### Warning 1 — CSS Variables (Line 271)

The validator reported that CSS variables cannot currently be statically checked due to their dynamic nature.

CSS variables are valid CSS features that support consistency, maintainability and reusable styling.

**Decision:** Retained. This warning represents a limitation of static validation rather than a CSS syntax error.

### Warning 2 — Matching Background and Border Colours (Line 1091)

The validator reported that the `.delete-danger-button:hover` selector uses the same colour for its background and border.

The matching colours provide a consistent solid-colour button appearance. The darker hover state provides visual feedback, while a separate focus-visible rule provides a keyboard focus indicator.

**Decision:** Retained following successful visual and keyboard testing.

## 4. Production Visual Verification

Testing was conducted on the deployed application:

https://community-recipe-sharing.onrender.com/

The Fresh Fruit Salad recipe was used to verify the delete confirmation interface.

| Test ID | Test description | Result |
|---|---|---|
| CSS01 | Delete button displays correctly | PASS |
| CSS02 | Hover state changes to darker red | PASS |
| CSS03 | White button text remains visually readable | PASS |
| CSS04 | Keyboard focus outline is visible | PASS |
| CSS05 | Permanent deletion warning is visible | PASS |
| CSS06 | Cancel returns to the original recipe | PASS |
| CSS07 | Recipe remains available after cancellation | PASS |

**Total visual checks: 7**

**Passed: 7**

**Failed: 0**

## 5. Accessibility and Defensive Design

The delete confirmation interface provides:

- Visible keyboard focus indicators.
- Visual hover feedback.
- Clearly labelled action buttons.
- A permanent deletion warning.
- A cancellation option to prevent accidental deletion.
- Distinct styling for destructive actions.

These features support usability, accessibility and user control.

## 6. Final Evaluation

The custom CSS stylesheet passed W3C validation with zero errors. Both non-error warnings were reviewed and retained with technical justification.

All seven supplementary visual checks passed on the deployed application. No CSS modifications were required following this review.

These results provide evidence of CSS validity, maintainability, visual feedback and defensive interface design.

The visual checks do not constitute a comprehensive WCAG accessibility audit or a measured colour-contrast assessment.
