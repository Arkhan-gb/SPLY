# Shared AI Workspace and Handoffs

Asynchronous handoff log, not a live chat room. Append dated entries; do not erase another contributor's entry. Keep notes evidence-based and useful. The current operational task is maintained in `AI/NEXT_ACTIONS.md`.

---

## 2026-12-28 — Initial repository inspection and documentation foundation
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Role:** Repository inspection and Phase Zero documentation setup.
- **Status:** Documentation proposal created on a review branch; owner review required.
- **Inspected:** `README.md`, `PROJECT_CHARTER.md`, repository root, repository metadata.
- **Findings:** README initially contained only a title. Charter was a substantive v0.1 Phase Zero draft. No source code or implementation directories appeared in the root listing.
- **Files in proposed documentation set:** README, AGENTS, AI entry point/context/protocol/registry/workspace, mathematical foundations, architecture, roadmap, ADR, .gitignore.
- **Tests/experiments:** No software tests or mathematical experiments run; documentation-only changes.
- **Open items:** Owner review and merge; review Charter and proposed architecture/research sequence.
- **Next action:** Review Phase Zero documents as a coherent set before creating implementation code.

## Handoff — 2026-12-28 — Claude Phase Zero review
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Mathematical and architecture reviewer.
- **Task:** Independent review of Phase Zero documents.
- **Status:** REVIEW_REQUIRED.
- **Inspected:** all tracked files at `d3fa162`, commit history, PR #1, issue list.
- **Findings:** see `docs/reviews/2026-12-28-phase-zero-review.md` (F1–F11). Blocking: task definition, evaluation sampling, grammar. PR #1 was merged after this handoff.
- **Changes made:** added review and reproduction script; no reviewed document edited.
- **Experiments actually run:** `python3 docs/reviews/2026-12-28-nonidentifiability.py`. No test suite existed.
- **Requested next action:** owner to choose v0 task and grammar, then draft specification.

## Owner decision — 2026-12-28
- **Decision owner:** Project owner.
- **Status:** ACCEPTED.
- **Decision:** exact recovery of univariate polynomials over Q from finite, exact, noise-free rational observations as the first experimental target, with an explicit maximum degree bound.
- **Scope boundary:** narrow calibration problem, not arbitrary function discovery. No implementation until the v0 input/output contract, edge-case behavior, evaluation protocol, baselines, metrics, resource budgets, and acceptance criteria are specified and reviewed.
- **Recorded in:** ADR-0001, PROJECT_CONTEXT, and MATHEMATICAL_FOUNDATIONS.
- **Tests/experiments:** none; documentation-only decision record.
- **Next action at the time:** draft and independently review the v0 specification.

## Handoff — 2026-12-28 — Polynomial Recovery Specification v0
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Model:** GPT-6.
- **Role:** Specification author and repository coordinator.
- **Task:** Draft the mathematical and experimental specification before implementation.
- **Status:** REVIEW_REQUIRED; draft is not accepted and does not authorize implementation.
- **Repository state inspected:** main, PRs #1–#3, Phase Zero review, roadmap, work protocol, ADR-0001.
- **Changes made:** added `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md` through PR #4; PR #4 was merged.
- **Specification topics:** formal problem, uniqueness, input/output proposals, repeated x behavior, statuses, exact Lagrange/Newton baselines, independent verifier, deterministic synthetic evaluation, metrics, resource budgets, proposed exit criteria, security, non-goals, open decisions.
- **Tests/experiments:** no software tests or polynomial recovery experiments run; documentation-only.
- **Open questions:** see section 14 of the specification, including canonical rational input, status/output contract, baselines, initial ranges, and reference environment.
- **Requested next action:** independent mathematical and engineering/security review; consolidate findings and revise spec. Do not implement yet.

## Handoff — 2026-12-28 — Persistent multi-agent continuity protocol
- **Agent/tool:** ChatGPT via connected GitHub integration.
- **Model:** GPT-6.
- **Role:** Repository coordinator and documentation editor.
- **Task:** Make the next actions and team handoff process explicit and mandatory for every future contributor.
- **Status:** PROPOSED; awaiting owner review and merge.
- **Repository state inspected:** PRs #1–#4; `AGENTS.md`; `AI/START_HERE.md`; `AI/PROJECT_CONTEXT.md`; `AI/WORK_PROTOCOL.md`; `AI/AGENT_REGISTRY.md`; previous shared workspace; roadmap; ADR-0001; polynomial spec.
- **Changes proposed:** add `AI/NEXT_ACTIONS.md`; make it the operational handoff; update entry point, canonical context, work protocol, and shared workspace; correct stale immediate priorities; explicitly gate implementation on independent review and owner acceptance.
- **Tests/experiments:** not run; documentation-only.
- **Open questions:** owner review of the proposed continuity protocol. GitHub cannot automatically dispatch work to other AIs or guarantee they receive notifications; each AI must be given repository access and the task.
- **Requested next action:** review and merge this PR if the owner agrees; then assign the first independent review of the polynomial specification.

