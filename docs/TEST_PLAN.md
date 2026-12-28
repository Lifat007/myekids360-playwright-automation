# Test plan

## Scope

Public pages and forms, and a read-only check of the family, child, teacher, daycare staff and support areas.

| Area | Technique | File |
|---|---|---|
| Home and navigation | Functional, boundary values (ages 4, 6, 7, 17) | `tests/test_home.py` |
| Courses | Filter combinations, boundary values (3/4, 6/7, 17/18) | `tests/test_courses.py` |
| Login and trial form | Required fields, invalid input | `tests/test_forms.py` |
| HTTP | Status codes, login redirects, headers, links | `tests/test_http.py` |
| Family area | Page access, menu, permissions, form validation, logout | `tests/test_family_account.py` |
| Child area | Page access, unpaid courses, permissions, form validation | `tests/test_student_account.py` |
| Teaching studio | Batch tools, role permissions, form validation | `tests/test_teacher_account.py` |
| Daycare staff and support | Own records, role permissions | `tests/test_staff_accounts.py` |

## Manual check of the admin account

Done once on 28 December 2026. Pages were only opened: nothing was saved and no records were read. The admin login is not stored in CI.

| Check | Result |
|---|---|
| All 14 record lists in `/admin/` open | Pass |
| Adding consent events, privacy requests, orders, payment attempts, refund requests or audit events by hand is blocked (403) | Pass |
| Studio console, support queue, family review and privacy review open | Pass |
| Teaching studio is closed to the admin (403) | Pass |

## Out of scope

- Automated admin tests, and saving data after login.
- Payments, real enrollment and email delivery.
- Load and penetration testing.

## Known limits

- Forms are checked in the browser only. They are never submitted, so server-side validation is not covered.
- Course names and texts come from the live site and can change.
- Tests after login need real test accounts, because the site renders its pages on the server. They run only when the logins are configured.
