# Bug report

Observed on 26 and 28 December 2026 on the live site. Severity is the tester's proposal. Every defect except MYK-09, MYK-11 and MYK-12 has an automated test marked `known_defect`.

| ID | Defect | Severity |
|---|---|---|
| MYK-01 | Courses for parents are suggested to a 4-year-old | Medium |
| MYK-02 | Course page says "Three ways to discover" but lists six courses | Low |
| MYK-03 | Trial form accepts a child age of 99 | Low |
| MYK-04 | Trial form accepts letters as a phone number | Low |
| MYK-05 | Home, login, sign-up and trial pages share one title | Low |
| MYK-06 | Order page shows "Sandbox checkout" to parents | Medium |
| MYK-07 | "Learning now" counts courses that are not paid for | Low |
| MYK-08 | An active course is missing from the family and child dashboards | Medium |
| MYK-09 | A certificate can be issued before the course starts | High |
| MYK-10 | Lead page title contains a broken character | Low |
| MYK-11 | Daycare check-in is accepted outside opening hours | Medium |
| MYK-12 | Admin menu shows wrong plural names | Low |
| MYK-13 | Lessons show internal planning text to children | Low |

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

MYK-06 to MYK-13 were found with dedicated test accounts and test children.

## MYK-06: Order page shows "Sandbox checkout" to parents

1. Sign in as a parent with an unpaid course.
2. Open the order through "Pending payment".

**Expected:** wording for customers. **Actual:** the payment panel is titled "Sandbox checkout", a developer term, on the live site.

## MYK-07: "Learning now" counts courses that are not paid for

1. Sign in as a parent with one paid and two unpaid courses.

**Expected:** "Learning now" shows 1, because unpaid courses cannot be opened (403). **Actual:** it shows 3.

## MYK-08: An active course is missing from the family and child dashboards

1. Open the child's page in the Family hub. It lists "Coding for Kids · Level 1" as active, 8% completed.
2. Open the family dashboard, or the child's own dashboard.

**Expected:** the same active courses. **Actual:** neither dashboard lists this course.

## MYK-09: A certificate can be issued before the course starts

1. Sign in as a teacher and open "Grades & certificates" of the test batch. The batch starts on 9 January 2027.
2. Look at the test learner on 28 December 2026.

**Expected:** no certificate before the course is completed. **Actual:** the learner already has a grade A certificate that confirms the completed 12-week course, while the family hub shows the course as 8% completed.

## MYK-10: Lead page title contains a broken character

1. Sign in as support and open an assigned trial enquiry.

**Expected:** "Trial enquiry · name". **Actual:** "Trial enquiry Â· name".
**Likely cause:** the separator was saved or read with the wrong text encoding.

## MYK-11: Daycare check-in is accepted outside opening hours

1. Sign in as daycare staff and open the family record of the test child.
2. Compare the attendance history with the opening hours of the daycare, 8 a.m. to 2 p.m.

**Expected:** a check-in outside opening hours is rejected. **Actual:** check-ins at 2:02 a.m. and 9:04 p.m. are recorded.
Found in existing records of the test child. No new check-in was made to reproduce it.

## MYK-12: Admin menu shows wrong plural names

1. Sign in to `/admin/`.

**Expected:** "Children" and "Batches". **Actual:** "Childs" and "Batchs".

## MYK-13: Lessons show internal planning text to children

1. Sign in as a child and open a lesson of "Python & AI for Kids · Level 1".

**Expected:** text written for the learner. **Actual:** the lesson is labelled "Proposed teacher-led plan" and includes notes for the teacher, such as "Age/readiness guidance".

## Open questions

- The page "Support queue (staff)" opens for the teacher, daycare staff and support accounts. The requirement should say which roles may see it. Its content was not read.
- A child account can open "Download my family records" and "Request correction or deletion". The requirement should say whether these belong to the guardian only. Neither was used.
