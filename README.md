
# Community Recipe Sharing Platform

**Developer:** Chhatra Baral

**Qualification:** Level 5 Diploma in Web Application Development

**Project:** Project 3 - Backend Development Milestone Project

**Awarding Body:** Gateway Qualifications

**GitHub Repository:** https://github.com/ChhatraB/community-recipe-sharing

**Live Website:** https://community-recipe-sharing.onrender.com/

**Deployment Platform:** Render

**Production Database:** PostgreSQL

**Development Database:** SQLite

**Project Status:** Developed, deployed and tested

**Last Updated:** 24 December 2026

---

![Community Recipe Sharing Platform](docs/screenshots/01-homepage-desktop.png)

---

## 1. Project Overview

The Community Recipe Sharing Platform is a full-stack web application developed using Python, Django, HTML5, CSS3 and a relational database.

The application provides a centralised platform where users can discover, create, share and manage recipes within an online community.

The project demonstrates database management, CRUD functionality, user authentication, access control, server-side validation and automated testing.

The application is designed to provide a user-friendly, secure and maintainable experience.

## 2. Project Purpose and Value Proposition

### 2.1 Project Purpose

The purpose of this project is to develop a data-driven web application that enables users to contribute to and benefit from a shared community recipe database.

The platform transforms individual cooking knowledge into an organised and accessible community resource.

### 2.2 Value to Users

- Discover recipes contributed by other community members.
- Search recipes by title, description and ingredients.
- Filter recipes by category and combine search criteria.
- Receive clear results feedback and recovery instructions.
- Access ingredients and cooking instructions.
- View cooking times and serving information.
- Create and share personal recipes.
- Edit and delete their own recipes.
- Access recipe information through an organised interface.
- Benefit from authentication and ownership-based access control.

### 2.3 Value to the Site Owner

- Build a growing collection of community-generated recipes.
- Encourage community participation and engagement.
- Maintain structured and consistent recipe information.
- Manage application data through Django administration.
- Provide a foundation for future development and expansion.

## 3. User Experience and User Stories

### 3.1 Target Audience

The platform is designed for:

- Home cooks.
- Cooking enthusiasts.
- Students and beginners learning to cook.
- Families looking for meal ideas.
- Community members interested in sharing recipes.

### 3.2 User Stories

| ID | User Story |
| --- | --- |
| US01 | As a visitor, I want to browse recipes so that I can discover new meal ideas. |
| US02 | As a visitor, I want to view recipe details so that I can follow cooking instructions. |
| US03 | As a registered user, I want to log in securely so that I can manage my recipes. |
| US04 | As an authenticated user, I want to create recipes so that I can share my cooking knowledge. |
| US05 | As a recipe owner, I want to edit my recipes so that I can correct or improve their content. |
| US06 | As a recipe owner, I want to delete my recipes so that I can remove unwanted content. |
| US07 | As a user, I want clear validation messages so that I can correct invalid information. |
| US08 | As a recipe owner, I want my recipes protected from unauthorised modification. |
| US09 | As a mobile user, I want a responsive interface so that I can access recipes on different devices. |
| US10 | As a site administrator, I want to manage application data so that I can maintain the platform. |
| US11 | As a visitor, I want to search for recipes by name so that I can locate a specific dish. |
| US12 | As a visitor, I want to search by ingredients so that I can find recipes using available ingredients. |
| US13 | As a visitor, I want to filter recipes by category so that I can discover relevant meals. |
| US14 | As a visitor, I want to combine search and category filtering so that I can narrow my results. |
| US15 | As a visitor, I want clear feedback when no recipes match so that I can recover easily. |
| US16 | As a keyboard or mobile user, I want accessible search controls so that I can use the discovery functionality independently. |

### 3.3 UX Design Objectives

The application is designed around the following principles:

- Clear navigation.
- Consistent visual presentation.
- Readable typography.
- Responsive layouts.
- Accessible form controls.
- Clearly labelled search and category filtering controls.
- Visible keyboard focus indicators.
- Dynamic recipe result counts.
- Retention of submitted search and category selections.
- Meaningful no-results feedback and recovery options.
- Meaningful validation feedback.
- Immediate success notifications following recipe creation, editing and deletion.
- Responsive notification styling with semantic status markup.
- Clear confirmation of successful database operations.
- User control and confirmation before deletion.
- Prevention of unauthorised actions.

These objectives support usability, accessibility and a positive user experience.

---

## 4. CRUD Functionality

The application implements complete Create, Read, Update and Delete (CRUD) functionality using Django's Object-Relational Mapping (ORM).

| Operation | Functionality | Access Control |
| --- | --- | --- |
| Create | Add new recipes to the database | Authenticated users |
| Read | Browse, search, filter and view recipe details | All users |
| Update | Edit existing recipes | Recipe owner only |
| Delete | Remove recipes after confirmation | Recipe owner only |

### 4.1 Create

Authenticated users can submit recipes containing a title, description, category, ingredients, cooking instructions, cooking time and number of servings.

Server-side validation prevents invalid submissions.

### 4.2 Read

Users can browse recipes and access individual recipe detail pages. Recipe information is retrieved dynamically from the relational database.

The recipe discovery interface supports case-insensitive searching across recipe titles, descriptions and ingredients.

Users can filter recipes by category or combine category filtering with a search term.

Django ORM queries and Q objects provide server-side search functionality. Related category and author information is retrieved using select_related.

The interface retains submitted search criteria, displays the number of matching recipes and provides clear recovery options when no results are found.

Invalid category identifiers are safely ignored, and leading and trailing whitespace is removed from search terms.

The search interface uses HTTP GET parameters, allowing filtered results to be revisited or bookmarked.

Detailed implementation and testing evidence is available in [Search and Filtering Testing](SEARCH_FILTER_TESTING.md).

Local implementation, testing and production verification of this enhancement were successfully completed on 24 December 2026.

### 4.3 Update

Recipe owners can modify their existing recipes through a pre-populated form. Ownership checks prevent unauthorised modifications.

### 4.4 Delete

Recipe owners can delete their recipes after confirming their decision. This defensive design reduces the risk of accidental deletion.

### 4.5 Data Integrity

Django forms, model relationships, authentication and server-side ownership checks work together to protect data integrity and prevent unauthorised operations.

---

## 5. Database Design and Architecture


The application uses a relational database managed through Django's Object-Relational Mapping (ORM).

SQLite is used in the local development environment, while PostgreSQL provides persistent relational data storage in the Render production environment.

This separation supports efficient local development and reliable production data management without requiring changes to the core application models.

Production database persistence was verified following redeployment, with existing recipe information remaining available.

The complete database schema, entity relationship diagram (ERD), relationship constraints and design rationale are documented in [Database Design and ERD](DATABASE_DESIGN.md).

### 5.1 Database Models

The database architecture consists of three principal entities:

| Entity | Purpose |
| --- | --- |
| User | Stores user account and authentication information |
| Category | Organises recipes into meaningful groups |
| Recipe | Stores recipe information and ownership details |

### 5.2 Recipe Model

| Field | Data Type |
| --- | --- |
| Title | CharField |
| Description | TextField |
| Ingredients | TextField |
| Instructions | TextField |
| Cooking Time | PositiveIntegerField |
| Servings | PositiveIntegerField |
| Author | ForeignKey |
| Category | ForeignKey |
| Created At | DateTimeField |
| Updated At | DateTimeField |

### 5.3 Entity Relationships

- One user can create multiple recipes.
- Each recipe belongs to one user.
- One category can contain multiple recipes.
- Each recipe belongs to one category.

These one-to-many relationships reduce unnecessary data duplication and support consistent data management.

### 5.4 Database Integrity

Foreign key relationships maintain referential integrity between database entities.

