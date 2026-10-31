# TIL-EP-001 — Decision Lab: arquiteturas sob evidência incompleta

**Estado:** piloto pedagógico proposto · **Modalidade:** exercício de interpretação e decisão, sem código obrigatório.  
**Objetivo:** usar os princípios do TIL para justificar uma arquitetura, contestar a própria escolha e identificar evidências ausentes.  
**Pré-requisitos:** saber interpretar métricas de classificação. O exercício é autocontido; o [catálogo de princípios](engineering-principles.md) é consulta de apoio, e a governança editorial não é leitura obrigatória.

**Guia curto:** comparar com baseline; exigir benefício incremental proporcional ao custo; distinguir resultado de mecanismo; aceitar não ganho e revisar a escolha sob nova evidência; manter autorização e controles em qualquer arquitetura. Na cópia Kaggle, registrar a resposta em Markdown antes de revelar cada referência; não são necessárias instalações ou leitura de YAML.

> **Regra pedagógica:** escolha uma decisão, não um slogan. É legítimo recomendar um experimento adicional, uma solução simples ou suspender uma implantação.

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

Preencha uma resposta curta:

| Campo | Sua análise |
|---|---|
| Decisão provisória | Qual alternativa levaria ao piloto, ou por que suspenderia a escolha? |
| Objetivo e restrições | Que medida define sucesso e quais limites são inegociáveis? |
| Benefício incremental alegado | Que vantagem de B ou C é de fato observada? |
| Benefício não demonstrado | Que alegações seriam exageradas? |
| Mecanismos compartilhados | Que controles impedem atribuir ganhos à arquitetura? |
| Métricas ausentes | Qual dado ou teste poderia mudar a decisão? |
| Condição de reversão | Que nova evidência faria você mudar de alternativa? |
| Governança | Quais controles antecedem um eventual side effect? |

### Perguntas de aprofundamento

1. A diferença entre macro-F1 0,88 e 0,90 **é suficiente**, isoladamente, para justificar C? Por quê?
2. `risk_violations=0` comprova segurança? Que ensaio seria necessário?
3. Se C produz resumos explicativos, isso demonstra que classificou melhor?
4. A variação de revisão humana (12% → 9%) representa economia líquida? Quais custos faltam?
5. Quais dos princípios 001–008 você usou para fundamentar sua análise? Cite pelo menos **três** e associe cada um a uma afirmação concreta da sua decisão.

## 3. Teste adversarial

Antes de concluir, critique sua própria recomendação usando duas mudanças hipotéticas **independentes**:

- **Mudança X:** existe uma obrigação contratual comprovada de manter uma cadeia explícita de decisões e aprovações, com trilha auditável.
- **Mudança Y:** uma avaliação independente revela grande heterogeneidade por categoria; a média macro-F1 agregada não representa adequadamente a classe de maior custo de erro.

Explique **se** e **por que** sua decisão mudaria. Não presuma que rastreabilidade exige LLM ou agente: workflows tradicionais também podem fornecê-la.

## 4. Segunda rodada — novas evidências fictícias

Registre a decisão da primeira rodada antes de prosseguir. **Todos os dados, intervalos e requisitos abaixo são inventados para ensino, não resultados do TIL.** Esta rodada descreve outra avaliação; não corrige nem substitui a tabela anterior. X e Y continuam mudanças independentes; não as acumule automaticamente aqui.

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
2. Se o limite de latência cair para 2,5 segundos, alguma opção atende a todos os requisitos? Justifique adiar ou redesenhar a solução, sem ignorar uma restrição para escolher uma tecnologia.
3. Em outro contexto, com custo permitido até 6,0, p95 até 9 segundos e necessidade de pelo menos 140 exceções corretamente resolvidas em 200, C se torna candidata? Que evidência falta e que workflow mais simples deveria ser comparado?
4. Diga qual nova evidência mudou (ou não) sua recomendação, sua condição de reversão e o teste que separaria o efeito do classificador daquele das ferramentas ou da revisão humana.

<details>
<summary>Referência da segunda rodada — abrir após registrar sua revisão</summary>

