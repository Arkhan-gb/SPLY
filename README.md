# SPLY — Mathematical & Scientific Discovery System

> **Status:** Phase Zero — research foundations and architecture definition. No executable discovery engine has been implemented yet.

SPLY is a research-oriented computational system intended to investigate mathematical structures and scientific models from observations, data, constraints, and relationships. Its long-term ambition is broader than curve fitting: formulate hypotheses, explore candidate structures, and evaluate them with independent evidence and appropriately rigorous verification.

## Start here

**For any AI agent or new contributor:** read [`AI/START_HERE.md`](AI/START_HERE.md) first. It is the short entry point to the shared project context, operating rules, and collaboration protocol.

Human contributors should then read:
1. [Project Charter](PROJECT_CHARTER.md)
2. [Mathematical Foundations](docs/MATHEMATICAL_FOUNDATIONS.md)
3. [System Architecture](docs/SYSTEM_ARCHITECTURE.md)
4. [Research Roadmap](docs/RESEARCH_ROADMAP.md)
5. [AI collaboration protocol](AI/WORK_PROTOCOL.md)

## Research directions

- Function discovery — first proposed research track.
- Integral discovery.
- Theorem and conjecture discovery.
- Scientific model discovery.
- Geometric, algebraic, and other structural discovery.

These are research directions, not implemented features. The initial engineering effort is deliberately limited to defining a defensible function-discovery experiment before building software.

## Scientific standard

A finite dataset generally admits many explanations. A numerical fit is not a proof; a simple expression is not automatically true; failure to find a candidate is not proof of nonexistence; and fitting observations does not establish a causal scientific model. SPLY must expose assumptions, domains, uncertainty, alternatives, independent tests, and computational cost.

## Repository status

This repository currently contains project definition and collaboration documentation. No engine, API, CLI, or scientific capability should be considered implemented until code and tests exist.

## Contributing

Read [AGENTS.md](AGENTS.md) and the AI work protocol before proposing changes. Preserve traceability: use issues for questions and work proposals, branches and pull requests for changes, and record material decisions in `docs/decisions/`.

## License

No license has been selected yet. Until one is added, do not assume the repository grants permission to reuse, redistribute, or relicense its contents.
