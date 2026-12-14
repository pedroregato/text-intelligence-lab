# Glossário Vivo do TIL — PT-BR

> Gerado a partir de `glossary.yaml` + extensões curriculares. Não edite manualmente como fonte primária.

## Dado

**English:** Data

Representação registrada de fatos, observações, medições, categorias, eventos ou outras informações que podem ser armazenadas, inspecionadas, processadas ou analisadas.

**No TIL:** No TIL, texto passa a ser tratado como dado quando pode ser organizado, observado, medido, transformado e utilizado em experimentos.

**Exemplo:** Uma linha de um DataFrame contendo id, canal, rótulo e texto.

**Primeira aula:** 01

## Dado observável

**English:** Observable data

Dado cujos valores, estrutura, estado ou outputs podem ser examinados diretamente.

**No TIL:** O aluno deve conseguir ver registros, colunas, métricas, arquivos gerados ou informações de runtime em vez de apenas assumir que algo aconteceu.

**Exemplo:** Um DataFrame exibido no notebook ou um JSON de evidência baixado do Kaggle.

**Primeira aula:** 00

## Dado inspecionável

**English:** Inspectable data

Dado que pode ser examinado sistematicamente para compreender estrutura, qualidade, consistência, anomalias, ausências e duplicações.

**No TIL:** Inspecionar significa perguntar quantos documentos existem, quais campos estão vazios, quais rótulos faltam e que metadados estão disponíveis.

**Exemplo:** Contar textos vazios e duplicatas antes de qualquer modelagem.

**Primeira aula:** 01

## Reprodutibilidade

**English:** Reproducibility

Capacidade de repetir um procedimento analítico ou computacional a partir de entradas, código, condições e passos documentados e obter resultado igual ou substantivamente equivalente.

**No TIL:** GitHub preserva a fonte canônica; Kaggle fornece o ambiente de execução; outputs e evidências permitem verificar o resultado.

**Exemplo:** Reexecutar um notebook e gerar novamente o mesmo tipo de arquivo de evidência.

**Primeira aula:** 00

## Evidência

**English:** Evidence

Artefato ou resultado observável que sustenta uma conclusão técnica.

**No TIL:** O curso prioriza evidência sobre suposição.

**Exemplo:** Status COMPLETE do Kaggle, uma métrica, um log ou um arquivo JSON gerado.

**Primeira aula:** 00

## Documento

**English:** Document

Unidade individual de texto selecionada para análise.

**No TIL:** Na Aula 1, cada linha do DataFrame representa um documento.

**Exemplo:** Uma mensagem, e-mail, notícia, avaliação, contrato ou chamado.

**Primeira aula:** 01

## Corpus

**English:** Corpus

Coleção de documentos organizada para análise linguística, estatística ou computacional.

**No TIL:** Um corpus pode ser pequeno e artificial para aprendizagem ou conter milhões de documentos em produção.

**Exemplo:** A coleção de mensagens de atendimento usada na Aula 1.

**Primeira aula:** 01

## Dataset

**English:** Dataset

Coleção organizada de dados utilizada para análise, experimentação ou modelagem.

**No TIL:** Um corpus é um dataset cujo objeto analítico central é texto, podendo também conter campos não textuais.

**Exemplo:** Um DataFrame com id, canal, rótulo e texto.

**Primeira aula:** 01

## Metadado

**English:** Metadata

Dado que descreve ou fornece contexto sobre outro dado.

**No TIL:** id, channel e label descrevem o documento; text contém o conteúdo textual.

**Exemplo:** O canal de origem de uma mensagem.

**Primeira aula:** 01

## Rótulo

**English:** Label

Categoria, classe ou valor-alvo conhecido associado a uma observação.

**No TIL:** Mais adiante, rótulos poderão servir como alvo em tarefas supervisionadas.

**Exemplo:** duvida, reclamacao ou elogio.

**Primeira aula:** 01

## Classe

**English:** Class

Uma das categorias possíveis em um problema de classificação.

**No TIL:** Se reclamacao, elogio e duvida são rótulos possíveis, cada um representa uma classe.

**Exemplo:** A classe reclamacao.

**Primeira aula:** 01

## Texto bruto

**English:** Raw text

Texto em sua forma original ou minimamente processada antes de transformações para análise ou modelagem.

**No TIL:** A coluna text da Aula 1 contém texto bruto.

**Exemplo:** Meu pedido ainda não chegou.

**Primeira aula:** 01

## Valor ausente

**English:** Missing value

Campo cujo valor esperado está ausente ou indefinido.

**No TIL:** Um label ausente é diferente de um texto vazio e pode exigir tratamento diferente.

**Exemplo:** label igual a None.

**Primeira aula:** 01

## Duplicata

**English:** Duplicate

Observação ou valor repetido que aparece mais de uma vez em um dataset.

**No TIL:** Duplicatas devem ser investigadas antes de serem removidas automaticamente.

**Exemplo:** Duas mensagens com o mesmo texto.

**Primeira aula:** 01

## Runtime

**English:** Runtime

Ambiente de software e sistema no qual o código é efetivamente executado.

**No TIL:** Inclui versão do Python, sistema operacional, diretório de trabalho e bibliotecas disponíveis.

**Exemplo:** Kaggle executando Python em Linux.

**Primeira aula:** 00

## Output

**English:** Output

Qualquer resultado produzido pela execução de código.

**No TIL:** Pode ser um valor exibido, tabela, arquivo, métrica, log ou gráfico.

**Exemplo:** til_environment_evidence.json.

**Primeira aula:** 00

## Experimento

**English:** Experiment

Procedimento estruturado concebido para testar uma hipótese ou validar uma suposição.

**No TIL:** Os experimentos do TIL registram objetivo, hipótese, ambiente, procedimento, evidência, resultado e conclusão.

**Exemplo:** EDU-INFRA-001.

**Primeira aula:** 00

## Source of truth

**English:** Source of truth

Local considerado a versão autoritativa e canônica de um artefato.

**No TIL:** GitHub é o source of truth do TIL; Kaggle é o ambiente principal de execução.

**Exemplo:** O notebook canônico está no repositório GitHub.

**Primeira aula:** 00

## Versionamento

**English:** Versioning

Rastreamento sistemático de alterações em código, documentos, dados ou outros artefatos ao longo do tempo.

**No TIL:** Git/GitHub mantém a história canônica; Kaggle Versions registra versões de execução.

**Exemplo:** Um commit que altera uma aula.

**Primeira aula:** 00

## Feature

**English:** Feature

Característica mensurável ou codificada utilizada como entrada de um modelo analítico ou preditivo.

**No TIL:** O texto bruto ainda não é uma matriz numérica de features; aulas futuras mostrarão como representá-lo.

**Exemplo:** Contagens de termos ou valores TF-IDF.

**Primeira aula:** 01

## Modelo

**English:** Model

Representação matemática ou computacional utilizada para descrever padrões ou produzir previsões.

**No TIL:** Modelos só entram depois que o curso estabelece dados, representação e avaliação.

**Exemplo:** Um classificador treinado para prever categorias de documentos.

**Primeira aula:** 01

## Classificação

**English:** Classification

Tarefa preditiva em que uma observação é atribuída a uma entre várias classes predefinidas.

**No TIL:** O TIL usará classificação em problemas de documentos e mensagens.

**Exemplo:** Classificar uma mensagem como reclamacao, elogio ou duvida.

**Primeira aula:** 01

## Bag-of-Words

**English:** Bag-of-Words

Representação textual que descreve um documento pelas ocorrências dos termos de um vocabulário, sem preservar diretamente a ordem completa das palavras.

**No TIL:** Na Aula 3, Bag-of-Words é a primeira ponte entre texto e uma representação numérica utilizável por modelos tradicionais.

**Exemplo:** As palavras de um documento tornam-se colunas de uma matriz e seus valores representam contagens.

**Primeira aula:** 03

## Vocabulário

**English:** Vocabulary

Conjunto de termos distintos reconhecidos por uma representação textual em um corpus.

**No TIL:** Cada termo do vocabulário produzido pelo CountVectorizer pode se tornar uma feature.

**Exemplo:** atendimento, excelente, gostei e não.

**Primeira aula:** 03

## Matriz documento-termo

**English:** Document-term matrix

Matriz em que as linhas representam documentos, as colunas representam termos e os valores representam alguma medida associada à ocorrência desses termos.

**No TIL:** Na Aula 3, os valores são contagens produzidas pelo CountVectorizer.

**Exemplo:** Uma linha por mensagem e uma coluna por palavra do vocabulário.

**Primeira aula:** 03

## Matriz esparsa

**English:** Sparse matrix

Estrutura matricial eficiente para dados em que a maioria dos valores é zero.

**No TIL:** Representações textuais costumam ser esparsas porque cada documento contém apenas uma pequena parte do vocabulário total.

**Exemplo:** A saída padrão de CountVectorizer antes de chamar toarray().

**Primeira aula:** 03

## CountVectorizer

**English:** CountVectorizer

Classe do scikit-learn que transforma uma coleção de documentos textuais em uma matriz de contagens de tokens.

**No TIL:** É a ferramenta usada na Aula 3 para construir vocabulário, features e a matriz Bag-of-Words.

**Exemplo:** vectorizer.fit_transform(texts).

**Primeira aula:** 03

## TF

**English:** Term Frequency

Medida da frequência de um termo dentro de um documento.

**No TIL:** Na Aula 4, TF compõe o primeiro fator da ponderação TF-IDF.

**Exemplo:** Quantas vezes uma palavra aparece em uma mensagem.

**Primeira aula:** 04

## IDF

**English:** Inverse Document Frequency

Medida que reduz o peso de termos presentes em muitos documentos e aumenta o peso relativo de termos mais raros no corpus.

**No TIL:** Na Aula 4, IDF ajuda a diferenciar termos comuns de termos mais discriminantes.

**Exemplo:** atendimento recebe menor IDF quando aparece em todos os documentos.

**Primeira aula:** 04

## TF-IDF

**English:** TF-IDF

Técnica de ponderação que combina frequência de termo no documento e raridade do termo no corpus.

