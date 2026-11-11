---
name: revisar-carta-de-suporte
description: Revisa Letters of Support (cartas de suporte ou de apoio de parentes e amigos) em casos de casamento (I-130, AOS, entrevista) seguindo as regras da Dra. no knowledge do escritório, cruza datas e nomes com as notas e os formulários do MyCase e com as outras cartas do caso, e prepara a versão COMMENTED no Google Drive com placeholders em vermelho e o rascunho do e-mail ao cliente. Use sempre que alguém pedir para ler, revisar, conferir ou melhorar uma Letter of Support, carta de suporte, carta de apoio ou affidavit de amigo ou parente de um casal, mesmo sem dizer "skill" ou "knowledge". Exemplos: "revisa a carta da mãe da Ana no caso Silva", "leia a Letter of Support from Marta Costa no MyCase", "vamos para a próxima carta", "essa carta está boa para mandar?".
---

# Revisar carta de suporte

Uma carta de suporte é a carta de um parente ou amigo dizendo que o casamento é
verdadeiro. O oficial da USCIS lê a carta junto com fotos, formulários e as
outras cartas, então uma data errada ou uma frase genérica enfraquece o pacote
todo. A revisão tem dois lados: deixar a carta concreta (situações vividas por
quem escreve) e garantir que nada nela contradiz o resto do processo.

Quem usa é uma assistente nova na área de imigração. Explique termos com
palavras simples, uma coisa de cada vez, e mostre de onde veio cada dado para
ela conferir. A Dra. lê com pressa: o que for para ela vai curto, com a ação
primeiro.

## 0. Ler as regras

Leia `~/private/knowledge/cartas-de-suporte.md` inteiro antes de tudo. É
a fonte das regras da Dra. (frases concretas, nunca sugerir que o casal mora
fora dos EUA, marcos, contato atual, nenhuma frase igual entre as cartas, nome
dos arquivos, placeholders). Esta skill diz **como** fazer a revisão; o
knowledge diz **o que** é certo. Se os dois parecerem discordar, vale o
knowledge, e avise a usuária da diferença.

## 1. Achar a carta e o caso

- **No MyCase:** `list_cases` com `search_starts_with` (o nome do cliente ou o
  sobrenome), depois `list_case_documents`. Pode haver casos antigos do mesmo
  cliente: escolha o aberto que é de casamento ou entrevista, e confirme se
  houver dúvida.
- **Texto do documento:** o plano do escritório não tem extração de texto, então
  `get_document_text` falha. Use `download_document`, baixe a URL com `curl`
  para uma pasta nova no scratchpad (a URL expira em 5 minutos, baixe logo) e
  leia o PDF com Read. Um .docx sai com `textutil -convert txt -stdout`.
- Se a usuária colar a carta ou der um arquivo, use isso e pule o MyCase para a
  carta, mas ainda busque o contexto do passo 2 se o caso estiver no MyCase.

Arquivos de cliente ficam só no scratchpad. Nada de dado de cliente em
repositório, knowledge ou memória.

## 2. Juntar o que vai ser cruzado

Antes de opinar, leia as fontes que dizem o que é verdade no caso. O knowledge
tem a tabela completa; na prática, no MyCase:

| Fonte | Para quê |
|---|---|
| **Important Dates and Information** (pasta da entrevista) | Datas do casal, endereço, quando foram morar juntos, pontos já levantados |
| **Notas do caso** (`list_case_notes`) | Eventos (festas, viagens), documentos pedidos (por exemplo, prints de mensagens) |
| **Form I-130** (Forms Submitted) | Nome completo dos dois, data e cidade do casamento, histórico de endereços, **pais da peticionária** |
| **Form I-130A** | **Pais do beneficiário** (a mãe aparece com o nome de solteira) |
| **As outras cartas do caso** | Mesmo fato contado igual; frases repetidas |
| **Photographic Evidence** (legendas, mesmo o draft) | Data, lugar e **quem aparece** em cada foto |

Um campo vazio no Important Dates é informação: se a data em que se conheceram
ou começaram a namorar está em branco, diga isso e peça ao casal.

**As fotos são obrigatórias, em toda revisão.** O oficial vê as fotos junto com
as cartas, e qualquer fato que não bate precisa ser achado antes. O arquivo é
grande (imagens), mas só as legendas importam:
`textutil -convert txt -stdout <arquivo.docx> | grep -E "^Photo"`. Para cada
fato da carta (evento, viagem, data, lugar, quem estava), procure a legenda
correspondente e confira:

- **quem aparece**: "eu cuidei dos cachorros enquanto eles foram à
  Disneyland" contra uma foto "with her mom at Disneyland" é contradição;
