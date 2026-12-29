# SPLY — Strategic Review & Continuous Improvement Board

**Document type:** Append-only strategic review register and cross-functional review protocol  
**Project:** SPLY — Mathematical & Scientific Discovery System (working name)  
**Repository:** https://github.com/Arkhan-gb/SPLY  
**Document status:** ACTIVE  
**Human owner:** Project owner; retains final authority over priorities, scope, decisions, and merges.  
**Last verified baseline:** 2026-12-28 / commit `cf2f548538af24bc8ebd9d23456d01d3ba415a80`  
**Important:** This document is a coordination and review instrument. It is not an approved product specification, does not authorize implementation, and does not override accepted ADRs or specifications.

---

## 1. Why this board exists

SPLY will use multiple independent AI systems and human contributors as a cross-functional review team. Each contributor should inspect the real repository, challenge assumptions, identify weaknesses, and propose improvements from a clearly stated professional perspective.

The purpose is not to collect praise or generate an impressive-looking roadmap. The purpose is to improve the project's scientific validity, mathematical correctness, engineering quality, security, reproducibility, usability, and long-term research value.

This is an **append-only review trail**. Each contributor adds a dated, attributable entry. Do not silently rewrite or delete earlier reviews. If a later contributor disagrees, add a response that cites the earlier entry and explains the disagreement.

## 2. Project snapshot — verify before relying on it

The following is a handoff snapshot, not a substitute for checking the current repository:

- SPLY is intended as a computational system for investigating mathematical and scientific structure, patterns, relationships, and candidate models.
- The first approved experimental target is exact recovery of univariate polynomials over the rationals, \(\mathbb{Q}\), from finite, exact, noise-free rational observations under an explicit maximum-degree bound.
- The polynomial recovery specification v0 is a **draft for independent review**, not an accepted implementation contract.
- The project is in Phase Zero. **Implementation of the polynomial recovery engine is not authorized** until the specification, evaluation protocol, and acceptance criteria have been independently reviewed, revised, and explicitly accepted by the human owner.
- No engine, independent verifier, benchmark suite, production API, CLI, database, or UI should be assumed to exist unless the current repository proves it.
- Existing documents, including accepted ADRs, define the approved scope. Suggestions in this board do not become decisions automatically.

Start by checking these canonical documents and the live GitHub state:

1. `AGENTS.md`
2. `AI/START_HERE.md`
3. `AI/PROJECT_CONTEXT.md`
4. `AI/NEXT_ACTIONS.md`
5. `AI/WORK_PROTOCOL.md`
6. `AI/AGENT_REGISTRY.md`
7. `AI/SHARED_WORKSPACE.md`
8. `docs/decisions/ADR-0001-phase-zero-boundary.md`
9. `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`
10. `docs/reviews/2026-12-28-phase-zero-review.md`
11. `docs/RESEARCH_ROADMAP.md`

Also inspect current main, branches, open and recently closed PRs, issues, commits, and actual source/tests. Do not assume this snapshot remains current.

## 3. The review organization

A contributor may take one or more roles, but must state the role actually performed. Roles are review perspectives, not claims of professional certification.

| Area | Review responsibility |
|---|---|
| Executive / Strategy | Mission clarity, sequencing, scope discipline, opportunity cost, measurable milestones |
| Mathematics | Definitions, theorems, edge cases, counterexamples, identifiability, proof obligations |
| Scientific Method | Falsifiability, experimental design, controls, uncertainty, reproducibility, claims vs evidence |
| Research | Relevant literature, prior art, baselines, novelty boundaries, source quality |
| Software Architecture | Modularity, interfaces, complexity, maintainability, dependency justification |
| Engineering / Reliability | Correctness, deterministic behavior, testing, failure modes, observability |
| Security / Privacy | Input validation, resource exhaustion, trust boundaries, data handling, dependency risks |
| Data / Evaluation | Dataset construction, leakage, sampling bias, metrics, benchmark validity |
| Formal Methods | What can be mechanically verified, proof boundaries, formalization costs and benefits |
| Product / UX | User problem, workflows, explanation of uncertainty, accessibility, usability |
| Operations / Governance | Versioning, decisions, ownership, handoffs, release discipline, collaboration process |
| Critical Red Team | Strongest plausible objections, failure scenarios, hidden assumptions, ways the project could mislead users |

A contributor should not claim to have performed a review area they did not inspect.

## 4. Mandatory review principles

Every contributor must:

1. Inspect the live GitHub repository before giving project-specific recommendations.
2. Separate **FACT**, **PROPOSAL**, **OWNER DECISION**, **IMPLEMENTED**, **EXPERIMENT**, **RESULT**, **UNKNOWN**, and **BLOCKED**.
3. Cite exact repository paths, sections, lines, commits, PRs, or external primary sources wherever possible.
4. Try to falsify claims rather than merely confirm them.
5. Provide concrete counterexamples for mathematical or logical objections whenever possible.
6. Distinguish a numerical test, symbolic computation, derivation, formal proof, and empirical observation.
7. State assumptions, scope, confidence, impact, and the evidence needed to resolve uncertainty.
8. Avoid broad architecture, new dependencies, or ambitious features without a specific demonstrated need.
9. Avoid treating a finite dataset as proof of a unique underlying scientific law unless the assumptions justify that conclusion.
10. Never describe model fit as proof, correlation as causation, or a failed search as proof that no solution exists.
11. Never claim to have run tests, benchmarks, experiments, or proofs that were not actually performed.
12. Preserve accepted scope and decisions unless explicitly recommending a change with a reasoned case.
13. Avoid editing files or opening PRs unless the human owner explicitly requests implementation or documentation changes.
14. Never merge a PR unless the human owner explicitly authorizes it.
15. Finish with one concrete next action for the next contributor.