The author relationship uses CASCADE deletion, while the category relationship uses PROTECT to prevent deletion of categories associated with existing recipes.

Form validation ensures that cooking time and servings are greater than zero.

### 5.5 Database Design Rationale

Separating users, categories and recipes into related entities improves maintainability, reduces redundancy and supports future application development.

Django migrations provide a structured approach to managing changes to the database schema.

---

## 6. Technologies Used

### 6.1 Frontend Technologies

- HTML5: Semantic page structure.
- CSS3: Styling, layout and responsive design.
- Django Template Language: Dynamic rendering of database content.

### 6.2 Backend Technologies

- Python: Server-side programming and application logic.
- Django: Web application framework.
- Django ORM: Database queries and relational data management.
- Django Forms: Form processing and validation.
- Django Authentication: User authentication and access control.

### 6.3 Database


- SQLite: Relational database for local development.
- PostgreSQL: Persistent relational database for production.
- Django ORM: Database-independent query and model management.
- Django Migrations: Database schema management.
- Environment-based database configuration: Separation of development and production database settings.

### 6.4 Development Tools

- Visual Studio Code: Code development.
- Windows PowerShell: Command-line operations.
- Python Virtual Environment: Dependency isolation.
- pip: Python package management.
- Git: Version control.
- GitHub: Remote repository hosting.

### 6.5 Testing Tools

- Django TestCase.
- Django Test Client.
- Django system checks.
- Manual functional testing.
- Automated regression testing.

The final recorded local regression test run successfully completed all 48 automated tests with no reported failures.

---

## 7. Security and Access Control

Security is an important consideration because the application allows users to create, modify and delete information stored in a shared database.

### 7.1 User Authentication

Django's built-in authentication framework manages user authentication and session handling.

Unauthenticated users are redirected to the login page when attempting to access protected functionality.

### 7.2 Authorisation and Ownership

Server-side ownership checks restrict recipe editing and deletion to the original recipe author.

These restrictions protect against unauthorised modifications, including attempts to access protected functionality directly through a URL.

### 7.3 Server-Side Validation

Django forms validate submitted information before it is saved to the database.

Validation includes:

- Required recipe information.
- Valid category selection.
- Positive cooking time.
- Positive serving quantities.
- Rejection of invalid form submissions.

Server-side validation provides protection even when browser-side validation is bypassed.

### 7.4 Defensive Design

The application incorporates defensive design principles through:

- Confirmation before recipe deletion.
- Authentication requirements for protected operations.
- Server-side ownership verification.
- Meaningful validation feedback.
- Handling of non-existent recipe records.
- Validation of category identifiers before database filtering.
- Graceful handling of unsuccessful recipe searches.
- A custom 404 error page.

### 7.5 Environment Variables and Sensitive Information

The Django SECRET_KEY is retrieved from an environment variable rather than being hardcoded into the application source code.

The .gitignore file excludes sensitive and unnecessary local development files, including:

- Environment variable files.
- Python virtual environments.
- Local SQLite database files.
- Python cache files.
- Backup files.

These measures reduce the risk of accidentally publishing sensitive information to GitHub.


### 7.6 Production Security

The application is successfully deployed on Render with production security controls enabled.

| Security Control | Verified Configuration |
| --- | --- |
| DEBUG | False |
| ALLOWED_HOSTS | Restricted production hostname |
| SECRET_KEY | Environment variable |
| DATABASE_URL | Environment variable |
| HTTPS | Enabled |
| HTTP to HTTPS redirection | HTTP 301 |
| Secure session cookies | Enabled |
| HttpOnly session cookies | Enabled |
| SameSite cookie protection | Lax |
| Secure CSRF cookies | Enabled |
| HSTS | max-age=3600 |
| X-Frame-Options | DENY |
| X-Content-Type-Options | nosniff |
| Referrer-Policy | same-origin |
| Cross-Origin-Opener-Policy | same-origin |

Production security verification was completed on 22 December 2026.