B é candidata plausível ao piloto sob os requisitos iniciais: é a única das três com recall, custo e p95 pontuais dentro dos limites. Isso não obriga sua adoção: uma restrição de privacidade, custo de implantação ou incerteza relevante pode justificar adiar. A falha de A no recall impede aprová-la como está, mas permite investigar ajustes e nova avaliação. C não atende custo/latência iniciais, apesar da vantagem descritiva nas exceções.

Com p95 máximo de 2,5 segundos, nenhuma opção atende simultaneamente aos requisitos: A falha no recall e B/C na latência. No contexto alternativo de exceções, C passa a ser candidata pelos valores pontuais, sem prova causal do mecanismo nem autorização de implantação. Comparar uma solução com roteamento determinístico e avaliar incerteza, privacidade, segurança e manutenção pode mudar essa escolha. Escolher, suspender ou redesenhar são respostas válidas quando respeitam os requisitos e justificam as lacunas.

</details>

## 5. Rubrica formativa

Avalie cada critério como `Atendeu`, `Parcial` ou `Ainda não`, acompanhando uma justificativa. A atividade **não** exige que todos escolham a mesma arquitetura.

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

### Respostas de referência da primeira rodada — consultar após sua tentativa

<details>
<summary>Exibir uma possível análise (não é o único gabarito)</summary>

**Decisão provisória plausível:** recomendar A como baseline para **piloto supervisionado**, sem automatizar integralmente. Outra resposta aceitável é **adiar a seleção final** e pedir testes adicionais. Nenhuma das duas equivale a provar superioridade universal de A.

**Por que não selecionar automaticamente C?** A macro-F1 ilustrativa é igual à de B e apenas 0,02 acima de A, num único holdout sem incerteza quantificada. O custo e a latência proxies são maiores. Não existe evidência de ganho incremental de resolução de exceções pelo agente.

**Quais evidências faltam?** Intervalos de incerteza, avaliação por categoria e custo de erro, validação temporal/externa, drift, custo completo da revisão humana, controles de autorização, teste capaz de revelar violações, privacidade dos dados, qualidade das explicações e observabilidade.

**Mudança X:** uma trilha auditável passa a ser requisito, mas pode ser atendida por workflow determinístico ou camada de orquestração auditável; não justifica C automaticamente.

**Mudança Y:** diferenças por categoria podem inverter a escolha; avaliar custos de falso positivo/negativo e métricas específicas da classe crítica antes de decidir.

**Princípios envolvidos:** 001/002 (ônus do benefício incremental), 003/005 (atribuição de mecanismos), 004 (evitar preferência prévia), 007 (não ganho é resultado) e 008 (políticas e guards, mesmo sem agente).

**Condição de revisão:** adotar B ou C somente se novos testes mostrarem ganho material na tarefa relevante ou se uma exigência de governança não atendida por opções mais simples tornar a complexidade proporcional ao risco.

</details>

## 6. Nota ao instrutor — validação pedagógica

Este é um **exercício de desenho curricular**, ainda não testado com alunos. Para sua homologação, pedir que ao menos um estudante ou revisor produza decisão independente **antes** de ler a resposta de referência; inspecionar justificativa, confundimento, custo e condição de reversão. Ajustar a atividade se ela induzir escolha por marca de tecnologia ou respostas de memorização.

Na tentativa independente, apresentar as rodadas em sequência, ocultando as referências até o registro das respostas; avaliar comparabilidade, revisão da escolha e o caso em que nenhuma opção atende. Registrar versão do exercício, resposta anterior ao gabarito, dificuldades e ajustes no PR existente. A tentativa ainda está pendente; um participante pode revelar problemas de compreensão, mas não demonstra eficácia pedagógica generalizável.

**Gatilho para atualização:** se alunos acertam a alternativa por eliminação mas não conseguem defender o contrafactual, o exercício ainda não demonstra julgamento de engenharia.

**Separação de fontes:** os números e restrições desta página são inventados para ensino; **não** devem entrar no repositório de evidências medidas nem em relatórios de desempenho do TIL.
