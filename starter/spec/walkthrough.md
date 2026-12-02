# Walkthrough and UAT

Project: Approval workflow & enterprise design starter | Version: 1.0.0

Open site/index.html. Select Client, Developer, Tester, Training or Product manager. Use the approval workflow with synthetic values; reset between tasks. The design lab is a separate component demonstration.

## UAT scenarios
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

Human signoff: pending.