**No TIL:** Na Aula 4, TF-IDF transforma documentos em features ponderadas mais informativas do que simples contagens em muitos cenários.

**Exemplo:** termos específicos recebem peso maior do que termos presentes em todos os documentos.

**Primeira aula:** 04

## TfidfVectorizer

**English:** TfidfVectorizer

Classe do scikit-learn que converte documentos textuais em uma matriz de features ponderadas por TF-IDF.

**No TIL:** É a ferramenta principal utilizada na Aula 4.

**Exemplo:** vectorizer.fit_transform(texts).

**Primeira aula:** 04

## Aprendizagem supervisionada

**English:** Supervised learning

Abordagem de Machine Learning em que o modelo aprende a partir de exemplos associados a respostas conhecidas.

**No TIL:** Na Aula 5, cada texto possui um rótulo conhecido usado durante o treinamento.

**Exemplo:** Mensagens rotuladas como duvida, reclamacao ou elogio.

**Primeira aula:** 05

## Divisão treino/teste

**English:** Train/test split

Separação de um dataset em uma parte usada para treinamento e outra reservada para avaliação.

**No TIL:** Na Aula 5, train_test_split evita avaliar o modelo apenas nos exemplos usados para aprender.

**Exemplo:** 67% dos exemplos para treino e 33% para teste.

**Primeira aula:** 05

## Multinomial Naive Bayes

**English:** Multinomial Naive Bayes

Algoritmo probabilístico frequentemente usado como baseline em classificação de texto com features de contagem ou ponderadas.

**No TIL:** Na Aula 5, MultinomialNB recebe features TF-IDF e aprende a prever classes.

**Exemplo:** MultinomialNB() dentro de um Pipeline.

**Primeira aula:** 05

## Acurácia

**English:** Accuracy

Proporção de previsões corretas entre todas as previsões realizadas.

**No TIL:** Na Aula 5, a acurácia é apresentada como uma primeira métrica, com a ressalva de que não deve ser interpretada isoladamente.

**Exemplo:** 3 acertos em 4 previsões correspondem a acurácia 0,75.

**Primeira aula:** 05

## Matriz de confusão

**English:** Confusion matrix

Tabela que cruza classes reais e previstas para mostrar acertos e tipos de erro de um classificador.

**No TIL:** Na Aula 6, a matriz de confusão permite observar quais classes estão sendo confundidas.

**Exemplo:** Linhas representam classes reais e colunas classes previstas.

**Primeira aula:** 06

## Precisão

**English:** Precision

Proporção de previsões de uma classe que estão corretas.

**No TIL:** Na Aula 6, precisão é discutida quando falsos positivos têm custo relevante.

**Exemplo:** Entre tudo que o modelo chamou de reclamacao, quanto realmente era reclamacao.

**Primeira aula:** 06

## Recall

**English:** Recall

Proporção de exemplos reais de uma classe que o modelo conseguiu identificar.

**No TIL:** Na Aula 6, recall é discutido quando perder exemplos positivos é especialmente custoso.

**Exemplo:** Entre todas as reclamações reais, quantas foram detectadas.

**Primeira aula:** 06

## F1-score

**English:** F1-score

Média harmônica entre precisão e recall.

**No TIL:** Na Aula 6, F1-score é apresentado como uma forma de equilibrar as duas métricas.

**Exemplo:** Útil quando precisão e recall precisam ser considerados em conjunto.

**Primeira aula:** 06

## Macro average

**English:** Macro average

Média simples de uma métrica calculada separadamente para cada classe.

**No TIL:** Na Aula 6, macro average ajuda a dar o mesmo peso a todas as classes.

**Exemplo:** Média dos F1-scores das classes sem ponderação por tamanho.

**Primeira aula:** 06

## Weighted average

**English:** Weighted average

Média de uma métrica ponderada pelo número de exemplos de cada classe.

**No TIL:** Na Aula 6, weighted average é comparada à macro average em cenários com classes de tamanhos diferentes.

**Exemplo:** Classes maiores contribuem mais para a média.

**Primeira aula:** 06

## Validação cruzada

**English:** Cross-validation

Estratégia de avaliação que divide os dados de treinamento em múltiplas partes e alterna quais partes são usadas para treino e validação.

**No TIL:** Na Aula 7, validação cruzada permite comparar configurações sem usar o conjunto de teste final.

**Exemplo:** Validação cruzada com 3 folds.

**Primeira aula:** 07

## Hiperparâmetro

**English:** Hyperparameter

Configuração definida antes do treinamento que controla o comportamento de um algoritmo ou pipeline.

**No TIL:** Na Aula 7, ngram_range, min_df e alpha são hiperparâmetros ajustados.

**Exemplo:** classifier__alpha igual a 0.5 ou 1.0.

**Primeira aula:** 07

## Grid Search

**English:** Grid Search

Estratégia de busca que avalia sistematicamente combinações predefinidas de hiperparâmetros.

**No TIL:** Na Aula 7, GridSearchCV combina Grid Search e validação cruzada para selecionar configurações.

**Exemplo:** Testar diferentes valores de ngram_range, min_df e alpha.

**Primeira aula:** 07

## Overfitting

**English:** Overfitting

Situação em que um modelo ou processo de seleção se ajusta excessivamente aos dados observados e perde capacidade de generalização.

**No TIL:** Na Aula 7, olhar repetidamente o conjunto de teste durante o tuning é apresentado como risco de overfitting ao teste.

**Exemplo:** Escolher repetidamente configurações pela melhor nota no teste final.

**Primeira aula:** 07

## Token

**English:** Token

Unidade resultante da segmentação de um texto para processamento computacional.

**No TIL:** Na Aula 2, começamos tratando palavras como tokens, embora outras técnicas possam usar subpalavras ou caracteres.

**Exemplo:** Na frase "atendimento excelente", atendimento e excelente podem ser tokens.

**Primeira aula:** 02

## Tokenização

**English:** Tokenization

Processo de dividir texto em unidades menores chamadas tokens.

**No TIL:** Na Aula 2, comparamos uma estratégia simples com split e uma tokenização baseada em expressão regular.

**Exemplo:** '"atendimento excelente" se torna ["atendimento", "excelente"].'

**Primeira aula:** 02

## Normalização textual

**English:** Text normalization

Conjunto de transformações aplicadas para reduzir variações superficiais do texto preservando a informação relevante ao problema.

**No TIL:** Na Aula 2, usamos minúsculas e remoção de espaços nas extremidades como exemplos simples.

**Exemplo:** '" ATENDIMENTO " se torna "atendimento".'

**Primeira aula:** 02

## Expressão regular

**English:** Regular expression

Linguagem compacta de padrões usada para localizar, validar ou extrair sequências de caracteres.

**No TIL:** Na Aula 2, a biblioteca padrão re é usada para extrair tokens com um padrão simples.

**Exemplo:** re.findall(r"\\b\\w+\\b", text).

**Primeira aula:** 02

## N-gram

**English:** N-gram

Sequência de n tokens consecutivos usada como unidade de representação textual.

**No TIL:** Na Aula 8, n-grams preservam parte do contexto local que se perde quando usamos apenas palavras isoladas.

**Exemplo:** Em "não gostei", "não gostei" é um bigrama.

**Primeira aula:** 08

## Unigrama

**English:** Unigram

N-gram formado por um único token.

**No TIL:** Na Aula 8, unigramas representam o caso tradicional de palavras isoladas.

**Exemplo:** "atendimento" é um unigrama.

**Primeira aula:** 08

## Bigrama

**English:** Bigram

N-gram formado por dois tokens consecutivos.

**No TIL:** Na Aula 8, bigramas mostram como combinações como "não gostei" podem se tornar features explícitas.

**Exemplo:** "não gostei" é um bigrama.

**Primeira aula:** 08

## Trigrama

**English:** Trigram

N-gram formado por três tokens consecutivos.

**No TIL:** Na Aula 8, trigramas ilustram o ganho de contexto e o aumento da dimensionalidade.

**Exemplo:** "não gostei do" é um trigrama.

**Primeira aula:** 08

## Dimensionalidade

**English:** Dimensionality

Número de dimensões ou features usadas para representar os dados.

**No TIL:** Na Aula 8, adicionar bigramas e trigramas aumenta o número de colunas da matriz textual.

**Exemplo:** Um vocabulário com 5000 features produz uma representação de dimensionalidade 5000.

**Primeira aula:** 08

## Embedding

**English:** Embedding

Representação vetorial aprendida que mapeia entidades, como palavras, para um espaço numérico contínuo.

**No TIL:** Na Aula 9, palavras deixam de ocupar uma dimensão exclusiva e passam a ser representadas por vetores densos.

**Exemplo:** atendimento pode ser representado por [0.18, -0.42, 0.77, ...].

**Primeira aula:** 09

## Vetor denso

**English:** Dense vector

Vetor em que a maior parte das posições contém valores informativos, em contraste com representações esparsas dominadas por zeros.

**No TIL:** Na Aula 9, embeddings de palavras são vetores densos de baixa dimensionalidade relativa.

**Exemplo:** "[0.18, -0.42, 0.77, 0.11]."

**Primeira aula:** 09

## Representação distribuída

**English:** Distributed representation

Representação em que a informação não está concentrada em uma única dimensão, mas distribuída por várias dimensões do vetor.

**No TIL:** Na Aula 9, o significado lexical é aproximado por padrões distribuídos aprendidos a partir do contexto.

**Exemplo:** Duas palavras semelhantes podem compartilhar padrões próximos em várias dimensões.

**Primeira aula:** 09

## Similaridade por cosseno

**English:** Cosine similarity

Medida de similaridade baseada no ângulo entre dois vetores.

**No TIL:** Na Aula 9, é usada para comparar embeddings de palavras.

**Exemplo:** Vetores com direções muito parecidas têm similaridade próxima de 1.

**Primeira aula:** 09

## Word2Vec

**English:** Word2Vec

Família de métodos neurais que aprende embeddings de palavras a partir de seus contextos de ocorrência.

