# Architecture

- **Size:** S / M / L / XL
- **Context:** the system, its users, and the external systems it talks to (C4 level 1)
- **Containers:** the deployable parts and data stores (C4 level 2)

| Layer | Choice at this size | Upgrade trigger (what would make us change it) |
|---|---|---|
| Client | | |
| Edge (auth, limits) | | |
| Application | | |
| Async work | | |
| Data | | |
| Integrations | | |
| AI: orchestration / context / gateway / tools / checks / inference (if any) | | |
| Hosting | | |

- **Planes:** security · observability · delivery · quality: what we do for each at this size
- **Decisions:** links to docs/adr/