## Handoff — 2026-12-28 — Claude, specification v0 review
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Mathematical and engineering/security reviewer.
- **Task:** Review of the polynomial recovery specification v0 (NEXT_ACTIONS tasks 1 and 2).
- **Status:** REVIEW_REQUIRED.
- **Branch / PR:** `docs/spec-v0-independent-review`.
- **Files and repository state inspected:** `main` at `537f778`; see the board entry.
- **Findings with evidence:** `AI/STRATEGIC_REVIEW_BOARD.md`, entry of 2026-12-28 (F1–F8; blockers F1, F2).
- **Changes made:** board entry, check script, registry row, this handoff. Specification not edited.
- **Tests/experiments actually run:** `python3 docs/reviews/2026-12-28-spec-v0-checks.py`.
- **Open questions, risks, and owner decisions needed:** the two questions in the board entry. One model wrote both reviews; a different reviewer should check F1–F5. NEXT_ACTIONS not changed, pending owner acceptance.
- **Requested next action:** draft specification v0.2 resolving F1–F5, documentation only.

## Handoff — 2026-12-28 — Claude, specification version 0.2
- **Agent/tool:** Claude.
- **Model:** Claude Sonnet 5.6.
- **Role:** Specification author.
- **Task:** Revise the polynomial recovery specification for review findings F1–F5 and F8.
- **Status:** REVIEW_REQUIRED; not accepted; implementation not authorized.
- **Branch / PR:** `docs/spec-v0-2`.
- **Files and repository state inspected:** `main` at `568c714` (PR #7 merged).
- **Owner input:** approved drafting with two recommendations: warn at exactly d+1 points; reject non-canonical rationals. Recorded in the board decision register.
- **Changes made:** specification 0.2; limit-measurement script; NEXT_ACTIONS, PROJECT_CONTEXT and board decision register updated. F6 (other document drift) and F7 (branch protection) not addressed.
- **Tests/experiments actually run:** the limit-measurement script; an ad hoc check that the JSON examples parse, the grammar table holds and the examples' arithmetic is right. No engine or test suite exists.
- **Adversarial check:** a separate subagent of the same model read the draft and reported eight defects in the output contract and evaluation table; all were edited. The edits were not re-reviewed, and this does not replace an independent reviewer.
- **Open questions and risks:** provisional limits rest on single-seed samples; section 14 of the specification.
- **Requested next action:** a different contributor or model tries to falsify version 0.2.


## Handoff — 2026-12-29 — Consolidação das revisões adversariais da especificação v0.2

- **Agente/coordenador:** ChatGPT (GPT-6), com base nos relatórios trazidos pelo proprietário.
- **Papel:** Síntese técnica e atualização da linha do tempo para continuidade entre agentes.
- **Status:** CONSOLIDAÇÃO PRELIMINAR; nenhuma alteração da especificação foi feita; nenhuma decisão de achado foi formalmente aceita pelo proprietário; implementation gate permanece CLOSED.
- **Baseline GitHub verificado nesta tarefa:** `main` em `78ee1c0bc26378ff302b2bdfe422214600e1c186`; PR #10 merged. A especificação v0.2 permanece no blob `14610ee4ae88a9f94ecd872be887f53e23ce9d2f`. O baseline do pedido de revisão (`39fba2ac8cd78de7eebee97386fe09dde97bb087`) corresponde a um commit existente na história, mas não é o HEAD atual.
- **Arquivos consultados no GitHub:** `docs/POLYNOMIAL_RECOVERY_SPEC_V0.md`, `docs/reviews/INDEPENDENT_REVIEW_REQUEST_V0_2.md`, `AI/NEXT_ACTIONS.md`, `AI/SHARED_WORKSPACE.md`, `AI/STRATEGIC_REVIEW_BOARD.md`, `AGENTS.md` e `docs/decisions/ADR-0001-phase-zero-boundary.md`. Também foi consultado o histórico recente de commits e PRs.
- **Relatórios considerados:**
  1. Revisão adversarial de Claude sobre v0.2 (Claude também foi autor da v0.2; portanto, não satisfaz o requisito de revisão independente por outro modelo). Relatório trazido pelo proprietário.
  2. Relatório de revisão independente recebido posteriormente, identificado na conversa como Gemini. O próprio relatório declara acesso integral apenas ao pedido de revisão e à especificação v0.2; não confirmou HEAD/branches/PRs nem leu os documentos de governança e o script de medição.
- **Limitação de evidência:** Os testes e medições relatados pelos revisores são afirmações dos relatórios; não foram reproduzidos nesta tarefa. Não foi executado código, engine, benchmark ou suíte de testes.

### Síntese dos achados

| Tema | Evidência/revisão | Avaliação preliminar do coordenador | Encaminhamento |
|---|---|---|---|
| Certificados e verificador (Gemini F-001; Claude P6) | Há regras e exemplos na v0.2, mas o contrato de serialização e a canonicalidade dos índices/certificados merecem precisão adicional. | Parcialmente confirmado; não assumir que todo certificado válido precisa ser canônico sem decisão normativa explícita. | Formalizar schemas exatos e recorrência da diferença dividida; definir se o verificador exige certificado canônico. |
| Determinismo e limites (Gemini F-002; Claude P1/P5/P7) | A v0.2 já limita MAX_OUTPUT_BITS aos coeficientes/vetores reportados e já prevê exceção de determinismo para RESOURCE_LIMIT por orçamento de tempo/memória. Crescimento intermediário e comportamento operacional ainda merecem análise. | A crítica de invariância absoluta não procede como formulada; risco de crescimento intermediário permanece relevante. | Separar determinismo matemático, determinismo do certificado e resultado operacional sob preempção; analisar limites intermediários e orçamento. |
| Casos de avaliação fora do grau (Gemini F-003; Claude P3/P4) | A v0.2 reconhece que casos com grau oculto k>d podem ser consistentes ou inconsistentes dependendo dos pontos; o oráculo exato deve decidir. | Não há contradição necessária, mas o protocolo precisa exigir status esperado congelado por caso, calculado pelo oráculo. | Tornar explícito que a faixa d+2 ≤ m ≤ k é classificada pelo oráculo exato; não remover essa faixa dos testes. |
| Exemplos de saída (Gemini F-004) | Faltam exemplos completos e inequívocos para todos os estados/certificados. | Melhoria válida e de baixo custo. | Incluir exemplos JSON completos para TWO_SOLUTIONS, CONFLICT, DEGREE_VIOLATION e RESOURCE_LIMIT. |
| Crescimento intermediário (Gemini F-005; Claude P7/Q2) | Limites de entrada/saída não demonstram, por si só, um limite para numeradores/denominadores intermediários ou memória/tempo no pior caso. Medições empíricas são amostras, não prova de limite universal. | Risco real, HIGH para resolução pré-implementação; medições existentes não bastam para provar cobertura de todo o domínio admitido. | Definir política de crescimento intermediário e limites operacionais, ou restringir explicitamente o domínio/algoritmo antes da implementação. |
| Governança não auditada pelo revisor (Gemini F-006) | O revisor declarou não ter conseguido acessar documentos de governança. Os arquivos existem no repositório e foram consultados pelo coordenador. | Limitação de escopo do relatório, não defeito demonstrado da especificação. | Próximo revisor deve citar os arquivos e commits efetivamente lidos; não tratar F-006 como finding técnico confirmado. |
| Números grandes e precisão (Claude P2) | Claude relata que casos acima de 2^53 e próximos ao limite de dígitos deixaram de aparecer explicitamente na descrição da suíte. | Lacuna plausível e importante para aritmética exata; medições/testes alegados não foram reproduzidos aqui. | Reintroduzir famílias de testes para inteiros >2^53 e literais próximos ao limite de 30 dígitos, com expected outputs exatos. |
| Versionamento da suíte (Claude P3) | A descrição de seed/versão do gerador não garante, sozinha, versionamento imutável dos casos e resultados esperados. | Melhoria necessária para reprodutibilidade. | Versionar suite congelada, gerador, seeds, expected outputs e regras de atualização. |
| Posição das mutações (Claude P4) | A posição do y alterado em casos inconsistentes pode afetar a cobertura dos testes. | Melhoria válida. | Testar mutações em pontos usados na interpolação e em pontos excedentes, incluindo primeiro e último excedente. |
| Limites de parsing (Claude P5) | Há risco de divergência entre RESOURCE_LIMIT e INVALID_INPUT para literais numéricos enormes se o tamanho não for verificado antes da conversão. | Precisa de conferência direta da regra normativa e do parser escolhido; não fechar sem reproduzir. | Definir ordem de checagem lexical e classificação do erro antes da implementação. |
| Documentação desatualizada (Claude P8) | Alguns documentos de contexto ainda citam apenas PRs #1–#7; o histórico atual inclui PRs #8–#10. | Drift documental verificável em pelo menos os arquivos consultados. | Atualizar referências de histórico/status em PR documental separado após a revisão técnica. |

### Decisões ainda NÃO tomadas pelo proprietário

- Não foi aceita/rejeitada formalmente nenhuma finding de Claude ou Gemini.
- Não foi aprovada a v0.3 nem congelada a especificação.
- Não foi autorizada implementação.
- A avaliação acima é uma triagem do coordenador, não substitui prova matemática, reprodução de testes ou decisão do proprietário.

### Próximas ações em ordem

1. Fazer uma matriz formal de findings Claude × Gemini, preservando IDs, evidências, divergências, severidade original e decisão proposta.
2. Verificar diretamente na v0.2 cada finding ainda discutível, especialmente certificados canônicos, schemas de saída, limites intermediários e parsing.
3. Reproduzir ou refazer os testes essenciais: números grandes, mutações em posições diferentes, casos k>d com oráculo exato, limites no valor e imediatamente acima.
4. Registrar decisões do proprietário para cada finding: ACCEPTED, REJECTED, DEFERRED ou NEEDS_EVIDENCE.
5. Só então preparar v0.3 em branch/PR documental. Manter o implementation gate CLOSED até aceitação explícita da especificação e do protocolo de avaliação.

- **Requested next action for the next agent:** construir a matriz de consolidação Claude × Gemini com referências exatas à v0.2 e marcar o que exige reprodução independente; não editar a especificação e não implementar.


---

## 2026-12-29 — Intermediate-growth and parser-boundary research handoff

**Status:** Research artifacts prepared in draft PR #15; no specification or production-code changes.

**Baseline checked:** `main` at `efb3542e2fd33b5f2dcd3b17eddc19f40f999171`. Specification v0.2 blob remained `14610ee4ae88a9f94ecd872be887f53e23ce9d2f`.

**Files added on branch `research/intermediate-growth-parser-boundary-2026-12-29`:**
- `docs/reviews/2026-12-29-v0-2-intermediate-growth-parser.py`
- `docs/reviews/2026-12-29-v0-2-intermediate-growth-parser.md`

**Experiment actually run:** Python 3.13.5 on Linux; 30 deterministic degree-16 random rational interpolation cases with up to 30 decimal digits; one consistent 200-row case with 17 interpolation points and 183 exact held-out evaluations. All exact-equality assertions passed. Maximum observed intermediate bit length in the 30-case sample: 27,796 bits (median 27,567). In the 200-row case: 7,967 bits during interpolation, 3,203 bits during excess-point evaluation, 100 bits in final coefficients; observed `tracemalloc` peak 69,166 bytes and 0.1954 s. These are sample observations, not worst-case bounds or universal performance claims.

**Parser finding:** In Python 3.13.5, default `json.loads` raises `ValueError` for a syntactically valid JSON integer token with 5,000 digits due to the runtime's 4,300-digit conversion limit. Spec v0.2 does not fully define how a very long `degree_bound` token is classified relative to `INVALID_INPUT`, `RESOURCE_LIMIT`, JSON parsing order, and oversized-literal handling. This is recorded as a contract ambiguity, not a universal implementation defect.

**PR:** #15, draft/open/not merged. No tests of a production SPLY implementation were possible; none is authorized or claimed.

**Other open research PRs:** #12 review matrix; #13 exact-arithmetic differential experiment; #14 conservative output-bit derivation. All remain draft/open/not merged.

**Unresolved:** worst-case intermediate growth; adversarial rational constructions; deterministic resource-budget semantics; parser classification and lexical handling; independent audit of the output-bit derivation; independent review of spec v0.2.

**Next action:** continue with adversarial analysis of rational arithmetic growth and reconcile parser classification rules. Keep the implementation gate CLOSED. No owner action is required yet.