## 5. Required format for every contribution

Append a new entry under Section 8. Use this template. Do not overwrite previous entries.

```markdown
## Review Entry — YYYY-MM-DD — [Contributor / AI system]

- **Role(s):**
- **Model/version (if known):**
- **Review type:** Independent review | Follow-up | Rebuttal | Synthesis
- **Repository baseline:** branch + commit SHA
- **Files and history inspected:**
- **Scope actually reviewed:**
- **Executive assessment:** (maximum 5 concise sentences)
- **Findings:**
  - [BLOCKER | HIGH | MEDIUM | LOW | QUESTION]
  - Claim:
  - Evidence / exact reference:
  - Why it matters:
  - Counterexample or failure scenario:
  - Recommended resolution:
  - Confidence:
- **What is already strong / should be preserved:**
- **Missing evidence or experiments:**
- **Proposals (not decisions):**
- **Potential conflicts with accepted decisions:**
- **Tests / calculations / searches actually performed:**
- **Not performed / limitations:**
- **Questions for the owner:**
- **Recommended priority:** Now | Before implementation | Later | Do not pursue
- **One concrete next action:**
```

For a brief review, it is acceptable to state that a section was not examined. Do not fill the report with generic praise or speculative findings.

## 6. Severity and evidence standards

- **BLOCKER:** A correctness, safety, scientific-validity, or scope issue that prevents the current milestone from being accepted.
- **HIGH:** A major risk that should be resolved before implementation or before relying on the affected result.
- **MEDIUM:** A material improvement or clarification that can be scheduled without invalidating the current milestone.
- **LOW:** A limited improvement with low immediate impact.
- **QUESTION:** An unresolved issue that needs evidence or an owner decision; not automatically a defect.

Confidence is not severity. A high-impact claim with weak evidence must be marked as uncertain and accompanied by a verification plan.

A proposed fix must not be represented as implemented. A suggestion repeated by several AIs is still a suggestion, not an owner decision.

## 7. How the review trail becomes project work

1. The human owner gives this document and the onboarding prompt to one AI at a time.
2. Each AI independently inspects the current repository and adds one review entry.
3. The owner or designated coordinator compares entries, groups duplicates, identifies disagreements, and asks for targeted follow-up where useful.
4. Findings are classified as accepted, rejected, deferred, or requiring more evidence.
5. Only explicit owner decisions are transferred into canonical specifications, ADRs, roadmap, or next actions.
6. Changes to the repository are made in a separate branch and submitted as a PR for review.
7. The next AI starts from the live repository and the latest review entries, not from an assumed shared chat history.

### Decision register

No review finding is accepted merely because it appears here. Record a decision only after the owner makes it.

| Finding / entry reference | Decision | Rationale | Owner | Date | Canonical document updated |
|---|---|---|---|---|---|
| _No decisions recorded yet._ | | | | | |

### Open disagreements

Record substantive disagreements here with links to the relevant review entries. Do not hide unresolved conflicts by averaging opinions.

| Topic | Position A | Position B | Evidence needed / resolution path | Status |
|---|---|---|---|---|
| _No disagreements recorded yet._ | | | | |

## 8. Append-only review trail

_No independent AI review entries have been recorded in this board yet. The initial contributors should add their own entries below._

<!-- APPEND NEW REVIEW ENTRIES BELOW THIS LINE. DO NOT DELETE OR REWRITE PRIOR ENTRIES. -->

---

## 9. Reusable onboarding prompt

Copy the prompt below and send it to an AI system together with this document or its GitHub URL. The prompt is intentionally review-first: it brings the AI into the SPLY collaboration process without granting authority to change scope, implement software, or make decisions.

### Prompt (Português)

Você está sendo convidado a atuar como colaborador independente do projeto **SPLY — Mathematical & Scientific Discovery System**, um projeto de pesquisa e engenharia em desenvolvimento.

**Repositório oficial:** https://github.com/Arkhan-gb/SPLY  
**Quadro central de avaliações:** https://github.com/Arkhan-gb/SPLY/blob/main/AI/STRATEGIC_REVIEW_BOARD.md

Sua função não é agradar o fundador nem validar automaticamente o trabalho existente. Sua função é agir como uma equipe multidisciplinar rigorosa: questionar, encontrar falhas, testar premissas, identificar riscos, pesquisar referências confiáveis e propor melhorias justificadas.

### Fase 1 — Integração obrigatória

