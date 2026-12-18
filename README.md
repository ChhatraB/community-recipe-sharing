# Community Recipe Sharing Platform

**Developer:** Chhatra Baral

**Qualification:** Level 5 Diploma in Web Application Development

**Unit 3:** Data Centric Development

**Project:** Backend Development Milestone Project

**Awarding Body:** Gateway Qualifications

**GitHub Repository:** https://github.com/ChhatraB/community-recipe-sharing

**Live Website:** Production deployment pending.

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

### 3.3 UX Design Objectives

The application is designed around the following principles:

- Clear navigation.
- Consistent visual presentation.
- Readable typography.
- Responsive layouts.
- Accessible form controls.
- Meaningful validation feedback.
- User control and confirmation before deletion.
- Prevention of unauthorised actions.

These objectives support usability, accessibility and a positive user experience.

---

## 4. CRUD Functionality

The application implements complete Create, Read, Update and Delete (CRUD) functionality using Django's Object-Relational Mapping (ORM).

| Operation | Functionality | Access Control |
| --- | --- | --- |
| Create | Add new recipes to the database | Authenticated users |
| Read | Browse recipes and view recipe details | All users |
| Update | Edit existing recipes | Recipe owner only |
| Delete | Remove recipes after confirmation | Recipe owner only |

### 4.1 Create

Authenticated users can submit recipes containing a title, description, category, ingredients, cooking instructions, cooking time and number of servings.

Server-side validation prevents invalid submissions.

### 4.2 Read

Users can browse recipes and access individual recipe detail pages. Recipe information is retrieved dynamically from the relational database.

### 4.3 Update

Recipe owners can modify their existing recipes through a pre-populated form. Ownership checks prevent unauthorised modifications.

### 4.4 Delete

Recipe owners can delete their recipes after confirming their decision. This defensive design reduces the risk of accidental deletion.

### 4.5 Data Integrity

Django forms, model relationships, authentication and server-side ownership checks work together to protect data integrity and prevent unauthorised operations.

---

## 5. Database Design and Architecture

The application uses a relational database managed through Django's ORM. SQLite is used in the local development environment.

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
- Django Migrations: Database schema management.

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

The final recorded local regression test run successfully completed all 33 automated tests with no reported failures.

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

Production deployment will require additional security verification, including:

- Disabling DEBUG mode.
- Configuring permitted hosts.
- Configuring trusted origins where required.
- Protecting production environment variables.
- Enabling HTTPS.
- Running Django deployment security checks.

Production security verification remains pending until deployment.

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

| Metric | Result |
| --- | --- |
| Total automated tests | 33 |
| Tests passed | 33 |
| Tests failed | 0 |
| Test errors | 0 |
| Success rate | 100% |
| Execution time | 17.074 seconds |
| Django system check issues | 0 |

The final recorded local regression test run completed successfully.

### 8.5 Testing Evidence

The following files provide recorded automated testing evidence:

- [Initial Automated Test Results](automated-test-results.txt)
- [Regression Test Results](regression-test-results.txt)
- [Final Regression Test Results](final-regression-test-results.txt)

### 8.6 Regression Testing

Regression testing was performed to verify that existing functionality continued to operate following application changes.

The final recorded regression test run confirmed that all 33 automated tests completed successfully without reported failures.

### 8.7 Testing Limitations

Although the automated test suite passed successfully, this does not guarantee that the application is free from all defects.

Further verification should include:

- Production environment testing.
- Cross-browser compatibility testing.
- Comprehensive accessibility testing.
- Responsive design verification.
- Performance and scalability testing.
- Production security checks.

These areas will be reviewed before final submission or identified as remaining limitations.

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

Production deployment is currently pending.

The application requires a hosting environment capable of running Python, Django and a persistent relational database.

GitHub Pages is not suitable for hosting the complete Django backend because it provides static website hosting.

Production deployment will include:

- Configuration of production environment variables.
- Production database configuration.
- Static file management.
- Database migrations.
- Secure host configuration.
- HTTPS verification.
- Production security checks.
- Live application testing.

The live website URL and verified deployment instructions will be added following successful deployment.

### 9.4 Version Control Strategy

Git and GitHub are used to maintain the project source code.

Meaningful commit messages will document subsequent improvements, documentation updates, testing activities and deployment changes.

Sensitive information and unnecessary development files are excluded through the .gitignore configuration.

---

## 10. Reflection and Evaluation

### 10.1 Learning Outcomes

The development of the Community Recipe Sharing Platform provided practical experience in full-stack web application development using Python and Django.

The project strengthened understanding of:

- Relational database design.
- Django models and database migrations.
- CRUD functionality.
- Server-side programming.
- User authentication.
- Authorisation and ownership restrictions.
- Form validation.
- Defensive application design.
- Automated and manual testing.
- Git and GitHub version control.

### 10.2 Development Challenges

Important development challenges included establishing relationships between database models, implementing secure recipe ownership controls and ensuring that invalid information could not be submitted successfully.

These challenges were addressed through Django's ORM, authentication framework, form validation and server-side ownership checks.

Automated testing and regression testing were used to evaluate application behaviour following development changes.

### 10.3 Project Evaluation

The application provides a functional platform through which users can browse and manage shared recipe information.

The final recorded local regression test run achieved a 100% pass rate across 33 automated tests.

The combination of relational database architecture, CRUD operations, authentication, validation and automated testing demonstrates practical application of data-centric development principles.

However, successful local testing does not establish complete production readiness. Deployment and further usability, accessibility and security verification remain necessary.

### 10.4 Future Enhancements

Potential future improvements include:

- Recipe image uploads.
- Advanced search and filtering.
- Recipe ratings and reviews.
- Personal favourite recipe collections.
- User profile management.
- Enhanced accessibility testing.
- Continuous integration and automated testing workflows.
- Improved database performance and scalability.

These enhancements are proposed future developments and are not claimed as completed functionality.

### 10.5 Conclusion

The Community Recipe Sharing Platform demonstrates the integration of frontend presentation, backend application logic and relational database management.

The project provides practical value through community-based recipe sharing while incorporating authentication, data validation, ownership restrictions and documented testing.

It provides a foundation for further development and production deployment.

---

## 11. Credits and References

### 11.1 Developer

Chhatra Baral

Level 5 Diploma in Web Application Development

Unit 3: Data Centric Development

Backend Development Milestone Project

Gateway Qualifications

### 11.2 Technical Documentation

- Django Documentation: https://docs.djangoproject.com/
- Python Documentation: https://docs.python.org/3/
- MDN Web Docs: https://developer.mozilla.org/
- Git Documentation: https://git-scm.com/doc
- GitHub Documentation: https://docs.github.com/
- SQLite Documentation: https://www.sqlite.org/docs.html

### 11.3 Development Assistance

ChatGPT was used to support development guidance, troubleshooting, testing and documentation preparation.

The developer is responsible for reviewing, understanding, implementing and verifying the application and its documentation.

### 11.4 Academic Context

This application was developed as part of the Level 5 Diploma in Web Application Development, Unit 3: Data Centric Development.

---