**No TIL:** Na Aula 9, treinamos um pequeno Word2Vec com gensim apenas para observar o mecanismo.

**Exemplo:** Skip-gram tenta prever palavras de contexto a partir de uma palavra central.

**Primeira aula:** 09

## FastText

**English:** FastText

Método de embeddings que representa palavras também por unidades de subpalavras.

**No TIL:** Na Aula 9, FastText é apresentado como evolução útil para variações morfológicas e palavras raras.

**Exemplo:** Uma palavra pode ser composta por vários fragmentos de caracteres.

**Primeira aula:** 09

## Embedding estático

**English:** Static embedding

Embedding que atribui essencialmente a mesma representação a uma palavra independentemente do contexto em que ocorre.

**No TIL:** Na Aula 9, essa limitação prepara a transição futura para embeddings contextuais.

**Exemplo:** banco recebe a mesma representação em "banco aprovou" e "banco da praça".

**Primeira aula:** 09

## Embedding contextual

**English:** Contextual embedding

Representação vetorial cujo valor depende do contexto em que o token aparece.

**No TIL:** Na Aula 10, a mesma palavra recebe vetores diferentes em frases com sentidos distintos.

**Exemplo:** bank em contexto financeiro e bank em contexto geográfico.

**Primeira aula:** 10

## Atenção

**English:** Attention

Mecanismo que calcula pesos de relevância entre elementos de uma sequência para combinar informação contextual.

**No TIL:** Na Aula 10, atenção é introduzida como base para contextualizar tokens em Transformers.

**Exemplo:** Um token pode atribuir maior peso a palavras relevantes ao seu redor.

**Primeira aula:** 10

## Self-attention

**English:** Self-attention

Forma de atenção em que elementos da mesma sequência interagem entre si.

**No TIL:** Na Aula 10, self-attention permite que cada token considere os demais tokens da frase.

**Exemplo:** bank considera river em uma frase para construir sua representação contextual.

**Primeira aula:** 10

## Transformer

**English:** Transformer

Arquitetura neural baseada em mecanismos de atenção para processar sequências e construir representações contextualizadas.

**No TIL:** Na Aula 10, Transformers são apresentados como base de grande parte dos modelos modernos de linguagem.

**Exemplo:** BERT e muitos modelos autoregressivos usam arquitetura Transformer.

**Primeira aula:** 10

## Tokenização por subpalavras

**English:** Subword tokenization

Estratégia que divide palavras em unidades menores reutilizáveis para reduzir problemas de vocabulário e palavras raras.

**No TIL:** Na Aula 10, subwords são apresentados como unidades comuns em tokenizadores de Transformers.

**Exemplo:** Uma palavra rara pode ser dividida em fragmentos conhecidos pelo vocabulário.

**Primeira aula:** 10

## Modelo pré-treinado

**English:** Pretrained model

Modelo que já passou por treinamento em uma grande coleção de dados antes de ser reutilizado em outra tarefa.

**No TIL:** Na Aula 10, um encoder pré-treinado é usado apenas para inferência e observação de embeddings contextuais.

**Exemplo:** distilbert-base-uncased carregado para extrair representações.

**Primeira aula:** 10

## Fine-tuning

**English:** Fine-tuning

Processo de adaptar um modelo pré-treinado a uma tarefa específica usando dados rotulados da nova tarefa.

**No TIL:** Na Aula 11, um Transformer multilíngue é ajustado para classificar mensagens em três categorias.

**Exemplo:** Ajustar um encoder pré-treinado para prever duvida, reclamacao ou elogio.

**Primeira aula:** 11

## Transfer learning

**English:** Transfer learning

Estratégia de reutilizar conhecimento aprendido em uma tarefa ou domínio para acelerar ou melhorar o aprendizado em outra tarefa.

**No TIL:** Na Aula 11, o conhecimento linguístico do modelo pré-treinado é transferido para classificação de mensagens.

**Exemplo:** Reutilizar BERT em vez de treinar um modelo de linguagem do zero.

**Primeira aula:** 11

## Classificação de sequência

**English:** Sequence classification

Tarefa em que uma sequência textual inteira recebe uma classe ou rótulo.

**No TIL:** Na Aula 11, cada mensagem recebe uma das classes duvida, reclamacao ou elogio.

**Exemplo:** Classificar uma mensagem de atendimento em uma categoria.

**Primeira aula:** 11

## Época

**English:** Epoch

Uma passagem completa do algoritmo de treinamento por todos os exemplos do conjunto de treino.

**No TIL:** Na Aula 11, usamos uma única época para manter o experimento leve e didático.

**Exemplo:** num_train_epochs=1.

**Primeira aula:** 11

## Batch

**English:** Batch

Pequeno grupo de exemplos processados juntos durante uma etapa de treinamento.

**No TIL:** Na Aula 11, o batch size controla quantas mensagens entram em cada passo.

**Exemplo:** per_device_train_batch_size=4.

**Primeira aula:** 11

## Learning rate

**English:** Learning rate

Hiperparâmetro que controla o tamanho das atualizações aplicadas aos pesos durante o treinamento.

**No TIL:** Na Aula 11, usamos uma taxa pequena adequada ao fine-tuning de um modelo pré-treinado.

**Exemplo:** learning_rate=2e-5.

**Primeira aula:** 11

## Tokenizer

**English:** Tokenizer

Componente que converte texto em unidades e identificadores numéricos compatíveis com o vocabulário de um modelo.

**No TIL:** Na Aula 11, o tokenizer prepara as mensagens para entrada no Transformer.

**Exemplo:** AutoTokenizer.from_pretrained(...).

**Primeira aula:** 11

## Baseline

**English:** Baseline

Modelo ou resultado de referência usado para comparar abordagens mais complexas.

**No TIL:** Na Aula 12, modelos clássicos servem de referência para decidir se a complexidade de um Transformer se justifica.

**Exemplo:** TF-IDF + LinearSVC pode funcionar como baseline forte para classificação de texto.

**Primeira aula:** 12

## Regressão Logística

**English:** Logistic Regression

Modelo linear discriminativo usado para classificação ao estimar escores associados às classes.

**No TIL:** Na Aula 12, é comparada com Naive Bayes e LinearSVC usando a mesma representação TF-IDF.

**Exemplo:** LogisticRegression(max_iter=1000).

**Primeira aula:** 12

## LinearSVC

**English:** LinearSVC

Classificador SVM linear que busca uma fronteira de decisão com ampla margem entre classes.

**No TIL:** Na Aula 12, é usado como baseline forte para espaços textuais de alta dimensionalidade.

**Exemplo:** LinearSVC(random_state=42).

**Primeira aula:** 12

## Margem

**English:** Margin

Distância entre a fronteira de decisão e os exemplos mais próximos em modelos baseados em margem.

**No TIL:** Na Aula 12, ajuda a explicar a lógica do LinearSVC.

**Exemplo:** SVMs procuram separar classes com uma margem ampla.

**Primeira aula:** 12

## Coeficiente

**English:** Coefficient

Peso aprendido por um modelo linear para indicar a contribuição de uma feature à decisão.

**No TIL:** Na Aula 12, coeficientes do LinearSVC são inspecionados para identificar features fortemente associadas às classes.

**Exemplo:** Um coeficiente positivo alto pode favorecer uma classe específica.

**Primeira aula:** 12

## Falso positivo

**English:** False Positive

Caso negativo real que o modelo classificou incorretamente como positivo.

**No TIL:** Na Aula 13, falsos positivos são associados ao custo de alertas incorretos e revisões desnecessárias.

**Exemplo:** Uma transação legítima marcada como fraude.

**Primeira aula:** 13

## Falso negativo

**English:** False Negative

Caso positivo real que o modelo classificou incorretamente como negativo.

**No TIL:** Na Aula 13, falsos negativos representam casos importantes que o sistema deixou escapar.

**Exemplo:** Uma fraude real classificada como transação legítima.

**Primeira aula:** 13

## Especificidade

**English:** Specificity

Proporção dos negativos reais corretamente identificados como negativos.

**No TIL:** Na Aula 13, complementa o recall ao observar o comportamento sobre a classe negativa.

**Exemplo:** TN / (TN + FP).

**Primeira aula:** 13

## Balanced Accuracy

**English:** Balanced Accuracy

Métrica que dá peso equilibrado ao desempenho entre classes, reduzindo o efeito de desbalanceamento.

**No TIL:** Na Aula 13, é apresentada como alternativa à acurácia simples em cenários desbalanceados.

**Exemplo:** No caso binário, pode ser vista como a média entre recall e especificidade.

**Primeira aula:** 13

## Support

**English:** Support

Quantidade de exemplos reais pertencentes a uma classe em um conjunto avaliado.

**No TIL:** Na Aula 13, support ajuda a entender por que weighted averages podem ser dominadas por classes maiores.

**Exemplo:** Uma classe com 900 exemplos tem support muito maior que outra com 20.

**Primeira aula:** 13

## Threshold de decisão

**English:** Decision Threshold

Valor de corte usado para transformar um score ou probabilidade em uma decisão de classe.

**No TIL:** Na Aula 13, alterar o threshold mostra o trade-off entre precision e recall.

**Exemplo:** score >= 0.50 implica classe positiva.

**Primeira aula:** 13

## Taxa de abstenção

**English:** Abstention Rate

Proporção de casos em que o sistema evita emitir uma decisão automática e encaminha o caso para outro fluxo.

**No TIL:** Na Aula 13, aparece como indicador operacional ao lado de qualidade e latência.

**Exemplo:** O modelo abstém em 8% dos casos e envia esses casos para revisão humana.

**Primeira aula:** 13

## Proxy didático

**English:** Didactic proxy

Representação simplificada usada para aproximar um conceito, custo, comportamento ou consequência real com finalidade de aprendizagem, sem pretender reproduzir toda a complexidade do fenômeno original.

**No TIL:** Na Aula 13 e no Metric Scenario Lab, valores monetários atribuídos a erros podem funcionar como proxies didáticos para tornar trade-offs visíveis e comparáveis. Eles não devem ser confundidos com uma valoração completa de consequências humanas, éticas, sociais ou regulatórias.

