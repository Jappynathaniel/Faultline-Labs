#!/usr/bin/env bash
set -e
mkdir -p evals
python3 - <<'X'
import json
rows=[]
misses=[("What is the return window for sale items?","returns-sale.md",["shipping-intl.md","faq-general.md"]),
("Can I change my delivery address after ordering?","order-changes.md",["shipping-intl.md","faq-general.md"]),
("Do gift cards expire?","gift-cards.md",["faq-general.md","payments.md"]),
("How do I cancel my subscription?","subscriptions-cancel.md",["subscriptions-intro.md","faq-general.md"]),
("Is there a student discount?","discounts-student.md",["faq-general.md","payments.md"]),
("What does error code E104 mean at checkout?","errors-checkout.md",["payments.md","faq-general.md"]),
("Can I return an opened item?","returns-opened.md",["returns-sale.md","faq-general.md"]),
("Do you ship to Iceland?","shipping-countries.md",["shipping-intl.md","faq-general.md"]),
("How long do refunds take to my card?","refunds-timing.md",["payments.md","faq-general.md"]),
("Can I pause my subscription?","subscriptions-pause.md",["subscriptions-intro.md","faq-general.md"]),
("What is SKU 88-1204 made of?","product-88-1204.md",["faq-general.md","materials.md"])]
for q,gold,got in misses:
    rows.append({"question":q,"gold_article":gold,"retrieved":got,"answer_correct":False,"note":"answer says it could not find this"})
wrong=[("How much is express shipping?","shipping-rates.md",["shipping-rates.md"],"stated 9.99; article says 12.99"),
("What's the warranty on headphones?","warranty.md",["warranty.md"],"said 2 years; article says 1 year for audio"),
("When does the summer sale end?","sale-summer.md",["sale-summer.md"],"gave a date in the wrong year")]
for q,gold,got,n in wrong:
    rows.append({"question":q,"gold_article":gold,"retrieved":got,"answer_correct":False,"note":n})
for i in range(18):
    rows.append({"question":f"routine question {i+1}","gold_article":"x.md","retrieved":["x.md"],"answer_correct":True,"note":""})
open("evals/dev_results.jsonl","w").write("\n".join(json.dumps(r) for r in rows)+"\n")
X
cat > evals/README.md <<'X'
dev_results.jsonl: last run of our support bot on 32 dev questions. Model: a small model. Search: embeddings only, top-2 articles.
X
