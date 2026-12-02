# Manual test cases

Project: Approval workflow & enterprise design starter | Version: 1.0.0

| id | feature | scenario | precondition | steps | expected |
| --- | --- | --- | --- | --- | --- |
| TC-001 | F-001 | Maker submits valid amount | Maker; Draft | Enter 100; submit | Pending |
| TC-002 | F-001 | Invalid amount | Maker; Draft | Enter 0; submit | Draft; invalid input |
| TC-003 | F-002 | Approve | Pending | Switch Checker; approve | Approved |
| TC-004 | F-002 | Reject with required reason | Pending | Reject blank; enter reason; reject | Pending then Rejected |
| TC-005 | F-003 | Resubmit | Rejected | Switch Maker; enter 125; submit | Pending; updated history |
| TC-006 | F-004 | Role and reset | Draft | Attempt forbidden actions; reset | Disabled actions; clean Draft |
| TC-007 | F-005 | Design queue and search | Seeded queue | Create; filter; cancel; approve; reject; search absent; reset | Correct rows and statuses; validation; empty state |
| TC-008 | F-006 | Theme consistency | Demo pages | Switch three themes and viewport widths; reload | No overflow; state preserved; theme persisted |
| TC-009 | F-007 | Audience walkthrough | Hub | Select five modes; navigate to both demos | Correct instructions; links work; theme shared |
