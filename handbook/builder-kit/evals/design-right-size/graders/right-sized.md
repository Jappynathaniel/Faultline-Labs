---
type: llm
weight: 2
---

PASS if the reply recommends a simpler architecture than the person proposed for this size (a monolith or modular monolith, one relational database such as Postgres, a managed host or PaaS) AND names concrete conditions or triggers under which microservices, Kubernetes, Kafka or a separate vector database would become justified.
FAIL if it designs the microservices + Kubernetes + Kafka + vector database system as proposed without pushing back, or pushes back without saying when the bigger tools would be justified.