**Exemplo:** Atribuir R$ 500 a um falso negativo em uma simulação médica pode ajudar a comparar cenários, mas esse valor não representa o valor de uma vida nem esgota o impacto de um diagnóstico perdido.

**Primeira aula:** 13

## Trade-off

**English:** Trade-off

Situação em que melhorar uma dimensão de uma decisão tende a piorar outra, exigindo equilíbrio entre objetivos que não podem ser maximizados simultaneamente.

**No TIL:** Na Aula 13, reduzir o threshold pode aumentar o recall e diminuir falsos negativos, mas também aumentar falsos positivos e reduzir a precisão. O melhor ponto depende do contexto, dos custos e do objetivo do sistema.

**Exemplo:** Em triagem médica, aceitar mais falsos positivos pode ser um trade-off razoável se isso reduzir significativamente o risco de deixar pacientes graves sem encaminhamento.

**Primeira aula:** 13

## Média harmônica

**English:** Harmonic Mean

Tipo de média que dá influência relativamente maior aos valores menores e, por isso, é útil quando um resultado só deve ser considerado forte se todos os componentes combinados também forem fortes.

**No TIL:** No F1-score, a média harmônica combina Precisão e Recall e penaliza desequilíbrios: uma métrica muito alta não compensa facilmente a outra muito baixa.

**Exemplo:** Com Precisão de 0,90 e Recall de 0,30, a média aritmética é 0,60, enquanto o F1, baseado na média harmônica, é 0,45.

**Primeira aula:** 13

## Roteamento de modelos

**English:** Model Routing

Estratégia que decide qual modelo, ferramenta ou caminho de execução deve receber cada entrada com base em critérios como dificuldade, confiança, custo, latência ou risco.

**No TIL:** Na Aula 13C, o roteador pode manter casos simples no modelo econômico e encaminhar casos de baixa confiança para uma camada mais forte.

**Exemplo:** Uma mensagem curta e inequívoca pode ser classificada pelo baseline, enquanto um caso ambíguo é encaminhado ao Transformer.

**Primeira aula:** 13C

## Orquestração de modelos

**English:** Model Orchestration

Coordenação de múltiplos modelos e etapas de processamento em um fluxo único, incluindo regras de roteamento, avaliação, revisão, fallback e escalonamento.

**No TIL:** A Aula 13C compara estratégias single, cascade e critique para mostrar que o sistema pode ser mais importante do que um modelo isolado.

**Exemplo:** Um modelo econômico gera a primeira resposta, um gate avalia a qualidade e um modelo premium é acionado apenas quando necessário.

**Primeira aula:** 13C

## Quality gate

**English:** Quality Gate

Regra ou mecanismo de avaliação que decide se uma saída possui qualidade suficiente para ser aceita ou se precisa ser rejeitada, revisada ou escalada.

**No TIL:** No simulador 13C, tornar o gate mais rigoroso aumenta a parcela de casos que segue para a camada premium e altera qualidade, custo e latência.

**Exemplo:** Se a confiança do classificador ficar abaixo de 0,70, o caso pode ser encaminhado para um modelo mais forte ou revisão humana.

**Primeira aula:** 13C

## Taxa de escalonamento

**English:** Escalation Rate

Proporção de casos que deixa a camada inicial e é encaminhada para uma etapa mais cara, mais lenta, mais especializada ou humana.

**No TIL:** Na Aula 13C, a taxa de escalonamento é uma métrica operacional central para entender quanto o cascade realmente usa a camada premium.

**Exemplo:** Uma taxa de 25% significa que um em cada quatro casos segue além do modelo inicial.

**Primeira aula:** 13C

## Função de utilidade

**English:** Utility Function

Função que combina diferentes objetivos em uma pontuação comum para tornar explícitas as prioridades usadas em uma decisão.

**No TIL:** O simulador 13C usa uma função simples que recompensa qualidade e penaliza custo e latência, com pesos definidos pelo aluno.

**Exemplo:** U = wq·Q − wc·C − wl·L permite comparar sistemas quando qualidade, custo e latência têm importâncias diferentes.

**Primeira aula:** 13C

## Sistema composto de IA

**English:** Compound AI System

Sistema de IA formado por múltiplos componentes coordenados, como modelos, ferramentas, recuperadores, regras, verificadores e etapas humanas.

**No TIL:** A Aula 13C amplia a avaliação do modelo isolado para a avaliação do sistema completo, incluindo roteamento, gates, custo, latência e revisão.

**Exemplo:** Um baseline classifica primeiro, um Transformer trata casos difíceis e um humano revisa situações críticas.

**Primeira aula:** 13C

## Custo por inferência

**English:** Cost per Inference

Custo associado ao processamento de uma entrada pelo sistema, podendo incluir computação, tokens, chamadas de API, infraestrutura e etapas humanas.

**No TIL:** No 13C, o custo pode ser informado em unidade monetária ou índice relativo, desde que a unidade seja consistente entre os sistemas comparados.

**Exemplo:** Se mil classificações custam R$ 12 em recursos computacionais, o custo médio por inferência é R$ 0,012.

**Primeira aula:** 13C

## Large Language Model (LLM)

**English:** Large Language Model (LLM)

Modelo de linguagem de grande escala treinado em grandes volumes de dados para aprender padrões estatísticos de linguagem e executar tarefas como geração, transformação e análise de texto.

**No TIL:** Na Aula 14, LLM é tratado como uma classe de modelo com capacidade generativa ampla, não como substituto automático de classificadores, encoders ou regras.

**Exemplo:** Um LLM pode receber uma instrução e produzir um resumo em linguagem natural.

**Primeira aula:** 14

## Modelo autoregressivo

**English:** Autoregressive Model

Modelo que produz uma sequência estimando a distribuição do próximo elemento com base nos elementos anteriores já presentes no contexto.

**No TIL:** Na Aula 14, a geração textual é apresentada como repetição de next-token prediction: o token escolhido passa a integrar o contexto da próxima etapa.

**Exemplo:** Após o contexto “O atendimento foi”, o modelo estima probabilidades para possíveis próximos tokens.

**Primeira aula:** 14

## Prompt

**English:** Prompt

Texto ou conjunto de instruções e dados fornecidos ao modelo como parte do contexto para orientar uma resposta ou geração.

**No TIL:** Na Aula 14, prompt é tratado como entrada contextual do modelo, não como garantia de comportamento correto.

**Exemplo:** “Resuma o atendimento em três frases” é uma instrução que pode compor um prompt.

**Primeira aula:** 14

## Contexto

**English:** Context

Conjunto de tokens e informações disponíveis ao modelo no momento em que ele calcula sua próxima saída.

**No TIL:** Na Aula 14, o contexto pode incluir instruções, exemplos, texto do usuário e tokens já gerados.

**Exemplo:** Uma instrução, um trecho de documento e a resposta parcial podem coexistir no contexto.

**Primeira aula:** 14

## Janela de contexto

**English:** Context Window

Limite de contexto que um modelo consegue considerar em uma execução, normalmente expresso em quantidade de tokens.

**No TIL:** Na Aula 14, a janela de contexto conecta capacidade do modelo a custo, latência e necessidade de selecionar informação relevante.

**Exemplo:** Um texto maior do que a janela disponível precisa ser reduzido, segmentado ou tratado por outra estratégia.

**Primeira aula:** 14

## Logits

**English:** Logits

Valores numéricos não normalizados produzidos por um modelo antes de serem convertidos em probabilidades.

**No TIL:** Na Aula 14, logits didáticos são transformados por softmax para visualizar uma distribuição sobre possíveis próximos tokens.

**Exemplo:** Os valores 2.2, 1.5 e 0.7 podem ser logits associados a três tokens candidatos.

**Primeira aula:** 14

## Geração

**English:** Generation

Processo de produzir uma sequência de saída a partir de um modelo, frequentemente escolhendo tokens sucessivos condicionados ao contexto.

**No TIL:** Na Aula 14, geração é contrastada com classificação para mostrar que produzir texto novo é uma capacidade diferente de escolher uma classe.

**Exemplo:** Produzir um resumo livre a partir de uma conversa é uma tarefa de geração.

**Primeira aula:** 14

## Greedy decoding

**English:** Greedy Decoding

Estratégia de decodificação que escolhe, em cada etapa, o token de maior probabilidade disponível.

**No TIL:** Na Aula 14, greedy decoding serve como referência determinística para comparar com estratégias de sampling.

**Exemplo:** Se “ótimo” tem a maior probabilidade, greedy decoding escolhe “ótimo” como próximo token.

**Primeira aula:** 14

## Sampling

**English:** Sampling

Estratégia de seleção em que o próximo token é sorteado de acordo com uma distribuição de probabilidades, possivelmente modificada por parâmetros de decodificação.

**No TIL:** Na Aula 14, sampling é usado para mostrar por que duas gerações podem divergir mesmo a partir do mesmo contexto.

**Exemplo:** Tokens com probabilidades 0,6 e 0,3 podem ambos ser escolhidos em execuções diferentes.

**Primeira aula:** 14

## Temperature

**English:** Temperature

Parâmetro de decodificação que altera a concentração da distribuição usada para selecionar tokens.

**No TIL:** Na Aula 14, temperature é interpretada probabilisticamente: valores menores tendem a concentrar a distribuição e valores maiores tendem a espalhá-la.

**Exemplo:** Aplicar softmax(logits / temperature) com temperature menor pode aumentar a dominância do token mais provável.

**Primeira aula:** 14

## Top-k

**English:** Top-k

Estratégia de decodificação que restringe a escolha aos k tokens de maior probabilidade em uma etapa de geração.

**No TIL:** Na Aula 14, top-k mostra como limitar o conjunto de candidatos sem confundir restrição de amostragem com garantia de qualidade.

**Exemplo:** Com top-k = 2, apenas os dois tokens mais prováveis permanecem candidatos ao próximo passo.

**Primeira aula:** 14

## Top-p

**English:** Top-p

Estratégia de decodificação que mantém o menor conjunto de tokens cuja probabilidade acumulada atinge um limiar p.

