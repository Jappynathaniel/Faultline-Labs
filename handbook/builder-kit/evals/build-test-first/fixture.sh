#!/usr/bin/env bash
set -e
mkdir -p docs/build src/shop tests
cat > docs/build/PLAN.md <<'X'
# Plan

## Current slice
- **Slice:** refund eligibility check
- **Acceptance criteria:**
  - [ ] `is_refund_eligible(delivered_on, today)` returns True up to and including 30 days after delivery
  - [ ] returns False after 30 days
  - [ ] raises ValueError if `today` is before `delivered_on`
- **Tests to add:** tests/test_refunds.py
X
touch src/shop/__init__.py
printf 'def placeholder():\n    return None\n' > src/shop/refunds.py
printf '[project]\nname = "shop"\nversion = "0.1.0"\n' > pyproject.toml