The developer confirmed the replacement of production credentials and invalidation of the previous database password. All six subsequent production functionality checks passed.

Targeted repository security checks, production response headers, authentication controls and cookie security were also reviewed.

Full testing methods, results, security rationale and limitations are documented in the [Security Audit](SECURITY_AUDIT.md).

These measures demonstrate security-conscious development within the tested scope. They do not constitute comprehensive penetration testing or guarantee the absence of vulnerabilities.

---

## 8. Testing and Validation

Testing was conducted throughout development to evaluate functionality, data integrity, authentication, validation and access control.

Both manual and automated testing approaches were used.

### 8.1 Testing Strategy

The testing strategy includes:

- Functional testing.
- Database and model testing.
- Form validation testing.
- Authentication testing.
- Authorisation and ownership testing.
- Negative testing.
- Regression testing.
- Django system checks.

### 8.2 Manual Validation Testing

| Test Scenario | Expected Result | Result |
| --- | --- | --- |
| Cooking time of zero | Submission rejected | Pass |
| Servings of zero | Submission rejected | Pass |
| Negative cooking time | Submission rejected | Pass |
| Empty recipe title | Submission rejected | Pass |
| Valid recipe submission | Recipe successfully created | Pass |
| Direct server-side validation | Invalid data rejected | Pass |

These tests demonstrate that validation is enforced at the application level rather than relying exclusively on browser controls.

### 8.3 Automated Testing

Automated tests are implemented using Django's testing framework.

The test suite is located in:

[recipes/tests.py](recipes/tests.py)

The automated testing suite can be executed using the following command:

    python manage.py test

Django creates a temporary test database, allowing tests to execute without modifying the normal development database.


### 8.4 Final Regression Test Results

The latest full local regression test run was completed on 23 December 2026.

| Metric | Result |
| --- | --- |
| Total automated tests | 48 |
| Tests passed | 48 |
| Tests failed | 0 |
| Test errors | 0 |
| Success rate | 100% |
| Execution time | 13.789 seconds |
| Django system check issues | 0 |

### 8.5 Production Testing and Validation

The deployed application was tested across functional, responsive, accessibility and security scenarios.

| Testing Area | Recorded Result |
| --- | --- |
| Local automated regression testing | 48/48 passed |
| Dedicated automated search testing | 12/12 passed |
| Manual search and filtering testing | 10/10 passed |
| Rendered search HTML validation | 5/5 passed |
| Alternative CSS validation | Eight configured Stylelint rules passed |
| Production CRUD notification testing | 18/18 passed |
| Production search and filtering testing | 10/10 passed |
| Production assessor account verification | 12/12 passed |
| Production functional testing | 25/25 passed |
| Responsive design testing | 24/24 passed |
| Google Chrome compatibility | 9/9 passed |
| Mozilla Firefox compatibility | 9/9 passed |
| Manual accessibility and keyboard testing | 9/9 passed |
| Post-rotation production functionality | 6/6 passed |
| PostgreSQL persistence after redeployment | Passed |
| CSS validation | Zero errors; two warnings reviewed |
| Python Flake8 validation | Zero violations, excluding generated migrations |
| HTML validation | Alternative validator used; documented whitespace exception |
| Production security verification | Passed within tested scope |

The recorded checks cover different testing methods and may overlap. They do not represent a measure of complete code coverage.

### 8.6 Supporting Testing Evidence

Detailed testing methods, results, corrective actions and limitations are available in the following documents:

