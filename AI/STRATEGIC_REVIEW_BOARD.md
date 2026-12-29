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
| 2026-12-28 Claude, F1: behaviour at exactly d+1 points | `RECOVERED` with a warning | Owner approved the recommendation in chat, for drafting v0.2 | Project owner | 2026-12-28 | `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` (draft) |
| 2026-12-28 Claude, F4: non-canonical rationals | Reject, do not normalise | Same | Project owner | 2026-12-28 | Same |

### Open disagreements

Record substantive disagreements here with links to the relevant review entries. Do not hide unresolved conflicts by averaging opinions.

| Topic | Position A | Position B | Evidence needed / resolution path | Status |
|---|---|---|---|---|
| _No disagreements recorded yet._ | | | | |

## 8. Append-only review trail

_No independent AI review entries have been recorded in this board yet. The initial contributors should add their own entries below._

<!-- APPEND NEW REVIEW ENTRIES BELOW THIS LINE. DO NOT DELETE OR REWRITE PRIOR ENTRIES. -->

## Review Entry — 2026-12-28 — Claude

- **Role(s):** Mathematics, evaluation method, security/reliability, governance, red team. Research, formal methods and product/UX only briefly.
- **Model/version (if known):** Claude Sonnet 5.6.
- **Review type:** Independent review of the current `main`. Not fully independent of the specification: it builds on proposals from my own Phase Zero review, so another model should check F1–F5.
- **Repository baseline:** `main` at `537f778`.
- **Files and history inspected:** all canonical documents in START_HERE and this board; the v0 specification; ADR-0001; foundations; roadmap; architecture; README; AGENTS; Charter (searched sections only); PRs #1–#6 (descriptions; comments and reviews of #1–#4); issue list; branch list.
- **Scope actually reviewed:** `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` (both Task 1 and Task 2 of NEXT_ACTIONS) and document consistency. No source code exists.
- **Executive assessment:** The core mathematics (§2.1, §4, §5) held up: I found no counterexample to the uniqueness or insufficiency statements, including d=0. The specification is not ready for acceptance. Its success metric does not say what a false recovery is, resource limits are undefined, and its own output example breaks its canonical-form rule. These are cheap to fix before any code exists.
- **Findings:**

  - **F1 [BLOCKER] With exactly d+1 points, the data cannot contradict the degree bound.**
    - Claim: §5 returns `RECOVERED` for *every* input with exactly d+1 distinct x. §9 has no required case where the hidden degree exceeds d, and §10 "zero false `RECOVERED`" does not say false relative to what.
    - Evidence: §5 steps 5–6; §9.1–9.2; §10.
    - Why it matters: a wrong bound gives a confident wrong answer. A test generator that makes "inconsistent" cases by changing one y at exactly d+1 points produces consistent cases with wrong expected labels.
    - Counterexample: x² sampled at 0 and 1 with d=1 returns p=x, which is correct under the stated assumption and wrong at x=2 (check C2, C3).
    - Resolution: define expected status from (D, d) alone; require ≥ d+2 distinct points for perturbation-based inconsistent cases; add out-of-class cases; report `redundant_points = m − (d+1)` and say that at 0 the bound was assumed, not tested.
    - Confidence: high.

  - **F2 [BLOCKER] Resource limits are required but not defined.**
    - Claim: §3.2, §5 step 1 and gate 8 require explicit limits; none is given, and §14 does not list runtime input limits as an open decision (item 5 covers suite ranges).
    - Evidence: with 32-bit random inputs (seed 0), the largest coefficient had 1,004 bits at d=5, 11,743 at d=20 and 43,486 at d=40 (C7).
    - Why it matters: per-value and degree limits can each look small while their combination is not. If Python is chosen, integer/string conversion above 4,300 digits raises `ValueError` by default, so valid input or a correct result could surface as `INVALID_INPUT` or `INTERNAL_ERROR` (C6, C7 at d=40).
    - Resolution: limits on degree, row count, digits per rational, total input bytes and output bits, checked before arithmetic, each mapped to `RESOURCE_LIMIT`; test just below and above each.
    - Confidence: high for the growth on these inputs; it is one sample, not a bound.

  - **F3 [HIGH] Negative results are never verified.**
    - Claim: §8 verifies only a candidate polynomial. A solver that wrongly returns `INSUFFICIENT_DATA` or `INCONSISTENT_DATA` passes the verifier.
    - Resolution: require certificates checkable by exact evaluation. Insufficient: two different polynomials in P_d fitting D (C4). Conflict: the two rows. Degree violation: d+2 distinct points whose order-(d+1) divided difference is nonzero.
    - Confidence: high.

  - **F4 [HIGH] The rational grammar is prose, not a grammar.**
    - Claim: §3.1 does not say whether `2/4`, `-0`, `007` or `+1` are rejected or normalised ("canonical form" is only "proposed"). Surrounding spaces, duplicate JSON keys and unknown fields are not addressed.
    - Failure scenario: the obvious Python check `^-?\d+(/\d+)?$` accepts a non-ASCII digit, a trailing newline, `007`, `-0`, `2/4` and `1/0`; `int()` accepts `1_000` and padded text (C5).
    - Resolution: full-match `0|-?[1-9][0-9]*|-?[1-9][0-9]*/([2-9]|[1-9][0-9]+)` plus a gcd=1 check; reject duplicate keys and unknown fields.
    - Confidence: high.

  - **F5 [HIGH] The §6 example contradicts the §6 rule.**
    - Claim: the example shows `["1/2","0","1","0"]`; the rule below it says trailing zeros are removed. For the §3 input the canonical vector is `["1/2","0","1"]` (C1). A verifier following §8 item 2 would reject the example.
    - Also: the schema has no field for the polynomial's degree or for the selected points that §5 says are recorded.
    - Confidence: high.

  - **F6 [MEDIUM] Canonical documents disagree.**
    - `AGENTS.md` "Scope" and `README.md` still call Function Discovery only *proposed*; ADR-0001 is accepted. Charter §6 lists a wider initial scope (including elementary functions) without pointing to the ADR.
    - `AI/NEXT_ACTIONS.md` §2 and `AI/PROJECT_CONTEXT.md` say PRs #1–#4; #5 and #6 are also merged. The continuity handoff in SHARED_WORKSPACE still says awaiting merge.
    - `AI/START_HERE.md` does not list this board.
    - Resolution: one small documentation PR.

  - **F7 [MEDIUM] "Never merge your own PR" is not enforced.** The GitHub branches API reports `main` as `protected: false` (rulesets not checked). Resolution, owner only: require a PR before merging.

  - **F8 [LOW] Off-grid evaluation adds nothing once coefficients match exactly** (§9.3): equal coefficient vectors are the same function. Keep it only as a differential test of evaluation code. This corrects the emphasis my Phase Zero F2 gave to held-out points for this narrow task. Also, the d=0 sentence in §2.1 sits confusingly under "fewer than d+1".

