# Bug report

Observed on 26 December 2026 on the live site. Severity is the tester's proposal. Every defect has an automated test marked `known_defect`.

| ID | Defect | Severity |
|---|---|---|
| MYK-01 | Courses for parents are suggested to a 4-year-old | Medium |
| MYK-02 | Course page says "Three ways to discover" but lists six courses | Low |
| MYK-03 | Trial form accepts a child age of 99 | Low |
| MYK-04 | Trial form accepts letters as a phone number | Low |
| MYK-05 | Home, login, sign-up and trial pages share one title | Low |

## MYK-01: Courses for parents are suggested to a 4-year-old

1. On the home page, choose age 4 under "How old is your learner?".

**Expected:** only children's courses. **Actual:** "Digital Marketing", "Freelancing for Parents" and "Graphics for Parents" are also shown, labelled "Ages 4–17".

## MYK-02: Course page text does not match the list

`/courses/` says "Three ways to discover" but lists six courses.

## MYK-03: Trial form accepts a child age of 99

The age field on the trial form has a minimum of 0 and no maximum. The site states ages 4–17, and the course filter enforces that range.
Only browser validation was checked. The form was not submitted.

## MYK-04: Trial form accepts letters as a phone number

The value `abcxyz` passes browser validation. The form was not submitted.

## MYK-05: Pages share one title

`/`, `/login/`, `/signup/` and `/trial/` have the same `<title>`, which makes tabs, bookmarks and search results hard to tell apart.