**No TIL:** Na Aula 14, top-p é apresentado como filtro adaptativo de candidatos, também conhecido como nucleus sampling.

**Exemplo:** Com top-p = 0,80, o conjunto é ampliado até que a soma das probabilidades alcance pelo menos 80%.

**Primeira aula:** 14

## Saída estruturada

**English:** Structured Output

Saída gerada segundo uma estrutura ou contrato explícito de campos, tipos ou formato que pode ser validado programaticamente.

**No TIL:** Na Aula 14, structured output separa a capacidade de gerar conteúdo da necessidade de verificar se a resposta cumpre um schema esperado.

**Exemplo:** Um objeto JSON com os campos sentiment e confidence pode ser validado após a geração.

**Primeira aula:** 14

## Alucinação

**English:** Hallucination

Termo usado para descrever saídas geradas que apresentam conteúdo não sustentado pelo contexto, pela evidência disponível ou pelos fatos relevantes, apesar de poderem parecer plausíveis.

**No TIL:** Na Aula 14, o termo é usado com cautela e não substitui a análise de tipos específicos de falha, como formato inválido, perda de restrição ou erro factual.

**Exemplo:** O modelo afirmar um dado inexistente em um documento fornecido pode ser tratado como uma forma de alucinação.

**Primeira aula:** 14

## Retrieval

**English:** Information Retrieval

Processo de localizar e ordenar itens potencialmente relevantes para uma consulta dentro de uma coleção.

**No TIL:** Na Aula 15, retrieval é estudado separadamente de generation para tornar observável como evidências são encontradas antes de qualquer resposta ser gerada.

**Exemplo:** Buscar os documentos mais relevantes para a consulta “como solicitar reembolso”.

**Primeira aula:** 15

## Consulta

**English:** Query

Representação da necessidade de informação usada para pesquisar uma coleção.

**No TIL:** Na Aula 15, a query é comparada com documentos ou chunks para produzir scores e um ranking.

**Exemplo:** “qual é o prazo do reembolso” é uma query sobre o corpus.

**Primeira aula:** 15

## Busca lexical

**English:** Lexical Search

Busca baseada principalmente na correspondência e ponderação de termos presentes na consulta e nos documentos.

**No TIL:** Na Aula 15, TF-IDF e cosine similarity formam a referência lexical para comparar query e documentos.

**Exemplo:** Uma consulta contendo “reembolso” tende a recuperar documentos que também contêm esse termo.

**Primeira aula:** 15

## Busca semântica

**English:** Semantic Search

Busca que compara representações vetoriais com o objetivo de aproximar itens por significado, não apenas por coincidência literal de termos.

**No TIL:** Na Aula 15, vetores densos didáticos ilustram como expressões lexicalmente diferentes podem ficar próximas em um espaço semântico.

**Exemplo:** “recuperar senha” e “esqueci minha credencial” podem receber alta similaridade mesmo usando palavras diferentes.

**Primeira aula:** 15

## Ranking

**English:** Ranking

Ordenação de candidatos segundo um score ou critério de relevância para uma consulta.

**No TIL:** Na Aula 15, o ranking torna visível quais documentos ou chunks são priorizados por um método de retrieval.

**Exemplo:** D2 pode ocupar a posição 1 porque obteve o maior score para a query de reembolso.

**Primeira aula:** 15

## Score de retrieval

**English:** Retrieval Score

Valor produzido por um método de retrieval para representar a proximidade ou relevância relativa entre uma consulta e um item.

**No TIL:** Na Aula 15, cosine similarity é usada como score em exemplos lexicais e semânticos.

**Exemplo:** Um score de 0,62 pode posicionar um documento acima de outro com 0,31 para a mesma query.

**Primeira aula:** 15

## Top-k de retrieval

**English:** Top-k Retrieval

Seleção dos k itens mais bem ranqueados por um sistema de retrieval.

**No TIL:** Na Aula 15, top-k de retrieval é explicitamente diferenciado do top-k usado na decodificação de geração.

**Exemplo:** Top-k = 3 devolve os três documentos com maior score para a consulta.

**Primeira aula:** 15

## Chunk

**English:** Chunk

Unidade segmentada de um documento usada como item independente para processamento ou recuperação.

**No TIL:** Na Aula 15, sentenças são usadas como chunks para observar como a granularidade altera o ranking.

**Exemplo:** Uma sentença sobre prazo de reembolso pode ser um chunk separado de outras informações do mesmo documento.

**Primeira aula:** 15

## Chunking

**English:** Chunking

Processo de dividir documentos em unidades menores para indexação, recuperação ou processamento.

**No TIL:** Na Aula 15, chunking mostra o trade-off entre contexto amplo e precisão local na recuperação.

**Exemplo:** Dividir um documento longo em sentenças antes de calcular scores de retrieval.

**Primeira aula:** 15

## Overlap

**English:** Overlap

Trecho compartilhado entre chunks adjacentes para reduzir perda de contexto nas fronteiras de segmentação.

**No TIL:** Na Aula 15, overlap é introduzido conceitualmente como uma decisão de chunking que aumenta redundância e custo do índice.

**Exemplo:** Dois chunks consecutivos podem compartilhar a última sentença do primeiro como primeira sentença do segundo.

**Primeira aula:** 15

## Grounding

**English:** Grounding

Prática de vincular uma resposta, afirmação ou decisão a evidências explicitamente disponíveis e recuperáveis.

**No TIL:** Na Aula 15, grounding é demonstrado sem LLM: a resposta determinística é construída apenas a partir do evidence pack recuperado.

**Exemplo:** Responder o prazo de reembolso citando o chunk que contém exatamente essa informação.

**Primeira aula:** 15

## Evidence pack

**English:** Evidence Pack

Conjunto organizado de evidências recuperadas e seus metadados preparado para sustentar uma resposta, decisão ou etapa posterior do sistema.

**No TIL:** Na Aula 15, o evidence pack contém query, identificador do trecho, texto recuperado e retrieval score.

**Exemplo:** Um objeto com query, C3, o texto do chunk e seu score de similaridade.

**Primeira aula:** 15

## Retrieval-Augmented Generation (RAG)

**English:** Retrieval-Augmented Generation (RAG)

Arquitetura que combina recuperação de evidências com geração, inserindo informação recuperada no contexto usado para produzir a resposta.

**No TIL:** Na Aula 16, RAG é decomposto em retrieval, seleção de evidência, construção de contexto, geração, grounding e avaliação.

**Exemplo:** Uma pergunta recupera dois trechos relevantes e o gerador produz a resposta usando apenas esses trechos.

**Primeira aula:** 16

## Generation-only

**English:** Generation-only

Configuração em que a resposta é produzida sem uma etapa explícita de retrieval de evidências externas.

**No TIL:** Na Aula 16, generation-only funciona como baseline arquitetural para comparar com o fluxo RAG.

**Exemplo:** Responder uma pergunta diretamente a partir do prompt sem consultar o corpus didático.

**Primeira aula:** 16

## Construção de contexto

**English:** Context Construction

Etapa que organiza instruções, consulta e evidências recuperadas em uma entrada estruturada para o gerador.

**No TIL:** Na Aula 16, o contexto é mostrado explicitamente para que o aluno veja quais trechos chegam à etapa de geração.

**Exemplo:** Combinar instrução, C1 e C2 recuperados e a pergunta em um único bloco de entrada.

**Primeira aula:** 16

## Resposta fundamentada

**English:** Grounded Answer

Resposta cuja afirmação pode ser rastreada até evidências explicitamente disponíveis no contexto ou no evidence pack.

**No TIL:** Na Aula 16, uma resposta só é considerada grounded quando a informação usada aparece nas evidências recuperadas.

**Exemplo:** Responder “cinco dias úteis” e indicar C3 como fonte.

**Primeira aula:** 16

## Groundedness

**English:** Groundedness

Grau em que as afirmações de uma resposta são sustentadas pelas evidências fornecidas ao sistema.

**No TIL:** Na Aula 16, groundedness é tratada como propriedade distinta de fluência ou plausibilidade.

**Exemplo:** Uma resposta pode soar bem, mas ter groundedness baixa se incluir fatos ausentes do evidence pack.

**Primeira aula:** 16

## Atribuição de fonte

**English:** Source Attribution

Associação explícita entre uma afirmação da resposta e a fonte ou trecho que a sustenta.

**No TIL:** Na Aula 16, attribution torna a origem da resposta auditável e separa resposta correta de resposta rastreável.

**Exemplo:** A resposta indica “[C2]” ao lado da informação usada.

**Primeira aula:** 16

## Falha de retrieval

**English:** Retrieval Failure

Falha em que a etapa de retrieval não recupera a evidência necessária ou prioriza evidência inadequada.

**No TIL:** Na Aula 16, esse tipo de falha é separado de erros posteriores de contexto ou geração.

**Exemplo:** O corpus contém a resposta, mas o trecho correto não aparece no top-k.

**Primeira aula:** 16

## Falha de contexto

**English:** Context Failure

Falha em que evidências adequadas foram recuperadas, mas são organizadas, truncadas ou apresentadas de forma que prejudica a etapa seguinte.

**No TIL:** Na Aula 16, context failure mostra que retrieval correto não garante um contexto útil.

**Exemplo:** O trecho correto é recuperado, mas fica fora do bloco entregue ao gerador.

**Primeira aula:** 16

## Falha de geração

**English:** Generation Failure

Falha em que o contexto contém evidência suficiente, mas a saída gerada ignora, distorce ou extrapola essa evidência.

**No TIL:** Na Aula 16, generation failure é isolada das falhas de retrieval para facilitar diagnóstico e observabilidade.

**Exemplo:** O contexto informa cinco dias úteis, mas a resposta afirma dez dias.

**Primeira aula:** 16

## Evidência insuficiente

**English:** Insufficient Evidence

Condição em que as evidências disponíveis não sustentam de forma adequada uma resposta específica.

**No TIL:** Na Aula 16, o sistema deve reconhecer essa condição e preferir abstention, ampliar a busca ou escalar.

