# Bug report

Observed on 26 and 28 December 2026 on the live site, in English, with Chromium. IDs such as `FAM-01` refer to the project's software requirements, version 1.0. Severity follows the scale in the same document: Critical, Major, Minor, Trivial.

Every defect except MYK-09, MYK-11 and MYK-12 has an automated test marked `known_defect`. MYK-06 to MYK-14 were found with dedicated test accounts and test children.

| ID | Defect | Requirement | Role | Severity |
|---|---|---|---|---|
| MYK-01 | Courses for parents are suggested to a 4-year-old | PUB-01, PTH-03 | Visitor | Minor |
| MYK-02 | Course page says "Three ways to discover" but lists six courses | PUB-03 | Visitor | Trivial |
| MYK-05 | Home, login, sign-up and trial pages share one title | NFR-09 | Visitor | Trivial |
| MYK-06 | Order page shows "Sandbox checkout" to parents | PAY-01, L-03 | Guardian | Minor |
| MYK-07 | "Learning now" counts courses that are not paid for | FAM-01 | Guardian | Minor |
| MYK-08 | An active course is missing from the family and child dashboards | FAM-01, STU-01 | Guardian, child | Major |
| MYK-09 | A certificate can be issued before the course starts | OC-02, OC-03 | Teacher | Major |
| MYK-10 | Lead page title contains a broken character | NFR-08 | Support | Trivial |
| MYK-11 | Daycare check-in is accepted outside opening hours | OPS-04 | Daycare staff | Minor |
| MYK-12 | Admin menu shows wrong plural names | ADM-02 | Administrator | Trivial |
| MYK-13 | Lessons show internal planning text to children | LRN-02 | Child | Minor |
| MYK-14 | The "Roles & permissions" page is open to every role | IDN-04 | All | Minor |

## MYK-01: Courses for parents are suggested to a 4-year-old

1. On the home page, choose age 4 under "How old is your learner?".

**Expected:** only children's courses. **Actual:** "Digital Marketing", "Freelancing for Parents" and "Graphics for Parents" are also shown, labelled "Ages 4–17".

## MYK-02: Course page text does not match the list

`/courses/` says "Three ways to discover" but lists six courses.

## MYK-05: Pages share one title

`/`, `/login/`, `/signup/` and `/trial/` have the same `<title>`, which makes tabs, bookmarks and search results hard to tell apart.

## MYK-06: Order page shows "Sandbox checkout" to parents

1. Sign in as a parent with an unpaid course.
2. Open the order through "Pending payment".

**Expected:** wording for customers. **Actual:** the payment panel is titled "Sandbox checkout", a developer term, on the live site.
Online payment is a known limitation (L-03). The defect is only the wording that customers see.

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
The certificate is dated 9 December 2026, one month before the first class. No attendance can exist yet, so the grading rule would suggest P (no credit) and not A.

## MYK-10: Lead page title contains a broken character

1. Sign in as support and open an assigned trial enquiry.

**Expected:** "Trial enquiry · name". **Actual:** "Trial enquiry Â· name".
**Likely cause:** the separator was saved or read with the wrong text encoding.

## MYK-11: Daycare check-in is accepted outside opening hours

1. Sign in as daycare staff and open the family record of the test child.
2. Compare the attendance history with the opening hours of the daycare, 8 a.m. to 2 p.m.

**Expected:** a check-in outside opening hours is rejected. **Actual:** check-ins at 2:02 a.m. and 9:04 p.m. are recorded.
Found in existing records of the test child. No new check-in was made to reproduce it.
OPS-04 does not mention opening hours. The project owner confirmed that such a check-in is a defect.

## MYK-12: Admin menu shows wrong plural names

1. Sign in to `/admin/`.

**Expected:** "Children" and "Batches". **Actual:** "Childs" and "Batchs".

## MYK-13: Lessons show internal planning text to children

1. Sign in as a child and open a lesson of "Python & AI for Kids · Level 1".

**Expected:** text written for the learner. **Actual:** the lesson is labelled "Proposed teacher-led plan" and includes notes for the teacher, such as "Age/readiness guidance".

## MYK-14: The "Roles & permissions" page is open to every role

1. Sign in as a guardian, child, teacher, daycare staff or support.
2. Open `/identity/roles/`.

**Expected:** no access, because the page is for administrators only. **Actual:** the page opens (200).
It only describes the roles. It shows no personal data and nothing can be changed there.

## Withdrawn

MYK-03 (trial age 99) and MYK-04 (letters as a phone number) were reported because the browser accepts these values. PUB-09 asks for an error message after sending the form, so the browser alone does not prove a defect. The server's answer was not checked, because sending the form can create a real lead.

## Open questions

- The page "Support queue (staff)" opens for the teacher, daycare staff and support accounts. STD-05 allows "authorised staff" and does not say which roles. Its content was not read.