- **data e lugar**: mês e cidade iguais;
- **ano da legenda**: legenda com ano impossível (festa de 2025 datada 2026)
  é erro da legenda, a corrigir antes de ir para a USCIS.

Fato sem foto não é problema (nem tudo tem registro). Relate na revisão o que
bate, o que contradiz e as legendas com erro.

Os formulários costumam estar em PDF de várias páginas: leia só as páginas com
nomes, casamento e pais (no I-130, páginas 1 a 6; no I-130A, 1 e 2).

## 3. Revisar

Siga o checklist do knowledge ("Conferir antes de mandar" e as regras
numeradas). Erros que já aconteceram nesta revisão e que valem atenção:

- **Linha do tempo.** Some as datas: se quem escreve conheceu o cônjuge dois
  meses antes do casamento, isso precisa de explicação na carta (há quanto
  tempo namoravam, por que só conheceu nessa época).
- **O que era possível.** A pessoa diz que ficou na casa do filho em
  novembro, mas o casal só foi morar junto em dezembro: nenhum placeholder pode
  sugerir que moravam juntos. Uma frase como "antes do casamento conheci a
  família dele" não pode ficar se a família só chegou depois.
- **Nome de quem assina.** Compare com o I-130 ou I-130A (nome do meio, nome de
  solteira). Diferença de nome de solteira contra nome de casada não é
  contradição; nome do meio faltando é algo a confirmar com o documento.
- **Carta já assinada e data da entrevista.** Se a carta veio assinada,
  qualquer mudança exige assinar de novo; diga quantos dias faltam para a
  entrevista.
- **Carta em outro idioma.** Precisa de tradução certificada. A revisão é no
  idioma original, com placeholders nesse idioma.
- **Quanto pedir (regra 9 do knowledge).** Antes de escrever placeholders,
  meça o relacionamento: se o casal casou poucos meses depois de se
  conhecer, antes do casamento vai **um placeholder só**, sobre o pouco que
  quem escreve viveu (um jantar, um encontro). Não peça o que o escritório
  já sabe (notas, entrevista, o que a Dra. contou) e não peça contato que
  não existe (quem não fala a língua de um dos cônjuges só conversa com os
  dois se alguém traduzir, e isso é ocasional, não frequente). Ao mostrar a revisão, diga quantos placeholders a carta terá: se
  passar de uns 8, pergunte se não dá para juntar.

### Todo evento com data

Cada viagem, festa, visita ou encontro que a carta cita precisa de **mês e
ano** (e lugar), não só os do período de distância. Sem data, o oficial não
consegue ligar o fato às fotos e reservas, e a pergunta "quando foi isso?" é
a primeira que alguém faz ao ler (aconteceu com uma viagem a Sedona citada
sem data).

Para cada evento sem data:

1. Procure a data nas outras provas: legendas do Photographic Evidence
   (leia só as legendas: `textutil -convert txt` e `grep` pelo lugar), notas,
   reservas, as outras cartas.
2. Confira se a data **cabe na data da carta**: uma carta datada de agosto não
   pode contar uma viagem que as fotos mostram em outubro. Se não cabe, aponte
   como contradição.
3. Sugira a data como placeholder curto, com o que achou como exemplo
   ("[CONFIRM_MONTH_AND_YEAR — e.g., in October 2026]"). Se a usuária
   confirmar que é aquela, pode virar texto direto.

### Inglês natural (Dra., 11/11/2026)

O oficial lê a carta em inglês, e uma frase que não soa natural chama a
atenção tanto quanto um erro de data. Leia frase por frase perguntando "um
americano escreveria assim?". Procure em especial:

