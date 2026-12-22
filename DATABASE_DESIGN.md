# Database Design and Entity Relationship Diagram

## 1. Overview

The Community Recipe Sharing Platform uses a relational database managed through the Django Object-Relational Mapper (ORM).

The database supports structured recipe storage, user ownership, recipe categorisation and CRUD functionality.

SQLite is used for local development, while PostgreSQL is used in the deployed production environment.

## 2. Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USER ||--o{ RECIPE : authors
    CATEGORY ||--o{ RECIPE : classifies

    USER {
        integer id PK
        string username UK
        string password
        string email
        boolean is_active
        boolean is_staff
        boolean is_superuser
    }

    CATEGORY {
        integer id PK
        string name UK
        text description
    }

    RECIPE {
        integer id PK
        integer author_id FK
        integer category_id FK
        string title
        text description
        text ingredients
        text instructions
        integer cooking_time
        integer servings
        datetime created_at
        datetime updated_at
    }
```

PK = Primary Key
FK = Foreign Key
UK = Unique Key

The User entity shows selected fields from Django's built-in authentication model rather than its complete schema.

## 3. Entity Definitions

### 3.1 User

The application uses Django's built-in `auth.User` model to manage authentication and recipe ownership.

- Each user has a unique primary key.
- Usernames are unique.
- Passwords are stored as hashes using Django's authentication framework.
- A user may author zero or multiple recipes.
- Authentication and authorisation support controlled access to recipe management functionality.

### 3.2 Category

| Field | Django field type | Constraints |
|---|---|---|
| id | Automatic primary key | Unique |
| name | CharField | Maximum 100 characters; unique |
| description | TextField | Optional |

The Category entity provides consistent classification and avoids repeatedly storing category names within individual recipe records.

### 3.3 Recipe

| Field | Django field type | Purpose |
|---|---|---|
| id | Automatic primary key | Unique recipe identifier |
| author | ForeignKey | References the User model |
| category | ForeignKey | References the Category model |
| title | CharField | Maximum 200 characters |
| description | TextField | Recipe overview |
| ingredients | TextField | Required ingredients |
| instructions | TextField | Preparation instructions |
| cooking_time | PositiveIntegerField | Cooking duration in minutes |
| servings | PositiveIntegerField | Number of servings |
| created_at | DateTimeField | Automatic creation timestamp |
| updated_at | DateTimeField | Automatic modification timestamp |

Recipes are ordered by creation date, with the newest recipes displayed first.

## 4. Database Relationships

### 4.1 User to Recipe — One-to-Many

Each recipe belongs to exactly one user, while each user may author multiple recipes.

The relationship uses `on_delete=models.CASCADE`.

If a user account is deleted, its associated recipes are also deleted. This maintains referential integrity but requires careful management of account deletion.

### 4.2 Category to Recipe — One-to-Many

Each recipe belongs to exactly one category, while each category may contain multiple recipes.

The relationship uses `on_delete=models.PROTECT`.

This prevents a category from being deleted while existing recipes reference it.

## 5. Database Design Rationale

The relational design separates users, categories and recipes into distinct entities.

This approach:

- Reduces unnecessary duplication.
- Supports consistent recipe classification.
- Maintains referential integrity.
- Supports efficient recipe retrieval.
- Establishes clear recipe ownership.
- Supports future application development and maintainability.

The current design stores ingredients and instructions as text because the application focuses on sharing complete recipes rather than managing individual ingredient inventories.

A future enhancement could introduce a separate Ingredient entity and structured ingredient quantities.

## 6. Data Integrity and Validation

Data integrity is supported through:

- Automatically generated primary keys.
- Required foreign key relationships.
- Unique category names.
- Maximum character lengths.
- Non-negative integer model fields.
- Application-level form validation requiring cooking time and servings greater than zero.
- Automatic creation and modification timestamps.
- Django ORM database operations.
- Controlled deletion behaviour.

Authentication and ownership checks are implemented at the application level to restrict unauthorised recipe modification and deletion.

## 7. Database Testing Evidence

Database functionality is supported by automated and manual testing covering:

- Recipe creation and storage.
- Recipe retrieval.
- Recipe updates.
- Recipe deletion.
- Category relationships.
- User ownership.
- Form validation.
- Unauthorised access prevention.
- Production database persistence.

On 22 December 2026, all 33 automated regression tests passed following Python code quality improvements.

Supporting evidence:

- [Automated test results](automated-test-results.txt)
- [Final regression test results](final-regression-test-results.txt)
- [Security regression test results](security-regression-test-results.txt)
- [Production testing](PRODUCTION_TESTING.md)
- [Python validation](PYTHON_VALIDATION.md)

## 8. Assessment Relevance

This database design provides evidence of:

- Relational database modelling.
- Appropriate entity relationships.
- Database-backed application development.
- Data integrity and validation.
- CRUD functionality.
- Technical design rationale.
- Maintainable application architecture.

## 9. Implementation Reference

The database models are implemented in:

[recipes/models.py](recipes/models.py)

Database schema creation and management are supported through Django migrations.

## 10. Conclusion

The relational database architecture provides a structured foundation for the Community Recipe Sharing Platform. It supports the application's core requirements while maintaining clear relationships between users, categories and recipes.

---

**Developer:** Chhatra Baral

**Project:** Community Recipe Sharing Platform

**Qualification:** Level 5 Diploma in Web Application Development

**Documentation date:** 22 December 2026