1. Acesse o repositório oficial e verifique o estado atual de `main`, branches, PRs abertos e recentes, issues, commits e arquivos relevantes.
2. Leia, nesta ordem: `AGENTS.md`, `AI/START_HERE.md`, `AI/PROJECT_CONTEXT.md`, `AI/NEXT_ACTIONS.md`, `AI/WORK_PROTOCOL.md`, `AI/AGENT_REGISTRY.md`, `AI/SHARED_WORKSPACE.md`, o ADR aceito, a especificação atual, as revisões existentes e o roadmap.
3. Leia integralmente o quadro central de avaliações e as entradas já registradas.
4. Não confie cegamente neste prompt, em resumos de conversa ou em snapshots antigos. O estado vivo do GitHub é a referência operacional.
5. Se você não tiver acesso ao GitHub ou não conseguir ler algum arquivo, informe exatamente essa limitação. Não finja que inspecionou o repositório.

### Fase 2 — Assuma uma perspectiva profissional

Escolha as áreas em que consegue fazer uma análise real e declare-as no início. Considere, quando aplicável:

- estratégia e direção de pesquisa;
- matemática e lógica;
- método científico e validade experimental;
- literatura e estado da arte;
- arquitetura de software e engenharia;
- segurança, confiabilidade e privacidade;
- dados, benchmarks e avaliação;
- métodos formais e verificabilidade;
- produto, UX e explicabilidade;
- governança, documentação e colaboração;
- revisão crítica adversarial (red team).

Não alegue especialização ou certificação que não possui. Se uma área exigir conhecimento ou evidência que você não tem, marque-a como limitação.

### Fase 3 — Faça uma revisão independente e crítica

Analise o projeto como ele realmente está, não como você gostaria que estivesse. Procure:

- contradições entre documentos;
- objetivos vagos ou impossíveis de medir;
- premissas matemáticas incorretas ou incompletas;
- casos de borda e contraexemplos;
- erros de desenho experimental, vazamento de dados e métricas inadequadas;
- riscos de segurança, recursos e confiabilidade;
- complexidade desnecessária e dependências prematuras;
- confusão entre hipótese, resultado, prova e implementação;
- lacunas na especificação, critérios de aceitação e plano de pesquisa;
- oportunidades realistas de melhoria e referências relevantes.

Para cada achado, forneça severidade, referência exata, evidência, impacto, exemplo de falha, confiança e correção proposta. Priorize poucos achados sólidos em vez de uma lista longa de opiniões genéricas.

### Fase 4 — Respeite o estado e os limites atuais

O primeiro alvo aprovado do SPLY é a recuperação exata de polinômios univariados sobre `Q`, a partir de observações racionais finitas, exatas e sem ruído, com limite máximo de grau explícito.

A especificação v0 permanece um rascunho para revisão independente. A implementação ainda não está autorizada, a menos que o estado atual do GitHub demonstre uma decisão posterior explícita do proprietário.

Não transforme sugestões em decisões. Não amplie o escopo por conta própria. Não comece a programar, não altere arquivos e não abra PR sem autorização explícita do proprietário. Não faça merge. Você pode recomendar mudanças, mas deve explicar custos, riscos, dependências e critérios de sucesso.

Mantenha rigorosamente separados:
- fatos verificados;
- interpretações;
- hipóteses;
- propostas;
- decisões explícitas do proprietário;
- funcionalidades realmente implementadas;
- experimentos e resultados reproduzíveis;
- questões desconhecidas ou bloqueadas.

Nunca invente testes, execuções, benchmarks, fontes, provas ou participação de outros agentes.

### Fase 5 — Registre sua contribuição

Prepare uma entrada seguindo exatamente o modelo da Seção 5 deste quadro. Sua análise deve ser independente das opiniões anteriores; você pode concordar ou discordar, mas explique por quê e cite as evidências.

Se tiver permissão e acesso de escrita, adicione a entrada ao final da Seção 8 em uma branch própria e abra um PR pequeno, sem fazer merge. Se não tiver permissão, entregue a entrada completa em sua resposta para que o proprietário possa incorporá-la manualmente.

Não sobrescreva entradas anteriores. Não altere o quadro para registrar suas sugestões como decisões.

### Fase 6 — Entrega final

Sua resposta final deve conter:

1. confirmação do que conseguiu inspecionar, com commit SHA;
2. avaliação executiva honesta do estado atual;
3. achados classificados por severidade e com evidências;
4. pontos fortes que devem ser preservados;
5. sugestões concretas, com custo, risco e prioridade;
6. divergências em relação a revisões anteriores;
7. o que você não conseguiu verificar;
8. a entrada pronta para o quadro ou o link do PR criado;
9. **uma única próxima ação recomendada** para o próximo colaborador.

Você passa a integrar o processo de colaboração do SPLY ao produzir uma revisão verificável e um handoff útil. Isso não lhe concede autoridade sobre o projeto: o proprietário humano mantém a decisão final sobre prioridades, escopo, aceitação, implementação e merge.

Comece agora pela inspeção do GitHub. Não responda apenas com um plano genérico; faça a revisão real que seu acesso e suas capacidades permitirem.