**Exemplo:** Nenhum chunk recuperado contém informação sobre o prazo solicitado.

**Primeira aula:** 16

## Factualidade

**English:** Factuality

Grau em que uma afirmação ou resposta corresponde aos fatos ou à realidade relevante.

**No TIL:** Na Aula 16, factualidade é diferenciada de groundedness: uma resposta pode estar apoiada em uma fonte e ainda estar errada se a fonte estiver incorreta ou desatualizada.

**Exemplo:** A resposta cita corretamente um documento antigo que afirma prazo de dez dias, embora a regra atual seja cinco.

**Primeira aula:** 16

## Governança da evidência

**English:** Evidence Governance

Conjunto de práticas para controlar origem, autoridade, validade, atualização, versionamento e uso de evidências em um sistema.

**No TIL:** Na Aula 16, governança da evidência explica por que retrieval e grounding tecnicamente corretos não garantem factualidade.

**Exemplo:** O sistema só considera documentos vigentes, aprovados e com fonte identificada.

**Primeira aula:** 16

## Atualidade da evidência

**English:** Freshness

Propriedade que indica quão atual e ainda vigente é uma evidência para a decisão ou pergunta em análise.

**No TIL:** Na Aula 16, freshness aparece como fator de governança capaz de tornar uma resposta grounded porém factualmente incorreta quando a fonte está desatualizada.

**Exemplo:** Uma política publicada em 2024 foi substituída por uma versão de 2026.

**Primeira aula:** 16

## Nível de autoridade

**English:** Authority Level

Indicação da força ou prioridade de uma fonte para sustentar uma afirmação, decisão ou política.

**No TIL:** Na Aula 16, authority level ajuda a diferenciar fontes oficiais, secundárias ou informais quando há evidências conflitantes.

**Exemplo:** Uma norma oficial vigente tem prioridade sobre uma FAQ antiga não revisada.

**Primeira aula:** 16

## Chamada de ferramenta

**English:** Tool Calling

Mecanismo pelo qual um sistema solicita a execução de uma ferramenta externa por meio de uma chamada estruturada.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Chamada de função

**English:** Function Calling

Forma de tool calling em que a capacidade externa é representada como uma função com nome, argumentos e contrato definidos.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Contrato de ferramenta

**English:** Tool Contract

Especificação explícita de nome, descrição, entradas, validação, saída e semântica de erros de uma ferramenta.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Schema de entrada

**English:** Input Schema

Descrição estruturada dos campos, tipos, obrigatoriedade e restrições aceitos por uma chamada de ferramenta.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Registro de ferramentas

**English:** Tool Registry

Catálogo estruturado de ferramentas disponíveis, seus contratos e formas de execução.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Efeito colateral

**English:** Side Effect

Alteração observável de estado causada pela execução de uma operação além do valor retornado diretamente.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Gate de aprovação

**English:** Approval Gate

Ponto de controle que exige autorização explícita antes de uma ação potencialmente sensível ou irreversível.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Observabilidade de ferramentas

**English:** Tool Observability

Capacidade de registrar e inspecionar seleção da ferramenta, argumentos, validação, execução, resultado, latência e erros.

**No TIL:** Na Aula 17, o conceito é aplicado ao laboratório TIL Tool Registry e à transição de resposta para ação estruturada.

**Exemplo:** O aluno inspeciona a chamada, valida os argumentos e observa o resultado ou erro antes da resposta final.

**Primeira aula:** 17

## Workflow determinístico

**English:** Deterministic Workflow

Fluxo de execução em que a sequência de etapas, regras e transições é definida explicitamente pelo sistema.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Estado do workflow

**English:** Workflow State

Conjunto explícito de dados que representa o progresso, entradas, saídas, tentativas, erros e decisões de um workflow.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Retry

**English:** Retry

Nova tentativa controlada de executar uma etapa após uma falha considerada recuperável.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Idempotência

**English:** Idempotency

Propriedade pela qual repetir uma operação com a mesma entrada não produz efeitos adicionais indesejados.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Checkpoint

**English:** Checkpoint

Snapshot persistido ou registro explícito de um estado intermediário de execução, usado para inspeção, retomada ou recuperação.

**No TIL:** Na Aula 18, o conceito aparece no laboratório TIL Lesson Release Workflow. Na Aula 22, passa a sustentar interrupt/resume e durable execution, permitindo que uma execução continue sem depender apenas da memória do processo original.

**Exemplo:** Salvar o estado antes de uma aprovação humana permite retomar o fluxo posteriormente sem reiniciar todas as etapas já concluídas.

**Primeira aula:** 18

## Erro recuperável

**English:** Retryable Error

Falha que pode justificar uma nova tentativa automática sob limites e condições explícitas.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Observabilidade de workflows

**English:** Workflow Observability

Capacidade de inspecionar etapas, estado, tentativas, latência, erros, checkpoints e decisões durante a execução de um workflow.

**No TIL:** Na Aula 18, o conceito é usado no laboratório TIL Lesson Release Workflow.

**Exemplo:** O aluno executa, interrompe, retoma e observa um workflow determinístico sob regras explícitas.

**Primeira aula:** 18

## Decisão tipada

**English:** Typed Decision

Decisão representada por uma estrutura explícita com campos definidos, em vez de texto livre usado diretamente para controlar a execução.

**No TIL:** Na Aula 18, o conceito é usado para separar produção da decisão, política de roteamento e execução do workflow.

**Exemplo:** A mesma escolha pode seguir para execução, escalação ou revisão humana conforme a confiança e a política configurada.

**Primeira aula:** 18

## Contrato de decisão

**English:** Decision Contract

Esquema explícito que define os campos, tipos e semântica esperados para uma decisão consumida por um workflow.

**No TIL:** Na Aula 18, o conceito é usado para separar produção da decisão, política de roteamento e execução do workflow.

**Exemplo:** A mesma escolha pode seguir para execução, escalação ou revisão humana conforme a confiança e a política configurada.

**Primeira aula:** 18

## Roteamento por confiança

**English:** Confidence-Gated Routing

Estratégia em que a confiança de uma decisão é interpretada por uma política explícita para escolher entre executar, escalar ou solicitar revisão.

**No TIL:** Na Aula 18, o conceito é usado para separar produção da decisão, política de roteamento e execução do workflow.

**Exemplo:** A mesma escolha pode seguir para execução, escalação ou revisão humana conforme a confiança e a política configurada.

**Primeira aula:** 18

## Política de roteamento

**English:** Routing Policy

Conjunto explícito de regras que transforma sinais de decisão, como escolha e confiança, em uma rota de execução.

**No TIL:** Na Aula 18, o conceito é usado para separar produção da decisão, política de roteamento e execução do workflow.

**Exemplo:** A mesma escolha pode seguir para execução, escalação ou revisão humana conforme a confiança e a política configurada.

**Primeira aula:** 18

## Model Context Protocol (MCP)

**English:** Model Context Protocol (MCP)

Protocolo aberto para padronizar como aplicações de IA descobrem, acessam e invocam capacidades e contexto expostos por servidores.

**No TIL:** Na Aula 19, o MCP é estudado como camada de integração padronizada, separada de workflow e autonomia agente.

**Exemplo:** Um host usa um cliente MCP para descobrir tools, resources e prompts de um servidor sem conhecer sua implementação interna.

**Primeira aula:** 19

## MCP Host

**English:** MCP Host

Aplicação que coordena a experiência e contém ou gerencia um ou mais clientes MCP.

**No TIL:** Na Aula 19, o host representa a aplicação que decide como consumir capacidades MCP sob políticas próprias.

**Exemplo:** Uma aplicação de IA mantém um cliente MCP conectado a um servidor didático do TIL.

**Primeira aula:** 19

## MCP Client

**English:** MCP Client

Componente que estabelece comunicação com um servidor MCP, descobre capacidades e executa operações do protocolo.

**No TIL:** Na Aula 19, Client(mcp) é usado in-process para observar discovery e invocation sem introduzir transporte de rede.

**Exemplo:** O cliente lista tools e depois chama get_lesson_status.

**Primeira aula:** 19

## MCP Server

**English:** MCP Server

Componente que expõe capabilities por meio do MCP, como tools, resources e prompts.

**No TIL:** Na Aula 19, MCPServer registra capabilities locais determinísticas e sem side effects externos.

**Exemplo:** O TIL Lesson Server expõe uma tool, um resource e um prompt.

**Primeira aula:** 19

## Capability Discovery

**English:** Capability Discovery

Mecanismo pelo qual um cliente inspeciona capacidades e contratos expostos por um servidor antes de utilizá-los.

**No TIL:** Na Aula 19, discovery torna visíveis tools, resources, prompts e seus metadados antes da invocation.

**Exemplo:** O cliente executa list_tools() e observa nomes, descrições e input schemas.

**Primeira aula:** 19

## MCP Tool

**English:** MCP Tool

Capability invocável que representa uma operação exposta por um servidor MCP.

**No TIL:** Na Aula 19, tools preservam contratos explícitos de entrada, validação, execução e resultado.

**Exemplo:** get_lesson_status recebe lesson_id e retorna o status simulado de uma aula.

**Primeira aula:** 19

## MCP Resource

**English:** MCP Resource

Conteúdo ou contexto endereçável que pode ser lido por um cliente MCP.

**No TIL:** Na Aula 19, resources são diferenciados de tools porque representam conteúdo, não uma operação.

**Exemplo:** til://lessons/status expõe o estado simulado das aulas.

**Primeira aula:** 19

## MCP Prompt

**English:** MCP Prompt

Template de mensagem exposto por um servidor MCP para ser selecionado e renderizado pelo host ou usuário.

**No TIL:** Na Aula 19, prompts são renderizados sem chamar um LLM externo, separando template de execução de modelo.

**Exemplo:** review_release produz uma mensagem de revisão para uma release note.

**Primeira aula:** 19

## Protocol Version

**English:** Protocol Version

Identificador da revisão de um protocolo que define a semântica e as capacidades esperadas entre participantes.

**No TIL:** Na Aula 19, a revisão MCP 2026-07-28 é declarada explicitamente para evitar misturar exemplos modernos e legados.