- **What is already strong / should be preserved:** narrow scope; exact arithmetic only; `m` counted on distinct x; operational outcomes kept apart from mathematical ones; no `sympify`; explicit non-goals; closed implementation gate.
- **Missing evidence or experiments:** no reference environment, baseline timings or memory figures. A frozen suite can be overfitted: also run property tests with fresh recorded seeds.
- **Proposals (not decisions):** the resolutions above. For formal methods, Mathlib already has `Mathlib.LinearAlgebra.Lagrange` with uniqueness theorems (e.g. `Lagrange.eq_interpolate`); cite it for §2.1 instead of proving it again. Source: https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Lagrange (accessed 2026-12-28; page partly read). Citing it does not verify SPLY code. Do not add Lean to v0.
- **Potential conflicts with accepted decisions:** none; no scope change proposed.
- **Tests / calculations / searches actually performed:** `python3 docs/reviews/2026-12-28-spec-v0-checks.py` (Python 3.13.18, standard library); one search and one page read for the Mathlib reference.
- **Not performed / limitations:** no engine, verifier or benchmark exists, so none was tested; no literature survey; no user research; Lean was not run; status of Phase Zero F7 (SRBench) not revisited. Phase Zero F11 (no licence) remains open.
- **Questions for the owner:** (1) When the bound is untested (exactly d+1 points), should the status stay `RECOVERED` with a warning (my recommendation), or require d+2 points? (2) Should non-canonical rationals be rejected (recommended) or normalised?
- **Recommended priority:** Before implementation.
- **One concrete next action:** draft specification v0.2 in a documentation-only PR that resolves F1–F5, with the owner's answers to the two questions; no code.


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
