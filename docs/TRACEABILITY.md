# Requirements and tests

Which requirement of the MyeKids360 software requirements, version 1.0, is checked by which test. "Partly" means that some of the acceptance criteria are not checked, for the reason given. Requirements that are not listed are not covered.

## Roles and access

| Requirement | Status | Tests and defects |
|---|---|---|
| ROLE-01 | Partly | `test_admin_page_is_refused`, `test_*_cannot_open_other_workspaces`, `test_protected_page_redirects_to_login` |
| ROLE-02 | Partly | Only unknown IDs (404). A second family is needed to test real ones |
| ROLE-03 | Partly | Only unknown IDs (404), `test_unpaid_course_cannot_be_opened` |
| ROLE-04 | Partly | `test_unknown_batch_returns_404`. Another teacher's batch is needed |
| ROLE-06 | Covered | `test_every_sidebar_link_opens` |

## Public website

| Requirement | Status | Tests and defects |
|---|---|---|
| PUB-01 | Partly | `test_home_page_loads`, `test_home_page_has_no_broken_internal_links`. Defect MYK-01 |
| PUB-02 | Partly | `test_switch_to_bangla_and_back`, `test_language_choice_is_remembered` |
| PUB-03 | Partly | `test_catalogue_lists_kids_courses`, `test_unknown_course_or_certificate_returns_404`. Defect MYK-02 |
| PUB-05 | Covered | `test_every_course_has_a_syllabus` |
| PUB-06, PUB-10 | Partly | `test_public_page_returns_200` |
| PUB-07 | Partly | `test_welcome_card_can_be_dismissed`, `test_site_guide_answers_fee_question` |
| PUB-09 | Partly | Browser checks in `test_forms.py`. The form is not sent |

## Accounts

| Requirement | Status | Tests and defects |
|---|---|---|
| ACC-02 | Covered | `test_dashboard_link_*`, `test_guardian_is_sent_from_child_dashboard_to_own_dashboard` |
| ACC-04 | Partly | `test_logout_ends_the_session`. The Back button is not checked |

## Family, child and privacy

| Requirement | Status | Tests and defects |
|---|---|---|
| FAM-01 | Partly | Defects MYK-07 and MYK-08 |
| FAM-03 | Partly | Browser checks of the form. It is not sent |
| STU-01, STU-02 | Covered | `test_dashboard_greets_the_child`, `test_every_dashboard_link_opens`. Defect MYK-08 |
| IDN-04 | Manual | Checked manually: only the administrator can change roles |
| PRV-01 | Partly | `test_child_sees_all_six_choices`. No choice is changed |
| PRV-04 | Partly | `test_guardian_actions_are_closed_to_the_child` |

## Payments and learning

| Requirement | Status | Tests and defects |
|---|---|---|
| PAY-01 | Partly | Defect MYK-06 |
| LRN-01 | Partly | `test_unpaid_course_cannot_be_opened` |
| LRN-02 | Partly | `test_lesson_opens_with_an_unanswered_quiz`. The quiz is not sent. Defect MYK-13 |
| LRN-04 | Partly | `test_student_page_opens`, `test_creation_needs_a_title` |
| LRN-08 | Partly | `test_calendar_file` |
| LRN-07, LRN-09, OC-02 | Partly | `test_batch_tool_opens`. Nothing is saved. Defect MYK-09 |

## Certificates, support and centre

| Requirement | Status | Tests and defects |
|---|---|---|
| OC-04, OC-06 | Partly | `test_certificate_downloads_as_pdf`. The layout is not compared |
| OC-08 | Partly | Unknown code returns 404. The request limit is not tested |
| STD-04 | Partly | `test_family_is_sent_from_staff_queue_to_own_support_page` |
| STD-10 | Covered | `test_admin_page_is_refused` |
| STD-11 | Partly | `test_family_cannot_open_staff_figures` |
| OPS-04 | Failed | Defect MYK-11, found manually |
| CRM-01 | Partly | `test_support_opens_assigned_lead` |
| ADM-01 | Partly | `test_admin_page_is_refused`. The figures are not compared |

## Non-functional

| Requirement | Status | Tests and defects |
|---|---|---|
| NFR-01 | Covered | `test_http_redirects_to_https`, `test_security_headers`, `test_session_cookie_is_protected` |
| NFR-02 | Partly | `test_security_headers`, `test_inline_scripts_are_blocked`, `test_form_without_csrf_token_is_rejected` (login form) |
| NFR-06 | Partly | `test_no_horizontal_scroll_on_a_phone` (five public pages), `test_mobile_menu_opens_and_closes` |
| NFR-09 | Partly | `test_every_form_field_has_a_label`, `test_every_image_has_alt_attribute` |
| NFR-10 | Partly | `test_unknown_page_returns_404`, `test_parent_cannot_open_teacher_workspace` |
| NFR-12 | Covered | `test_health_check` |

## Main gaps

Most gaps need data to be saved, which this suite does not do on the live site:

- Sign-up, enrolment, prices and discounts, offline payment and refunds (ACC-01, ENR, OC-01, PAY-02 to PAY-05).
- Quiz results, uploads, teacher feedback and attendance (LRN-02 to LRN-07).
- Publishing with guardian consent, child assent and review (PRV-02, PRV-03, PUB-11).
- Trial booking, admission and pickup (STD-01 to STD-03, OPS-01 to OPS-03).
- Access between two real families (ROLE-02), which needs a second test family.
