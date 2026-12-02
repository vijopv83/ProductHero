# Test strategy

Project: Approval workflow & enterprise design starter | Version: 1.0.0

Execute protected and new browser tests; verify positive, negative, role and theme cases. Review manual accessibility, data/privacy, real business rules and human UAT. Unexecuted tests remain pending.

| id | scenario | expected |
| --- | --- | --- |
| TC-001 | Maker submits valid amount | Pending |
| TC-002 | Invalid amount | Draft; invalid input |
| TC-003 | Approve | Approved |
| TC-004 | Reject with required reason | Pending then Rejected |
| TC-005 | Resubmit | Pending; updated history |
| TC-006 | Role and reset | Disabled actions; clean Draft |
| TC-007 | Design queue and search | Correct rows and statuses; validation; empty state |
| TC-008 | Theme consistency | No overflow; state preserved; theme persisted |
| TC-009 | Audience walkthrough | Correct instructions; links work; theme shared |