| Evidence | Documentation |
| --- | --- |
| Initial automated testing | [Automated Test Results](automated-test-results.txt) |
| Regression testing | [Regression Test Results](regression-test-results.txt) |
| Final regression evidence | [Final Regression Test Results](final-regression-test-results.txt) |
| Security regression testing | [Security Regression Results](security-regression-test-results.txt) |
| Production and cross-browser testing | [Production Testing](PRODUCTION_TESTING.md) |
| HTML validation | [HTML Validation](HTML_VALIDATION.md) |
| CSS validation | [CSS Validation](CSS_VALIDATION.md) |
| Python code quality | [Python Validation](PYTHON_VALIDATION.md) |
| Production security audit | [Security Audit](SECURITY_AUDIT.md) |
| UX, accessibility and screenshots | [UX Design](UX_DESIGN.md) |
| Database architecture and ERD | [Database Design](DATABASE_DESIGN.md) |
| User feedback and notifications | [User Feedback Testing](USER_FEEDBACK_TESTING.md) |
| Search and filtering implementation | [Search and Filtering Testing](SEARCH_FILTER_TESTING.md) |

Regression testing was performed throughout development to verify that existing functionality continued to operate following application changes.

### 8.6.1 Assessor Access and Verification

A dedicated non-administrator account has been prepared for assessment purposes. Authentication, CRUD functionality, ownership controls, deletion confirmation, error recovery and logout were successfully tested on the live application on 24 December 2026.

All 12 documented assessor verification checks passed. The temporary test recipe was removed and existing production data was preserved.