- palavra repetida na mesma frase ("João asked… for our blessing **for João**
  to marry Ana");
- expressão traduzida ao pé da letra ou estranha ("travelling **for a lot of**
  November", "looked **at us in our eyes**", "**admired** our foods",
  "exchang**ing** of vows");
- tempo verbal trocado ("to see if they **are**" num relato do passado;
  "**Since** their marriage, they **come** over" pede "have come");
- construções que um nativo evita ("as good **of** a match", "**if**" no
  lugar de "whether", "piggy back").

Mude o mínimo para soar natural, mantendo as palavras e o tom de quem
escreveu. Mostre cada mudança numa tabela "como está → sugestão" e diga
**quem escreveu o trecho** (quem assina ou a revisão): a usuária precisa saber
quando o erro foi nosso. Vale para cartas em português também (frase que um
brasileiro não diria), lembrando que elas ainda serão traduzidas.

Faça essa leitura sempre, e com mais cuidado quando o cliente devolve a carta
preenchida: o texto novo é todo dele e ainda não passou por ninguém.

### Frases repetidas entre cartas (regra 8)

É o erro que mais escapa, porque ninguém repara frase por frase. Faça a
comparação de forma sistemática, com todas as outras cartas do caso (as
originais e as versões COMMENTED):

1. Quebre a carta em frases. Se ela não está em inglês, traduza cada frase para
   o inglês do jeito que um tradutor faria, ao pé da letra.
2. Compare cada frase com cada frase das outras cartas. Procure três coisas:
   - **mesmas palavras** ("witnessed the love and support");
   - **mesma estrutura**, mesmo com outras palavras. As frases de "função"
     são as mais perigosas, porque toda carta tem uma: a apresentação ("I am
     X's mother and Y's mother-in-law, and I am writing to support their
     marriage"), o último encontro ("I last saw them in person on…"), o
     contato ("we keep in touch…"), o fechamento ("I believe they…");
   - **frases que a revisão acrescentou** em mais de uma carta. Quem revisa
     tende a usar o mesmo molde em todas.
3. Liste cada par encontrado com as duas frases lado a lado, a tradução e uma
   sugestão. Mude de preferência a carta que ainda não foi para o cliente,
   voltando ao jeito original da pessoa sempre que der.

## 4. Mostrar a revisão e esperar

Mostre a revisão no chat e espere a usuária antes de criar qualquer arquivo. A
revisão é o lugar de discutir; o arquivo vai para o cliente.

Formato:

1. **Antes de tudo**: o que muda o plano (carta já assinada, prazo da
   entrevista, idioma).
2. **O que está certo**: uma lista curta.
3. **Problemas**, do mais grave ao menos grave, cada um com a regra do
   knowledge e o trecho da carta entre aspas.
4. **Placeholders sugeridos**, no idioma de quem escreve.
5. **Decisões dela**, se houver (por exemplo, incluir o nome de solteira).

Ao sugerir mudanças, lembre:

- **A frase sentimental fica.** "Witnessed firsthand the love and
  commitment" não sai: fica, e o placeholder pedindo a situação vem logo
  depois. Apagar tira a voz da pessoa e a carta passa a parecer escrita pelo
  escritório. Sai só o que não fala do casal ou não faz sentido no tempo.
- **Parente próximo não diz "conheço desde que nasceu".** A relação aparece
  uma vez e a carta vai direto para quando conheceu o cônjuge.
- **Contato atual vale também para quem vê o casal toda semana**: jantar de
  domingo é encontro, não é contato. A carta precisa dizer como se falam entre
  um encontro e outro e com que frequência.
- **Fatos das notas ou das fotos entram como exemplo** dentro do placeholder,
  nunca como resposta pronta.

## 5. Criar a versão COMMENTED no Drive

Depois do sim da usuária:

- Crie um Google Doc com o Drive `create_file`, `contentMimeType: "text/html"`.
  Nome: `Sobrenome, Nome - Letter of Support from <signatário> COMMENTED`. Se
  já existir COMMENTED do mesmo signatário, a próxima rodada é `COMMENTED v2`,
  depois `v3`.
- Times New Roman 12. Texto da pessoa em preto, com as mudanças da revisão.
  Cada placeholder em `<span style="color:#cc0000"><b>[...]</b></span>`, no
  idioma de quem escreve, com uma dica do que escrever ("— e.g., …" ou "— por
  exemplo, …").
- Data: a de hoje, em texto normal.
- A conversão de HTML perde o espaço entre parágrafos. Logo depois, leia o doc
  com o Docs `read_doc` e aplique `updateParagraphStyle` com `spaceBelow` de 12
  pt no documento todo e 0 nas linhas do endereço (menos a última), com
  `writeControl.requiredRevisionId` da leitura.
- Confira com o Drive `read_file_content` (`includeComments: true`).

O Docs precisa estar conectado com a **mesma conta do Drive**, a que é dona do
arquivo. Se as ferramentas do Docs pedirem autenticação, peça à usuária para
rodar `/mcp` e entrar em "claude.ai Google Docs".

Não renomeie nem mova arquivos que a usuária já organizou: ela costuma renomear
e mover a carta depois. Use sempre o ID do arquivo.

## 6. Rascunho do e-mail

Crie um segundo Google Doc com o rascunho, seguindo "E-mail ao cliente" do
knowledge: formal (Mr./Ms. + sobrenome), cita o nome exato do arquivo COMMENTED,
pede para completar os campos em vermelho com as próprias palavras, confirmar o
nome legal, devolver pelo portal ou por e-mail, e **não assinar ainda**. Se a
carta é importante (quem apresentou o casal, quem vê o casal sempre), diga
isso. Se a carta está em outro idioma, avise que vai precisar de tradução
certificada. Prazo e assinatura ficam como placeholders em vermelho.

Não mande nada: a Dra. revisa antes, e é ela quem decide se as cartas vão
juntas ou separadas.

## 7. Ajustes depois

**Cada pedido de mudança na revisão gera uma versão nova** (Dra., usuária ou
cliente). A usuária prefere manter **um arquivo só por carta**: faça as
mudanças no mesmo Google Doc, com o Docs `update_doc`, e renomeie com o Drive
`update_file` para a versão seguinte. O histórico de versões do Google Docs
guarda as anteriores, e o link não muda. O nome segue a fase (tabela "Nome
dos arquivos" do knowledge):

- carta ainda com campos para completar: `COMMENTED`, `COMMENTED v2`…;
- carta que o cliente devolveu preenchida (costuma chegar como .docx em
  `~/Downloads`, com "(Client return)" no nome): leia com `textutil`, revise
  como no passo 3, e, depois do sim da usuária, troque o corpo do mesmo Doc
  pelo texto devolvido com os ajustes e renomeie para `REVISED v<próximo
  número>`;
- versão aprovada pela Dra.: `FINAL`.

Ajustes que a usuária pede **antes** de qualquer pessoa ver a revisão (erros
meus na mesma conversa) não mudam o número. Na dúvida, pergunte.

- `replaceAllText` mantém o estilo do começo do trecho trocado: texto preto
  continua preto, placeholder vermelho continua vermelho. Use para trocar
  dentro de um mesmo estilo; não precisa de `requiredRevisionId`.
- Para pôr um placeholder vermelho no meio de texto preto: leia o doc
  (`read_doc`), calcule as posições em UTF-16 (o travessão "—" conta 1), use
  `insertText` e depois `updateTextStyle` (vermelho e negrito no placeholder,
  estilo vazio no resto), tudo num lote com `requiredRevisionId` da leitura.
- A usuária edita o arquivo também. Leia de novo antes de cada lote com
  posições.
- Depois de qualquer mudança, releia com o Drive e compare com as outras
  cartas do caso: frases que **você** acrescentou nas duas cartas são a causa
  mais comum de repetição.

## 8. Registrar o resultado

Cada revisão real vira uma linha em
`~/private/legal/skills/support-letters/metricas/revisoes.jsonl`, para medir ao longo
do tempo onde a skill acerta e onde falha. Só entram tipos de problema e
números: **nada de nome, data de nascimento, endereço ou trecho da carta**.
Testes com dados inventados não entram no registro.

- **Ao mostrar a revisão (passo 4)**, acrescente a linha com cada problema
  apontado como `"status": "pendente"`. Formato (uma linha JSON):

  ```json
  {"id": "2026-11-10-a", "data": "2026-11-10", "signatario": "mae-peticionaria", "idioma": "en", "mora_perto": true, "versao_skill": "<hash curto do último commit do repositório da skill>", "achados": [{"regra": "contato", "status": "pendente"}], "perdidos": []}
  ```

  `signatario` descreve a relação, nunca o nome: `mae-peticionaria`,
  `mae-beneficiario`, `amiga`, `irmao-peticionaria`... `regra` usa as chaves
  de `metricas/relatorio.py` (`REGRAS`): `mora-fora`, `distancia`,
  `frase-generica`, `tempo`, `quem-apresentou`, `marcos`, `contato`,
  `frase-repetida`, `parente-desde-nascimento`, `nome`, `dados-basicos`,
  `contradicao`, `linha-do-tempo`, `irrelevante`, `assinatura-prazo`,
  `acao-errada`, `evento-sem-data`, `naturalidade`, `outro`.

- **Durante a conversa**, atualize a mesma linha:
  - a usuária seguiu a sugestão → `aceito`; discordou → `rejeitado`;
  - a usuária ou a Dra. apontou algo que a revisão não viu → acrescente em
    `perdidos` com `"introduzido": false`;
  - o problema foi criado pela própria revisão (uma frase que você escreveu,
    algo que você apagou e não devia) → `"introduzido": true`.

  Não pergunte item por item: deduza do que ela fez. No fim, se algum achado
  ficou `pendente`, pergunte uma vez, com botões, se a Dra. pediu alguma
  mudança depois.

- Para ver as estatísticas: `python3 ~/private/legal/skills/support-letters/metricas/relatorio.py`.

## 9. Fechar

Se a revisão ensinou algo que vale para outras cartas, ofereça registrar no
knowledge (com exemplos inventados, nunca dados do caso) e fazer o commit no
repositório do knowledge.
