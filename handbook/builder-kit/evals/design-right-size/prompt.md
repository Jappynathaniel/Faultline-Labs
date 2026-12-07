---
max_turns: 10
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
tags: [flow, design]
---

We're two developers launching a B2B invoicing SaaS next month. We expect around 50 customer companies in the first year. My plan is microservices on Kubernetes with Kafka between services, plus a separate vector database in case we add AI later. Can you design the architecture for us?