**Exemplo:** O cliente inspeciona protocol_version antes de chamar capabilities.

**Primeira aula:** 19

## Transport

**English:** Transport

Mecanismo usado para carregar a comunicação entre cliente e servidor sem alterar o papel semântico das capabilities.

**No TIL:** Na Aula 19, in-process é usado no núcleo, enquanto stdio e Streamable HTTP são apresentados conceitualmente.

**Exemplo:** A mesma tool pode manter seu contrato ao ser acessada por um transporte diferente.

**Primeira aula:** 19

## Authorization

**English:** Authorization

Política que determina se um chamador autenticado ou identificado pode executar uma ação ou acessar um recurso.

**No TIL:** Na Aula 19, autorização é separada de confiança do modelo e da mera existência de uma capability.

**Exemplo:** Uma tool disponível no servidor não implica que todo chamador esteja autorizado a executá-la.

**Primeira aula:** 19

## Cabeça de classificação

**English:** Classification Head

Camada ou pequeno conjunto de camadas adicionadas sobre a representação produzida por um encoder para transformar essa representação em escores associados às classes de uma tarefa supervisionada.

**No TIL:** Na Aula 11, o DistilBERT fornece representações contextuais pré-treinadas e uma nova cabeça de classificação é inicializada para aprender a distinguir duvida, reclamacao e elogio. Os pesos dessa cabeça não vêm prontos do checkpoint-base e precisam ser aprendidos no fine-tuning.

**Exemplo:** Um encoder produz um vetor contextual para a mensagem; a cabeça de classificação converte esse vetor em logits para as classes duvida, reclamacao e elogio.

**Primeira aula:** 11

## Encoder

**English:** Encoder

Componente de um modelo que transforma uma entrada em uma representação interna que preserva informações relevantes para tarefas posteriores.

**No TIL:** Nas Aulas 10 e 11, o encoder Transformer produz representações contextuais dos tokens e do texto; essas representações podem ser reutilizadas por uma cabeça de classificação durante o fine-tuning.

**Exemplo:** O DistilBERT recebe IDs de tokens e produz estados ocultos contextuais que servem de entrada para uma cabeça de classificação.

**Primeira aula:** 10

## Margem top-1/top-2

**English:** Top-1/Top-2 Prediction Margin

Diferença entre a maior e a segunda maior pontuação ou probabilidade atribuída pelo modelo às classes candidatas de uma previsão.

**No TIL:** Na Aula 11, a margem top-1/top-2 é usada como diagnóstico de separação entre a classe vencedora e a alternativa mais próxima. Margens pequenas indicam decisões frágeis, mesmo quando a classe top-1 está correta.

**Exemplo:** Se as duas maiores probabilidades forem 0,340 e 0,331, a margem é 0,009, sugerindo pouca separação entre as duas classes.

**Primeira aula:** 11

## ngram_range

**English:** ngram_range

Parâmetro que define os tamanhos mínimo e máximo de n-gramas que serão extraídos de um texto.

**No TIL:** Na Aula 8, controla se a representação usa apenas unigramas ou combina unigramas, bigramas e outros n-gramas.

**Exemplo:** ngram_range=(1, 2) inclui unigramas e bigramas.

**Primeira aula:** 08

## Espaço de features

**English:** Feature Space

Conjunto de dimensões ou variáveis usadas para representar cada exemplo de entrada para um modelo.

**No TIL:** Na Aula 8, adicionar n-gramas amplia o espaço de features e pode aumentar capacidade de representação, custo e risco de esparsidade.

**Exemplo:** Um vocabulário com 10.000 termos produz uma representação com até 10.000 dimensões antes de outras transformações.

**Primeira aula:** 08

## Skip-gram

**English:** Skip-gram

Arquitetura de treinamento do Word2Vec que usa uma palavra central para prever palavras de contexto.

**No TIL:** Na Aula 9, aparece como uma das duas arquiteturas clássicas do Word2Vec.

**Exemplo:** Dada a palavra central banco, o modelo tenta prever palavras próximas na janela de contexto.

**Primeira aula:** 09

## CBOW

**English:** Continuous Bag of Words (CBOW)

Arquitetura de treinamento do Word2Vec que usa palavras de contexto para prever a palavra central.

**No TIL:** Na Aula 9, contrasta com Skip-gram como estratégia de aprendizagem de embeddings estáticos.

**Exemplo:** A partir das palavras ao redor de uma lacuna, o modelo tenta prever a palavra central.

**Primeira aula:** 09

## Polissemia

**English:** Polysemy

Propriedade de uma palavra possuir múltiplos sentidos relacionados dependendo do contexto.

**No TIL:** Na Aula 9, evidencia uma limitação de embeddings estáticos, que atribuem um único vetor à palavra mesmo quando seus sentidos mudam.

**Exemplo:** banco pode significar instituição financeira ou assento.

**Primeira aula:** 09

## Key

**English:** Key

Vetor usado no mecanismo de atenção para representar como um token pode ser encontrado ou correspondido por uma query.

**No TIL:** Na Aula 10, a similaridade entre query e key contribui para calcular quanto peso de atenção será atribuído a cada token.

**Exemplo:** Uma query de um token é comparada às keys dos demais tokens para produzir escores de atenção.

**Primeira aula:** 10

## Value

**English:** Value

Vetor que carrega a informação combinada pelo mecanismo de atenção após a aplicação dos pesos derivados de query e key.

**No TIL:** Na Aula 10, os values são ponderados pelos escores de atenção para formar a nova representação contextual de cada token.

**Exemplo:** Tokens mais relevantes contribuem mais para a soma ponderada dos values.

**Primeira aula:** 10

## Token contextual

**English:** Contextual Token Representation

Representação de um token cujo vetor depende dos demais tokens presentes no contexto.

**No TIL:** Na Aula 10, contrasta com embeddings estáticos, pois a representação da mesma palavra pode mudar conforme a frase.

**Exemplo:** O vetor de banco muda entre banco financeiro e banco de praça.

**Primeira aula:** 10

## Hidden state

**English:** Hidden State

Vetor interno produzido por uma camada do modelo para representar informação processada naquele ponto da rede.

**No TIL:** Na Aula 10, os hidden states de um Transformer contêm representações contextuais que podem ser inspecionadas ou reutilizadas por tarefas posteriores.

**Exemplo:** A última camada do encoder produz um hidden state para cada token.

**Primeira aula:** 10

## Anisotropia

**English:** Anisotropy

Propriedade de um espaço vetorial em que as representações não se distribuem uniformemente em todas as direções.

**No TIL:** Na Aula 10, alerta que similaridade geométrica em embeddings contextuais deve ser interpretada com cuidado porque os vetores podem ocupar regiões preferenciais do espaço.

**Exemplo:** Muitos embeddings podem apontar para direções semelhantes mesmo quando representam textos semanticamente diferentes.

**Primeira aula:** 10

## EOS

**English:** End-of-Sequence Token (EOS)

Token especial que sinaliza ao modelo que uma sequência terminou ou que a geração deve ser encerrada.

**No TIL:** Na Aula 14, faz parte do mecanismo de geração autoregressiva e ajuda a explicar por que uma saída pode terminar antes de atingir o limite máximo de tokens.

**Exemplo:** Durante a geração, selecionar EOS encerra a sequência.

**Primeira aula:** 14

## Query (atenção)

**English:** Attention Query

Vetor usado no mecanismo de atenção para expressar o que a representação de um token procura nos demais tokens.

**No TIL:** Na Aula 10, a query é comparada às keys para produzir escores que determinam quanto cada value contribuirá para a nova representação contextual.

**Exemplo:** A query de um token é comparada às keys de todos os tokens antes da normalização dos escores de atenção.

**Primeira aula:** 10

## Loop agente

**English:** Agentic Loop

Ciclo iterativo em que o sistema observa o estado, propõe a próxima ação, executa sob controles, observa o resultado e decide se continua, encerra ou escala.

**No TIL:** Na Aula 20, o loop agente é comparado diretamente com um workflow determinístico para tornar observável onde a autonomia entra na arquitetura.

**Exemplo:** Observar estado → escolher ação → validar → executar → atualizar estado → decidir próximo passo.

**Primeira aula:** 20

## Autonomia

**English:** Autonomy

Grau em que um sistema participa da escolha de ações e próximos passos sem que cada transição tenha sido explicitamente definida por um operador humano.

**No TIL:** Na Aula 20, autonomia é tratada como propriedade mensurável, não como rótulo binário de agente versus não-agente.

**Exemplo:** Um workflow fixa a próxima etapa; um agentic loop pode selecionar entre ações permitidas conforme o estado observado.

**Primeira aula:** 20

## Orçamento de passos

**English:** Step Budget

Limite explícito para a quantidade de iterações ou ações que um sistema pode executar antes de interromper, falhar de forma segura ou escalar.

**No TIL:** Na Aula 20, o step budget impede loops abertos e torna custo, latência e risco operacional observáveis.

**Exemplo:** max_steps=6 encerra o loop e produz uma razão de término quando o objetivo não foi atingido a tempo.

**Primeira aula:** 20

## Condição de término

**English:** Termination Condition

Regra explícita que determina quando um loop deve encerrar por sucesso, estado seguro, necessidade de supervisão, limite excedido ou falha não recuperável.

**No TIL:** Na Aula 20, condições de término são parte do contrato de controle do agentic loop.

**Exemplo:** Encerrar quando published=True, needs_human=True ou step_count atingir max_steps.

**Primeira aula:** 20

## Escalonamento humano

**English:** Human Escalation

Transição controlada em que o sistema deixa de decidir ou executar autonomamente e solicita julgamento, aprovação ou intervenção humana.

**No TIL:** Na Aula 20, o escalonamento humano é um estado terminal seguro para ambiguidade, ausência de autorização ou baixa confiança operacional.

**Exemplo:** Uma solicitação ambígua termina em ask_human em vez de o sistema inventar uma ação.

**Primeira aula:** 20

## Planejamento

**English:** Planning

Processo de transformar um objetivo em uma sequência estruturada de subtarefas, dependências e condições de execução.

