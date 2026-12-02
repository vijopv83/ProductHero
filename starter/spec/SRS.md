# Software requirements

Project: Approval workflow & enterprise design starter | Version: 1.0.0

| id | text | status |
| --- | --- | --- |
| REQ-001 | Maker submits a positive amount for review | example baseline |
| REQ-002 | Checker approves or rejects a pending request; rejection needs a reason | example baseline |
| REQ-003 | Maker corrects and resubmits a rejected request | example baseline |
| REQ-004 | Role restrictions and reset preserve a repeatable walkthrough | example baseline |
| REQ-005 | Design lab supports request validation, filtering, review decisions, timeline and reset | example baseline |
| REQ-006 | Three themes preserve behavior and state; theme preference persists; responsive layouts | example baseline |
| REQ-007 | Five audience walkthroughs and relative navigation to both demos | example baseline |

## Business rules
| id | text | feature |
| --- | --- | --- |
| BR-001 | Only Maker can submit a positive amount while Draft or Rejected. | F-001 |
| BR-002 | Only Checker can approve or reject Pending; rejection requires a reason. | F-002 |
| BR-003 | Rejected request can be corrected and resubmitted; reset restores seed state. | F-003 |

## Workflow
Draft → Pending → Approved or Rejected → Pending (resubmit)

## Field dictionary
- Amount: INR, positive decimal with up to two places
- Role: Maker or Checker (simulated)
- Rejection reason: required when rejecting

## Nonfunctional requirements
- Target WCAG 2.2 AA; verify manually and with tools
- 360/768/1440 px without page overflow
- Relative assets; no production data or runtime CDN
