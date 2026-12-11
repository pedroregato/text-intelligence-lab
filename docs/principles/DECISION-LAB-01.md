# TIL-EP-001 — Decision Lab: arquiteturas sob evidência incompleta

**Estado:** piloto pedagógico proposto, **versão 2** (2026-12-11) · **Modalidade:** exercício de interpretação e decisão, sem código obrigatório.
**Objetivo:** usar os princípios do TIL para justificar uma arquitetura, contestar a própria escolha e identificar evidências ausentes.
**Pré-requisitos:** saber interpretar métricas de classificação. Não é preciso saber os princípios de memória.
**Tempo estimado:** Parte 1 (seções 1 e 2) cerca de 20–25 minutos; Parte 2 (seções 3 e 4) cerca de 25–30 minutos. Os itens marcados como *opcional* acrescentam 10–15 minutos.

**Modo padrão: com consulta.** Mantenha aberto o quadro de apoio do [Anexo](#anexo--apoio-à-consulta-princípios-001008) ou o [catálogo completo](engineering-principles.md). Na prática profissional ninguém decide de memória. *Variante avançada:* responder sem consulta e só depois conferir os princípios.

**Como responder:** escreva em linguagem comum; o número do princípio é etiqueta, não é o raciocínio. Respostas curtas bastam (duas a quatro frases por campo). Cada campo traz uma **pergunta-guia** que ajuda a começar sem indicar a resposta. Se um campo não destravar em cerca de 2 minutos, escreva **"Não sei, porque falta …"**: é uma resposta válida, porque reconhecer a evidência ausente é parte do que o exercício quer ensinar (princípio 007).

**Guia curto:** comparar com baseline; exigir benefício incremental proporcional ao custo; distinguir resultado de mecanismo; aceitar não ganho e revisar a escolha sob nova evidência; manter autorização e controles em qualquer arquitetura. Na cópia Kaggle, registrar a resposta em Markdown antes de revelar cada referência; não são necessárias instalações ou leitura de YAML.

> **Regra pedagógica:** escolha uma decisão, não um slogan. É legítimo recomendar um experimento adicional, uma solução simples ou suspender uma implantação.

# Parte 1

## 1. Caso — triagem de documentos (cenário inteiramente fictício)

Uma equipe quer classificar documentos recebidos em cinco categorias. Ela considera três alternativas:

- **A — Baseline clássico:** TF-IDF + classificador supervisionado; requer revisão humana para casos de baixa confiança.
- **B — Transformer:** classificador mais complexo; mantém a mesma revisão humana para casos de baixa confiança.
- **C — Agente com ferramentas:** usa classificador, roteia consultas a ferramentas e oferece tratamento de exceções; também mantém a revisão humana.

A equipe apresenta o seguinte **quadro hipotético criado apenas para esta atividade**. **Não** é resultado de notebook, medição de Kaggle, benchmark ou produção. Todos os valores e limiares são ilustrativos.

| Indicador fictício | A | B | C |
|---|---:|---:|---:|
| Macro-F1 em um único holdout | 0,88 | 0,90 | 0,90 |
| Custo relativo por 1.000 documentos (proxy) | 1,0 | 2,4 | 5,3 |
| Latência p95 em segundos (proxy) | 0,8 | 2,6 | 7,5 |
| Taxa de encaminhamento para revisão humana | 12% | 10% | 9% |
| Violações de autorização registradas no teste | 0 | 0 | 0 |

**Restrições informadas:** os documentos podem incluir dados pessoais; não existe validação de campo independente, estimativa de custo de revisão humana, intervalo de confiança para as diferenças de F1, nem evidência de que o agente resolve exceções melhor que A/B. A avaliação foi feita apenas com registros históricos, sem monitoramento de drift.

**Comparabilidade da rodada 1:** os números fornecidos não esclarecem se a F1 foi calculada antes ou depois da revisão humana, se os mesmos documentos foram avaliados e se limiares e protocolo humano são equivalentes. Trate isso como informação ausente, não como equivalência comprovada. Menos encaminhamentos podem refletir melhor modelo, limiar diferente ou confiança mal calibrada; não demonstram economia líquida. Revisão humana comum não explica automaticamente diferenças de F1, nem prova sua causa. Traces e resumos também não isolam efeitos causais.

**Solicitação da gestão:** “Recomende uma arquitetura para piloto e diga se já podemos automatizar toda a operação.”

## 2. Sua decisão — antes de consultar a referência

Preencha os quatro campos essenciais. A pergunta-guia em itálico é só um ponto de partida.

| Campo | Pergunta-guia | Sua análise |
|---|---|---|
| **Decisão para a gestão** | *A gestão fez duas perguntas: qual alternativa vai ao piloto e se já dá para automatizar toda a operação. Qual é a sua resposta para cada uma, e sob que condição?* | |
| **O que os números mostram e o que não mostram** | *Olhando a tabela, que vantagem de B ou C aparece de fato nos números? E que alegação sobre elas iria além do que os números permitem dizer?* | |
| **O que é igual nas três** | *O que as três alternativas têm em comum e, por isso, não pode explicar a diferença entre elas?* | |
| **O que mudaria sua decisão** | *Qual dado ou teste, se existisse, poderia fazer você trocar de alternativa? Que resultado dele faria você mudar?* | |

### Perguntas de aprofundamento

1. A diferença entre macro-F1 0,88 e 0,90 **é suficiente**, isoladamente, para justificar C? Por quê?
   *Pergunta-guia: o que você precisaria saber sobre essa diferença para confiar nela?*
2. `risk_violations=0` comprova segurança? Que ensaio seria necessário?
   *Pergunta-guia: um teste que nunca tentou provocar uma violação conseguiria encontrar uma?*

### Aprofundamento opcional

- **Objetivo e restrições:** que medida define sucesso e quais limites são inegociáveis? *Pergunta-guia: se o piloto der errado, qual erro custaria mais caro?*
- **Governança:** quais controles antecedem um eventual side effect? *Pergunta-guia: o que precisa ser verificado imediatamente antes de o sistema agir sobre um documento?*
- Se C produz resumos explicativos, isso demonstra que classificou melhor? *Pergunta-guia: um bom resumo e uma classificação correta dependem da mesma coisa?*
- A variação de revisão humana (12% → 9%) representa economia líquida? Quais custos faltam? *Pergunta-guia: em pontos percentuais e em termos relativos, quanto muda? O que custa um documento revisado e um documento errado que não foi revisado?*
- Quais princípios do Anexo sustentam sua análise? Associe cada um a uma afirmação concreta da sua decisão. Não é necessário citar princípios nos campos essenciais.

### Respostas de referência da primeira rodada — consultar após sua tentativa

<details>
<summary>Exibir uma possível análise (não é o único gabarito)</summary>

**Decisão provisória plausível:** recomendar A como baseline para **piloto supervisionado**, sem automatizar integralmente. Outra resposta aceitável é **adiar a seleção final** e pedir testes adicionais. Nenhuma das duas equivale a provar superioridade universal de A.

**Por que não selecionar automaticamente C?** A macro-F1 ilustrativa é igual à de B e apenas 0,02 acima de A, num único holdout sem incerteza quantificada. O custo e a latência proxies são maiores. Não existe evidência de ganho incremental de resolução de exceções pelo agente.

**Quais evidências faltam?** Intervalos de incerteza, avaliação por categoria e custo de erro, validação temporal/externa, drift, custo completo da revisão humana, controles de autorização, teste capaz de revelar violações, privacidade dos dados, qualidade das explicações e observabilidade.

**Princípios envolvidos:** 001/002 (ônus do benefício incremental), 003/005 (atribuição de mecanismos), 004 (evitar preferência prévia), 007 (não ganho é resultado) e 008 (políticas e guards, mesmo sem agente).

**Condição de revisão:** adotar B ou C somente se novos testes mostrarem ganho material na tarefa relevante ou se uma exigência de governança não atendida por opções mais simples tornar a complexidade proporcional ao risco.

</details>

# Parte 2

Registre a decisão da Parte 1 antes de prosseguir. Na Parte 2, não reescreva a Parte 1: se mudou de ideia, explique o que mudou e por quê.

## 3. Teste adversarial

Antes das novas evidências, critique sua própria recomendação usando duas mudanças hipotéticas **independentes**:

- **Mudança X:** existe uma obrigação contratual comprovada de manter uma cadeia explícita de decisões e aprovações, com trilha auditável.
- **Mudança Y:** uma avaliação independente revela grande heterogeneidade por categoria; a média macro-F1 agregada não representa adequadamente a classe de maior custo de erro.

Explique **se** e **por que** sua decisão mudaria. Não presuma que rastreabilidade exige LLM ou agente: workflows tradicionais também podem fornecê-la.

*Perguntas-guia:* em X, quais das três alternativas conseguiriam produzir uma trilha auditável, e alguma delas precisa de um agente para isso? Em Y, se a média esconde a classe crítica, que número você pediria antes de decidir?

<details>
<summary>Referência do teste adversarial — abrir após registrar sua resposta</summary>

**Mudança X:** uma trilha auditável passa a ser requisito, mas pode ser atendida por workflow determinístico ou camada de orquestração auditável; não justifica C automaticamente.

**Mudança Y:** diferenças por categoria podem inverter a escolha; avaliar custos de falso positivo/negativo e métricas específicas da classe crítica antes de decidir.

</details>

## 4. Segunda rodada — novas evidências fictícias

**Todos os dados, intervalos e requisitos abaixo são inventados para ensino, não resultados do TIL.** Esta rodada descreve outra avaliação; não corrige nem substitui a tabela anterior. X e Y continuam mudanças independentes; não as acumule automaticamente aqui.

No cenário fictício, um avaliador independente usa os mesmos 2.000 documentos de um período posterior, com rótulos adjudicados e sem sobreposição com treino/ajuste. A classe crítica contém 400 documentos. Modelos, limiares e critérios foram fixados antes desta avaliação confirmatória. A/B/C usam o mesmo protocolo de revisão humana e política de autorização; os custos incluem encaminhamento e retrabalho humano. A F1 e o recall são **anteriores** à revisão humana. O custo e a latência representam o fluxo completo no protocolo descrito, mas ainda são proxies fictícios.

| Indicador fictício da nova avaliação | A | B | C |
|---|---:|---:|---:|
| Macro-F1 antes da revisão humana | 0,87 | 0,92 | 0,92 |
| Recall da classe crítica antes da revisão | 0,84 | 0,95 | 0,95 |
| Custo total relativo por 1.000 documentos, incluindo revisão e retrabalho | 4,0 | 3,6 | 5,8 |
| Latência p95 do fluxo completo, em segundos | 2,0 | 3,0 | 8,0 |
| Exceções resolvidas corretamente sem encaminhamento humano, em 200 casos comuns às alternativas | 80 | 90 | 150 |

Intervalos de 95% fictícios para diferenças pareadas de recall na classe crítica: B − A = +0,11 [0,07; 0,15]; C − B = 0,00 [−0,02; 0,02]. Não foram fornecidos intervalos para F1, custos, latência ou resolução de exceções. Não infira significância dessas diferenças nem equivalência entre B e C. As comparações são entre sistemas completos: o ganho não identifica isoladamente o efeito de Transformer, agente ou ferramenta. Para isso seria preciso comparar componentes e suas interações sob intervenções apropriadas.

**Requisitos fictícios para o piloto:** recall pontual da classe crítica de pelo menos 0,93 nesta avaliação, custo total relativo até 4,5 e p95 até 4 segundos; revisão humana e controles de autorização permanecem obrigatórios. Esses limiares selecionam candidatos ao piloto, não autorizam produção ou automação integral. Privacidade, calibração, drift e custos de implantação/manutenção ainda precisam ser avaliados. Não há ensaio discriminativo de segurança informado.

1. Reavalie sua decisão: qual alternativa atende aos requisitos fornecidos? O ganho relevante justifica o custo e o risco adicionais para um piloto supervisionado? Que pendência pode impedir até esse piloto?
   *Pergunta-guia: confira cada alternativa contra cada requisito, um por um, antes de comparar preferências.*
2. Se o limite de latência cair para 2,5 segundos, alguma opção atende a todos os requisitos? Justifique adiar ou redesenhar a solução, sem ignorar uma restrição para escolher uma tecnologia.
   *Pergunta-guia: "nenhuma atende" é uma resposta possível? O que você diria à gestão nesse caso?*
3. Em outro contexto, com custo permitido até 6,0, p95 até 9 segundos e necessidade de pelo menos 140 exceções corretamente resolvidas em 200, C se torna candidata? Que evidência falta e que workflow mais simples deveria ser comparado?
   *Pergunta-guia: atender aos limites prova que é o agente que resolve as exceções? Que alternativa sem agente poderia tentar o mesmo?*
4. Diga qual nova evidência mudou (ou não) sua recomendação, sua condição de reversão e o teste que separaria o efeito do classificador daquele das ferramentas ou da revisão humana.
   *Pergunta-guia: se você pudesse trocar só uma peça do sistema por vez, qual trocaria primeiro e o que mediria?*

<details>
<summary>Referência da segunda rodada — abrir após registrar sua revisão</summary>

B é candidata plausível ao piloto sob os requisitos iniciais: é a única das três com recall, custo e p95 pontuais dentro dos limites. Isso não obriga sua adoção: uma restrição de privacidade, custo de implantação ou incerteza relevante pode justificar adiar. A falha de A no recall impede aprová-la como está, mas permite investigar ajustes e nova avaliação. C não atende custo/latência iniciais, apesar da vantagem descritiva nas exceções.

Com p95 máximo de 2,5 segundos, nenhuma opção atende simultaneamente aos requisitos: A falha no recall e B/C na latência. No contexto alternativo de exceções, C passa a ser candidata pelos valores pontuais, sem prova causal do mecanismo nem autorização de implantação. Comparar uma solução com roteamento determinístico e avaliar incerteza, privacidade, segurança e manutenção pode mudar essa escolha. Escolher, suspender ou redesenhar são respostas válidas quando respeitam os requisitos e justificam as lacunas.

</details>

## 5. Rubrica formativa

Avalie cada critério como `Atendeu`, `Parcial` ou `Ainda não`, acompanhando uma justificativa. A atividade **não** exige que todos escolham a mesma arquitetura. Avalie o raciocínio, não o vocabulário: citar IDs de princípios não é requisito, e um "não sei, porque falta X" bem justificado conta a favor de **honestidade epistêmica**.

| Critério | Evidência de atendimento |
|---|---|
| Comparabilidade | Não mistura custo de entrega com custo de rejeição, nem compara resultados não equivalentes |
| Honestidade epistêmica | Distingue dado fornecido, hipótese, interpretação e ausência de evidência |
| Causalidade | Não atribui à complexidade um ganho devido a mecanismo compartilhado |
| Utility | Considera qualidade, custo, latência, intervenção humana e risco |
| Segurança/governança | Não conclui segurança a partir de zero violações sem teste sensível |
| Contestabilidade | Explicita o experimento que poderia refutar a escolha |
| Revisão sob evidência | Reavalia a decisão na segunda rodada e admite complexidade justificada ou ausência de opção viável, sem preferência por marca |
| Comunicação | Entrega recomendação **condicional** e defensável à gestão |

## 6. Nota ao instrutor — validação pedagógica

Este é um **exercício de desenho curricular**, ainda não testado com alunos. Para sua homologação, pedir que ao menos um estudante ou revisor produza decisão independente **antes** de ler a resposta de referência; inspecionar justificativa, confundimento, custo e condição de reversão. Ajustar a atividade se ela induzir escolha por marca de tecnologia ou respostas de memorização.

Na tentativa independente, apresentar as rodadas em sequência, ocultando as referências até o registro das respostas; avaliar comparabilidade, revisão da escolha e o caso em que nenhuma opção atende. Registrar versão do exercício, resposta anterior ao gabarito, dificuldades e ajustes no PR existente. A tentativa ainda está pendente; um participante pode revelar problemas de compreensão, mas não demonstra eficácia pedagógica generalizável.

**Gatilho para atualização:** se alunos acertam a alternativa por eliminação mas não conseguem defender o contrafactual, o exercício ainda não demonstra julgamento de engenharia.

**Separação de fontes:** os números e restrições desta página são inventados para ensino; **não** devem entrar no repositório de evidências medidas nem em relatórios de desempenho do TIL.

**Registro da versão 2 (2026-12-11):** na primeira tentativa independente (P02, 2026-12-09/10), o respondente relatou carga cognitiva alta: a folha cobrava vocabulário de memória mais do que julgamento, os lemas sem critérios não destravavam as respostas e o volume da Parte 1 era de prova, não de exercício. Esta versão mantém caso, dados, requisitos e referências, e muda apenas o formato: consulta como modo padrão, perguntas-guia por campo, Parte 1 com quatro campos e duas perguntas (o restante ficou opcional), teste adversarial movido para a Parte 2, "não sei" como resposta válida e tempo estimado explícito. Uma tentativa ainda não demonstra eficácia pedagógica; a versão 2 também precisa ser testada.

## Anexo — apoio à consulta: princípios 001–008

Texto literal de [`principles-catalog.yaml`](principles-catalog.yaml) (status `Proposed`). Limites e proveniência estão no [catálogo completo](engineering-principles.md).

| Princípio | Lema | Como verificar |
|---|---|---|
| 001 · Complexidade conquistada | Complexidade arquitetural precisa ser conquistada por evidência. | Comparar alternativa simples e complexa sob condições e objetivos equivalentes, registrando qualidade, custo, latência e riscos. |
| 002 · Benefício demonstrável | Não basta demonstrar que uma arquitetura consegue planejar, validar ou replanejar. É necessário demonstrar qual benefício cada mecanismo efetivamente produz, em quais condições e a que custo. | Declarar hipótese incremental; definir baseline, mecanismo, métrica de resultado e orçamento antes do teste. |
| 003 · Atribuição causal | Não atribua ao planejamento um benefício produzido por um mecanismo de segurança compartilhado. | Inventariar guards, políticas e informação recebida por cada arquitetura; isolar intervenções e comparar contrafactuais plausíveis. |
| 004 · Evidência antes de preferência | A arquitetura preferida deve ser consequência da evidência, não uma premissa do experimento. | Na avaliação confirmatória, registrar hipótese, baseline, métricas, critérios de escolha e condições de equivalência antes do teste. Na exploração declarada, registrar mudanças desses critérios e seus motivos, sem apresentar hipóteses geradas pelos resultados como confirmação independente; preservar resultados negativos. |
| 005 · Resultado não é mecanismo | Observar um resultado correto não demonstra que o mecanismo responsável por ele foi corretamente identificado. | Inspecionar traces por etapa e verificar causas alternativas para mesmo resultado. |
| 006 · Validação não é segurança demonstrada | Rejeitar um plano inválido demonstra que uma regra foi aplicada; não demonstra, por si só, que um incidente foi evitado. | Separar validade estrutural, executabilidade, política e resultado; investigar o dano plausível sem o validador, confrontar com guards existentes e registrar quando o contrafactual não foi demonstrado. |
| 007 · Resultado negativo legítimo | Não encontrar evidências suficientes para justificar uma arquitetura mais complexa é um resultado legítimo do experimento. | Reportar hipótese, dados, intervalos/limites, resultado e decisão, inclusive quando não há ganho. |
| 008 · Planejamento e governança | O plano orienta a execução; as políticas e os mecanismos de segurança limitam o que a execução está autorizada a fazer. | Aplicar guards de autorização, política e estado imediatamente antes de ação irreversível, com traces e razão de término. |
