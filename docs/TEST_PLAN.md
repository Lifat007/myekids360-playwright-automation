# Test plan

## Scope

Public pages and forms that can be tested without an account.

| Area | Technique | File |
|---|---|---|
| Home and navigation | Functional, boundary values (ages 4, 6, 7, 17) | `tests/test_home.py` |
| Courses | Filter combinations, boundary values (3/4, 6/7, 17/18) | `tests/test_courses.py` |
| Login and trial form | Required fields, invalid input | `tests/test_forms.py` |
| HTTP | Status codes, login redirects, headers, links | `tests/test_http.py` |

## Out of scope

- Areas behind login (family hub, portfolio, schedule): these need a test account.
- Payments, real enrollment and email delivery.
- Load and penetration testing.

## Known limits

- Forms are checked in the browser only. They are never submitted, so server-side validation is not covered.
- Course names and texts come from the live site and can change.