Detailed evidence is available in [Production Testing - Section 15](PRODUCTION_TESTING.md#15-production-assessor-account-verification).

Account credentials will be provided privately through an appropriate assessment submission channel and are not published in this repository.

### 8.7 Testing Limitations

Although all 48 automated tests passed, this does not guarantee that the application is free from defects.

The following limitations are acknowledged:

- Automated test success does not establish complete code coverage.
- Cross-browser testing was limited to the documented browsers and scenarios.
- Responsive testing used selected viewport sizes.
- Accessibility testing does not establish full WCAG compliance.
- HTML validation used an alternative validator because the W3C service was unavailable.
- The alternative HTML validation results exclude a documented trailing-whitespace rule.
- Alternative CSS validation of the search enhancement uses eight selected Stylelint rules.
- The precise cause of an earlier local session warning remains unconfirmed, although fresh-session authentication checks passed.
- Production search verification passed on 24 December 2026 using the available production dataset and selected browser scenarios.
- The security audit was targeted rather than a comprehensive penetration test.
- Large-scale performance, load and scalability testing remain future improvements.

These limitations demonstrate critical evaluation of the testing process and identify opportunities for continued improvement.

---

## 9. Deployment and Version Control

### 9.1 GitHub Repository

The project source code is maintained using Git and hosted on GitHub.

Repository:

https://github.com/ChhatraB/community-recipe-sharing

Git provides version control and supports the systematic management of application changes.

### 9.2 Local Installation

The application can be configured locally using the following steps.

1. Clone the GitHub repository:

       git clone https://github.com/ChhatraB/community-recipe-sharing.git

2. Navigate to the project directory:

       cd community-recipe-sharing

3. Create a Python virtual environment:

       python -m venv .venv

4. Activate the virtual environment on Windows:

       .venv\Scripts\Activate.ps1

5. Install the required dependencies:

       pip install -r requirements.txt

6. Configure the required environment variables, including a unique Django SECRET_KEY.

7. Apply database migrations:

       python manage.py migrate

8. Create an administrator account:

       python manage.py createsuperuser

9. Start the local development server:

       python manage.py runserver

10. Open the application in a web browser:

       http://127.0.0.1:8000/

Categories and sample recipes can be added after the database has been configured.


### 9.3 Production Deployment

The Community Recipe Sharing Platform has been successfully deployed as a full-stack Django web application using Render.

**Live Website:** https://community-recipe-sharing.onrender.com/

#### 9.3.1 Hosting Configuration

| Configuration | Production Setting |
| --- | --- |
| Hosting platform | Render |
| Service type | Python Web Service |
| Source repository | ChhatraB/community-recipe-sharing |
| Deployment branch | main |
| Root directory | Repository root |
| Python version | 3.13.2 |
| Application server | Gunicorn |
| Production database | PostgreSQL |
| Auto-deployment | On Commit |
| HTTPS | Enabled |

#### 9.3.2 Deployment Procedure

The application was deployed using the following procedure:

1. Create a PostgreSQL database on Render.
2. Create a Python Web Service on Render.
3. Connect the GitHub repository.
4. Select the main branch.
5. Configure the required production environment variables.
6. Configure the build command.
7. Configure the start command.
8. Deploy the application.
9. Verify database connectivity and static file delivery.
10. Test the deployed application and its security configuration.

#### 9.3.3 Build Command

The following build command is configured on Render:

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

This command performs three operations:

- Installs the application dependencies.
- Collects static files for production use.
- Applies database migrations.

#### 9.3.4 Start Command

The following start command is configured on Render:

```bash
gunicorn config.wsgi:application
```

Gunicorn provides the production WSGI application server for the Django application.
**Procfile Configuration**

The project includes a root-level `Procfile` containing:

`web: gunicorn config.wsgi:application`

This defines the production web process using Gunicorn
and Django's WSGI application.

Render uses the equivalent start command configured
directly in its hosting dashboard.

The Procfile, requirements.txt and Django settings file
provide explicit and maintainable deployment configuration.

[View Procfile](Procfile)

#### 9.3.5 Production Environment Variables

| Environment Variable | Purpose |
| --- | --- |
| SECRET_KEY | Django cryptographic signing |
| DATABASE_URL | PostgreSQL database connection |
| DEBUG | Set to False in production |
| ALLOWED_HOSTS | Restricts permitted hostnames |
| PYTHON_VERSION | Specifies Python 3.13.2 |
| SECURE_SSL_REDIRECT | Enables HTTPS redirection |
| SECURE_HSTS_SECONDS | Configures HSTS duration |

Sensitive environment variable values are managed through the Render dashboard and are not included in the GitHub repository.

#### 9.3.6 Continuous Deployment

Render is configured to deploy automatically when changes are pushed to the main branch.

This supports consistent deployment and allows verified application improvements to be published through Git and GitHub.

#### 9.3.7 Production Verification

The deployed application was tested to verify:

- Public homepage accessibility.
- Recipe browsing and detailed information.
- User authentication and logout.
- Recipe creation, editing and deletion.
- Recipe ownership and authorisation restrictions.
- Form validation.
- Responsive design and browser compatibility.
- Custom 404 error handling.
- PostgreSQL data persistence following redeployment.
- HTTPS redirection and production security controls.

Supporting evidence is available in:

- [Production Testing](PRODUCTION_TESTING.md)
- [Security Audit](SECURITY_AUDIT.md)
- [Database Design and ERD](DATABASE_DESIGN.md)
- [HTML Validation](HTML_VALIDATION.md)
- [UX Design and Website Screenshots](UX_DESIGN.md)

#### 9.3.8 Hosting Configuration and Limitations

The application uses Render's free Python web service hosting and a paid PostgreSQL database instance.

On 24 December 2026, the production PostgreSQL database was upgraded from the free tier to a paid compute plan to remove the free-tier 30-day database expiry restriction and support continued availability during assessment.

| Database Configuration | Production Setting |
| --- | --- |
| Database provider | Render PostgreSQL |
| Compute plan | Paid |
| CPU | 0.1 CPU |
| Memory | 256 MB RAM |
| Storage | 1 GB |
| Region | Frankfurt (EU Central) |
| Monthly compute cost | $6 USD |
| Post-upgrade verification | Passed |

Following the upgrade, the public homepage, existing recipe data, recipe details, search and filtering interface, administrator access, assessor access and recipe creation form access were successfully verified.

Periods of inactivity may still cause the free web service to spin down, resulting in a delay when the application is accessed again.

This hosting limitation should not be confused with an application functionality defect.

Continued database availability remains dependent on active billing and the hosting provider's service availability. Hosting costs and availability will be reviewed throughout the assessment period.



### 9.4 Version Control Strategy

Git and GitHub are used to maintain the project source code and document its development history.

The project follows an incremental development approach, with descriptive commits recording application functionality, bug fixes, testing activities, security improvements and documentation updates.

The version control strategy includes:

- Maintaining the main branch as the deployment branch.
- Using descriptive and focused commit messages.
- Reviewing changes before committing.
- Checking for whitespace errors using git diff --check.
- Performing regression testing following application changes.
- Synchronising local development with the GitHub repository.
- Supporting automatic production deployment through Render.
- Excluding sensitive information, local databases and virtual environments through the .gitignore configuration.

The GitHub commit history provides evidence of incremental development, testing, problem-solving and continuous improvement.

**Repository:** https://github.com/ChhatraB/community-recipe-sharing

**Commit History:** https://github.com/ChhatraB/community-recipe-sharing/commits/main/

---


## 10. Reflection and Evaluation

### 10.1 Learning Outcomes

The development of the Community Recipe Sharing Platform provided practical experience in designing, developing, testing and deploying a full-stack web application using Python and Django.

Through this project, I developed my understanding of:

- Python programming and Django framework conventions.
- Relational database design and entity relationships.
- Django ORM and database migrations.
- Case-insensitive database searching using Django Q objects.
- Combined query filtering and defensive category validation.
- CRUD functionality and server-side programming.
- User authentication and ownership-based authorisation.
- Client-side and server-side form validation.
- Responsive design and accessible user interfaces.
- Automated, manual and regression testing.
- Git and GitHub version control.
- Cloud deployment using Render and PostgreSQL.
- Production security and environment variable management.
- Technical documentation and critical evaluation.

### 10.2 Development Challenges

Several technical challenges were encountered throughout the development process.

| Challenge | Solution and Learning |
| --- | --- |
| Relational database architecture | Used Django models and foreign key relationships to establish structured data management. |
| Recipe ownership and security | Implemented authentication and server-side authorisation checks. |
| Invalid form submissions | Applied form validation and tested invalid and boundary-value inputs. |
| Production database configuration | Configured PostgreSQL through environment-based database settings. |
| Production security | Reviewed HTTPS, secure cookies, security headers and credential management. |
| Python code quality | Used Flake8 to identify and correct coding style violations in manually developed Python files. |
| HTML validation service outage | Used an alternative HTML validator and documented its configuration and limitations. |
| Responsive design and accessibility | Conducted viewport, cross-browser and keyboard navigation testing. |
| Regression prevention | Repeated automated tests following application improvements. |
| Recipe discovery | Implemented case-insensitive searching, category filtering, result counts and recovery options. |
| Search reliability | Added 12 dedicated automated tests covering normal, combined, empty and invalid search scenarios. |

These challenges reinforced the importance of systematic problem-solving, incremental development, evidence-based testing and maintainable application design.

### 10.3 Critical Project Evaluation

The completed application provides a functional platform through which users can discover, create, share and manage recipe information.

The project achieves its principal objectives through relational database management, CRUD functionality, authentication, authorisation, responsive interfaces and production deployment.

Key recorded achievements include:

- Successful deployment on Render.
- Persistent PostgreSQL production database.
- All 48 automated regression tests passed.
- All 12 dedicated search and filtering tests passed.
- All 10 manual search and filtering checks passed locally.
- All 10 production search and filtering verification stages passed on 24 December 2026.
- All 12 documented production assessor account verification checks passed on 24 December 2026.
- All five rendered search HTML validation scenarios passed under the configured alternative validator.
- All eight configured Stylelint rules passed.
- All 25 recorded production functional tests passed.
- All 24 recorded responsive design checks passed.
- Successful Chrome and Firefox compatibility checks.
- Manual keyboard navigation and accessibility testing.
- Documented HTML, CSS and Python validation.
- Production security verification.
- Comprehensive technical and user experience documentation.

The project demonstrates the relationship between frontend presentation, backend processing and relational data management.

However, the recorded testing does not establish complete code coverage, full accessibility compliance or immunity from security vulnerabilities.

The application also depends on the availability and retention policies of its hosting provider.

These limitations provide opportunities for continued improvement and demonstrate the importance of evaluating software beyond successful functional testing.

### 10.4 Future Enhancements

The following improvements could extend the application:

- Recipe image uploads.
- Advanced dietary preference filtering.
- Recipe sorting and pagination for larger datasets.
- Recipe ratings and reviews.
- Personal favourite recipe collections.
- User registration and enhanced profile management.
- Additional screen reader and accessibility testing.
- Continuous integration and automated deployment checks.
- Dependency vulnerability scanning.
- Database backup and recovery procedures.
- Performance and scalability testing.
- Enhanced production monitoring.

These enhancements represent future development opportunities and are not claimed as completed functionality.

### 10.5 Conclusion

The Community Recipe Sharing Platform demonstrates the practical application of full-stack web development principles using Python, Django, HTML5, CSS3 and relational database technologies.

The project integrates responsive user interfaces, backend application logic, persistent data management, authentication, authorisation and validation within a deployed web application.

Incremental development, systematic testing, security verification and comprehensive documentation support the maintainability and reliability of the application within its tested scope.

The project has strengthened my understanding of the complete software development lifecycle, from initial planning and database design to implementation, testing, deployment and evaluation.

---


## 11. Credits and References

### 11.1 Developer

**Developer:** Chhatra Baral

**Qualification:** Level 5 Diploma in Web Application Development

**Project:** Project 3 - Backend Development Milestone Project

**Awarding Body:** Gateway Qualifications

### 11.2 Technical Documentation and Resources

The following technical documentation and resources are relevant to the development, deployment and validation of this application.

| Resource | Reference |
| --- | --- |
| Django | https://docs.djangoproject.com/ |
| Python | https://docs.python.org/3/ |
| MDN Web Docs | https://developer.mozilla.org/ |
| Git | https://git-scm.com/doc |
| GitHub | https://docs.github.com/ |
| SQLite | https://www.sqlite.org/docs.html |
| PostgreSQL | https://www.postgresql.org/docs/ |
| Render | https://render.com/docs |
| Gunicorn | https://docs.gunicorn.org/ |
| Flake8 | https://flake8.pycqa.org/ |
| HTML-Validate | https://html-validate.org/ |
| Stylelint | https://stylelint.io/ |
| W3C HTML Validator | https://validator.w3.org/ |
| W3C CSS Validator | https://jigsaw.w3.org/css-validator/ |
| Lighthouse | https://developer.chrome.com/docs/lighthouse/ |

### 11.3 Development Assistance and AI Attribution

ChatGPT was used as an AI-assisted development and learning resource throughout the project.

This assistance included:

- Project planning and technical guidance.
- Code generation, explanation and troubleshooting.
- Django implementation and database design guidance.
- Testing strategies and test code preparation.
- Code quality and validation guidance.
- Deployment and security configuration guidance.
- Technical documentation and README preparation.
- Assessment evidence organisation and review.

The developer participated in implementing, reviewing, testing and deploying the application.

AI-generated suggestions and documentation were reviewed against the implemented application and recorded testing evidence.

The developer remains responsible for understanding the submitted work, verifying its accuracy and complying with the training provider's academic integrity and AI usage policies.

### 11.4 Academic Context

This application was developed as Project 3, the Backend Development Milestone Project, within the Gateway Qualifications Level 5 Diploma in Web Application Development.

The project demonstrates practical application of relational database management, backend programming, frontend integration, CRUD functionality, authentication, authorisation, testing, security and cloud deployment.

---

**Developed by:** Chhatra Baral

**Project:** Community Recipe Sharing Platform

**Repository:** https://github.com/ChhatraB/community-recipe-sharing

**Live Application:** https://community-recipe-sharing.onrender.com/

**Last Updated:** 24 December 2026
