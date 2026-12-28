# Test plan

## Scope

Public pages and forms, and a read-only check of the family, teacher, daycare staff and support areas.

| Area | Technique | File |
|---|---|---|
| Home and navigation | Functional, boundary values (ages 4, 6, 7, 17) | `tests/test_home.py` |
| Courses | Filter combinations, boundary values (3/4, 6/7, 17/18) | `tests/test_courses.py` |
| Login and trial form | Required fields, invalid input | `tests/test_forms.py` |
| HTTP | Status codes, login redirects, headers, links | `tests/test_http.py` |
| Family area | Page access, menu, permissions, form validation, logout | `tests/test_family_account.py` |
| Teaching studio | Batch tools, role permissions, form validation | `tests/test_teacher_account.py` |
| Daycare staff and support | Own records, role permissions | `tests/test_staff_accounts.py` |

## Out of scope

- Child and admin accounts, and saving data after login.
- Payments, real enrollment and email delivery.
- Load and penetration testing.

## Known limits

- Forms are checked in the browser only. They are never submitted, so server-side validation is not covered.
- Course names and texts come from the live site and can change.
- Tests after login need real test accounts, because the site renders its pages on the server. They run only when the logins are configured.