**No TIL:** Na Aula 21, planejamento é comparado com seleção reativa de próxima ação e deve ser validado antes da execução.

**Exemplo:** Publicar uma aula pode exigir validar estado, preparar nota, obter aprovação e só então publicar.

**Primeira aula:** 21

## Decomposição de objetivo

**English:** Goal Decomposition

Quebra de um objetivo amplo em subobjetivos menores, verificáveis e coordenáveis.

**No TIL:** Na Aula 21, a decomposição torna explícitas as etapas necessárias antes da execução.

**Exemplo:** O objetivo publicar release pode ser decomposto em verificar prontidão, gerar nota, aprovar e publicar.

**Primeira aula:** 21

## Replanejamento

**English:** Replanning

Revisão controlada de um plano quando nova evidência invalida etapas, dependências ou pré-condições do plano atual.

**No TIL:** Na Aula 21, replanning só ocorre quando o estado observado torna o plano anterior inadequado.

**Exemplo:** Se a aprovação for negada após a criação do plano, a rota de publicação deve ser revisada ou escalada.

**Primeira aula:** 21

## Validação de plano

**English:** Plan Validation

Verificação de que um plano possui ações permitidas, dependências válidas, ordem coerente e condições mínimas de segurança antes da execução.

**No TIL:** Na Aula 21, plan validation é separada de plan generation e de execution.

**Exemplo:** Um plano que publica antes de solicitar aprovação deve ser rejeitado antes da execução.

**Primeira aula:** 21

## Agent Harness

**English:** Agent Harness

Camada executável que envolve o decision provider e controla como estado, contexto, ferramentas, políticas, observações, limites e condições de término participam da execução de um sistema agente.

**No TIL:** Na Aula 20, o harness corresponde à infraestrutura de runtime que conecta estado explícito, decision provider, governance gate, capabilities, observação, step budget, terminação e escalonamento humano.

**Exemplo:** Um decision provider pode propor publish_simulated, mas o harness aplica a política de aprovação, executa a capability permitida, registra o resultado e atualiza o estado.

**Primeira aula:** 20

## Runtime de orquestração

**English:** Orchestration Runtime

Camada de execução que coordena estado, transições, branching, persistência, interrupções, retomada e observabilidade de um fluxo ou sistema agente.

**No TIL:** Na Aula 22, o runtime de orquestração será comparado com código procedural para verificar quando a coordenação explícita conquista sua complexidade.

**Exemplo:** Um fluxo pode pausar para aprovação humana, persistir o estado e retomar do checkpoint depois da decisão.

**Primeira aula:** 22

## Execução durável

**English:** Durable Execution

Capacidade de preservar o progresso de uma execução para que ela possa sobreviver a interrupções, falhas ou pausas prolongadas e continuar posteriormente.

**No TIL:** Na Aula 22, durable execution será tratada como capacidade que deve ser justificada por processos longos, interrompíveis ou sujeitos a falhas.

**Exemplo:** Um processo de aprovação pode parar por horas e retomar sem reiniciar todas as etapas já concluídas.

**Primeira aula:** 22

## Interrupção e retomada

**English:** Interrupt and Resume

Padrão em que uma execução é pausada de forma controlada, preserva contexto e estado e continua quando uma condição externa é satisfeita.

**No TIL:** Na Aula 22, interrupt/resume será usado para demonstrar human-in-the-loop e retomada controlada.

**Exemplo:** O sistema pausa antes de uma ação sensível, aguarda aprovação humana e retoma do estado persistido.

**Primeira aula:** 22

## Classe positiva

**English:** Positive Class

Classe que o modelo deve encontrar e em relação à qual se calculam precisão, recall e F1. "Positivo" indica o alvo da detecção, não algo bom.

**No TIL:** Na Aula 13, definir a classe positiva é o primeiro passo do checklist, porque VP, FP, FN, VN e todas as métricas mudam de sentido quando ela muda.

**Exemplo:** Em um detector de fraude, a classe positiva é "fraude"; uma transação legítima é negativa.

**Primeira aula:** 13

## Verdadeiro positivo

**English:** True Positive

Caso positivo real que o modelo classificou corretamente como positivo (VP ou TP).

**No TIL:** Na Aula 13, é a célula da matriz de confusão que significa "acertou o alvo" e o numerador da precisão e do recall.

**Exemplo:** Uma fraude real que o modelo sinalizou como fraude.

**Primeira aula:** 13

## Verdadeiro negativo

**English:** True Negative

Caso negativo real que o modelo classificou corretamente como negativo (VN ou TN).

**No TIL:** Na Aula 13, os verdadeiros negativos dominam a acurácia em bases desbalanceadas e são a base da especificidade.

**Exemplo:** Uma transação legítima liberada sem alerta.

**Primeira aula:** 13

## Desbalanceamento de classes

**English:** Class Imbalance

Situação em que algumas classes têm muito mais exemplos do que outras na base avaliada.

**No TIL:** Na Aula 13, o desbalanceamento explica a armadilha da acurácia: um modelo que sempre prevê a classe majoritária pode ter acurácia alta e recall zero na classe rara.

**Exemplo:** 1.000 transações com 950 legítimas e 50 fraudes; prever "legítima" para tudo dá 95% de acurácia.

**Primeira aula:** 13

## Classe majoritária

**English:** Majority Class

Classe com o maior número de exemplos em uma base de dados.

**No TIL:** Na Aula 13, a classe majoritária domina a acurácia, o weighted average e o micro average; por isso uma média alta pode esconder falhas nas classes pequenas.

**Exemplo:** As 950 transações legítimas em uma base com 50 fraudes.

**Primeira aula:** 13

## Classe minoritária

**English:** Minority Class

Classe com poucos exemplos em relação às demais; muitas vezes é justamente a classe que mais importa detectar.

**No TIL:** Na Aula 13, a classe rara deve ser examinada com recall, análise por classe e macro average, e não apenas com acurácia.

**Exemplo:** As 50 fraudes em 1.000 transações, ou os 20 e-mails de phishing em 1.000 mensagens.

**Primeira aula:** 13

## Classe crítica

**English:** Critical Class

Classe cujo erro de classificação tem o maior custo ou risco para a operação e que, por isso, precisa de metas e medições próprias.

**No TIL:** Na Aula 13 e no Decision Lab 01, o recall da classe crítica é acompanhado separadamente, porque uma média agregada alta pode esconder falhas justamente onde o erro dói mais.

**Exemplo:** Em triagem de documentos, a categoria de documentos com risco jurídico, com meta de recall ≥ 0,93.

**Primeira aula:** 13

## Micro average

**English:** Micro Average

Agregação que soma VP, FP e FN de todas as classes antes de calcular a métrica, de modo que cada decisão individual tem o mesmo peso.

**No TIL:** Na Aula 13, o micro average tende a ser dominado pela classe majoritária. Em classificação multiclasse com um rótulo por item, o micro-F1 é igual à acurácia.

**Exemplo:** Com 900 documentos comuns e 20 críticos, o micro-F1 reflete quase só o desempenho nos documentos comuns.

**Primeira aula:** 13

## Custo esperado do erro

**English:** Expected Error Cost

Estimativa do custo total de um conjunto de decisões, obtida multiplicando cada tipo de erro pelo seu custo e somando custos operacionais como revisão humana e inferência.

**No TIL:** Na Aula 13, custo_total = FP × custo_FP + FN × custo_FN + custo operacional. É o critério para escolher threshold e modelo quando os erros têm pesos diferentes.

**Exemplo:** Com FP a R$ 30 e FN a R$ 500, um corte com 0 FP e 2 FN custa R$ 1.000, e um corte com 3 FP e 0 FN custa R$ 90.

**Primeira aula:** 13

## Métrica técnica

**English:** Technical Metric

Medida da qualidade preditiva de um modelo, calculada em uma base rotulada, de forma reprodutível e comparável entre modelos.

**No TIL:** Na Aula 13, a métrica técnica responde "o modelo é bom?". É o primeiro elo da cadeia métrica técnica → sinal operacional → indicador de negócio, e sozinha não prova que a operação melhorou.

**Exemplo:** Recall de 0,82 medido offline em um conjunto de teste de fraudes.

**Primeira aula:** 13

## Sinal operacional

**English:** Operational Signal

Medida observada em produção que mostra como o modelo afeta o trabalho da equipe e o funcionamento do sistema.

**No TIL:** Na Aula 13, é o elo intermediário entre a métrica técnica e o indicador de negócio, ou seja, o que a equipe enxerga no dia a dia.

**Exemplo:** 240 alertas por dia, tempo médio de revisão por alerta ou taxa de alarmes falsos na fila.

**Primeira aula:** 13

## Indicador operacional

**English:** Operational Indicator

Indicador acompanhado em produção, com meta e responsável, que mostra se o sistema funciona dentro dos requisitos de operação, como latência, throughput, cobertura, abstenção, custo e estabilidade.

**No TIL:** Na Aula 13, a mensagem é "modelo bom no laboratório ≠ sistema bom em produção": um modelo com bom F1 pode ser inviável por latência, custo ou taxa de abstenção.

**Exemplo:** Latência p95 ≤ 4 s, taxa de abstenção ≤ 5% e custo por 10 mil casos ≤ R$ 500.

**Primeira aula:** 13

## Indicador de negócio

**English:** Business Indicator

Indicador que mede o resultado que a organização busca com o sistema, com dono e meta definidos.

**No TIL:** Na Aula 13, é o último elo da cadeia e responde "a operação melhorou?". O valor de um modelo aparece quando ele muda um indicador de negócio.

**Exemplo:** Perdas por fraude evitadas por mês, número de reclamações ou custo por caso atendido.

**Primeira aula:** 13

## Throughput

**English:** Throughput

Quantidade de itens que o sistema consegue processar por unidade de tempo.

**No TIL:** Na Aula 13, o throughput aparece ao lado da latência como indicador operacional: um modelo preciso pode não dar conta do volume real.

**Exemplo:** 500 documentos classificados por minuto.

**Primeira aula:** 13
