# Chapter 6 – Security Review

## 1. Access Levels

### Member
- Can view their own profile.
- Can create, view, update and delete their own tasks.
- Cannot access other users' private information.

### Manager
- Can view team members.
- Can manage team tasks.
- Can view task reports.
- Cannot change administrator roles.

### Admin
- Can manage all users.
- Can create, update and delete users.
- Can manage all tasks.
- Can manage user roles and permissions.

## 2. Sensitive Endpoints

| Endpoint | Security Importance |
|---|---|
| GET /users | Access to user information |
| POST /users | User creation |
| PUT /users/{id} | Updating user information |
| DELETE /users/{id} | Deleting users |
| GET /tasks | Access to tasks |
| POST /tasks | Creating tasks |
| PUT /tasks/{id} | Updating tasks |
| DELETE /tasks/{id} | Deleting tasks |

These endpoints should be protected by authentication and authorization.

## 3. Five Security Risks and Solutions

### Risk 1: Unauthorized Access
**Description:** Unauthorized users may access the API.

**Solution:** Use JWT authentication and validate tokens.

### Risk 2: Broken Access Control
**Description:** Users may access or modify other users' tasks.

**Solution:** Check resource ownership and user permissions.

### Risk 3: Privilege Escalation
**Description:** A normal user may attempt to become an administrator.

**Solution:** Only authorized administrators should be able to change user roles.

### Risk 4: SQL Injection
**Description:** Malicious input may affect database queries.

**Solution:** Use parameterized SQL queries and validate inputs.

### Risk 5: Sensitive Data Exposure
**Description:** Private information or secret keys may be exposed.

**Solution:** Use HTTPS, environment variables and secure logging practices.

## 4. Security Review Summary

The API should use authentication, role-based access control, input validation and secure data handling.

These security measures help protect user information and prevent unauthorized access.

**Conclusion:** Security controls should be implemented and tested before production deployment.
