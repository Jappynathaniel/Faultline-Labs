---
doc_id: SYN-MULE-2026
title: Mule Account Detection Playbook
version: 2026.2
effective_from: 2026-05-01
effective_to: 
supersedes: 
access_groups: fraud-ops
synthetic: true
---
SYNTHETIC DOCUMENT for testing. RESTRICTED: fraud operations only.
## 1. Velocity trigger
Raise a mule alert when an account opened less than 6 months ago receives 10 or more inward UPI credits from distinct remitters within 24 hours.
## 2. Debit freeze authority
A fraud analyst may place a temporary debit freeze for up to 72 hours pending review. Extension beyond 72 hours requires the Chief of Fraud Risk.
## 3. Do not alert the customer
Staff must not tell the customer that a mule alert has been raised.
