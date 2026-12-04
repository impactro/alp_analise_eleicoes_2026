# Três pares de registros de mesários nas urnas de 2026

Parecer ALP · 30 de novembro de 2026

Assista ao episódio 1 do Pergunte Aí. [YouTube Shorts](https://www.youtube.com/shorts/oLzGEwxT-ko) · [Instagram Reels](https://www.instagram.com/reel/DggA0cfuIF7/)

O episódio também comenta a alegação dos “14 milhões” de [Leo Defant](https://www.instagram.com/reel/DgYxkXSxiRu/).
A reprodução abaixo cobre os três pares de logs. Para reproduzir a estimativa
do segundo trecho, faltam a base, os filtros e a fórmula usados pelo autor.
O [episódio 2](reel-dogas-metodo.md) trata de outra conta, a soma dos ganhos
dos finalistas entre os turnos.

## Conclusão

Os logs originais do TSE reproduzem a repetição de uma mesma sequência de 12 dígitos em cada um dos três pares. Os **2, 22 e 23 segundos** do vídeo coincidem exatamente com os carimbos do **pedido de leitura biométrica** durante o registro de presença após a votação. Entre as linhas posteriores de mesário registrado, os intervalos foram **3, 21 e 19 segundos**, respectivamente. Em nenhuma das seis ocorrências há uma linha de conferência biométrica positiva para aquele número no trecho entre o pedido e o registro. Em Porto Seguro o trecho assinala explicitamente que a digital não correspondeu à do eleitor.

Nas três seções onde o número duplicado aparece no encerramento do turno citado, um número local muito parecido aparece na abertura e volta a aparecer na abertura e no encerramento do outro turno. Esse padrão, confirmado nos arquivos oficiais, favorece erro de digitação como explicação para as três ocorrências. Confirmar a causa e a identidade de quem esteve em cada mesa exige a documentação da seção e, quando necessário, a conferência biométrica pela Justiça Eleitoral. Esses registros não demonstram presença simultânea de uma pessoa, substituição de mesários pelo software ou alteração de votos.

## Origem da alegação

A página pública identifica a peça de **Fatos & Números**, publicada em 23/11, com a legenda “O mesário que viaja na velocidade da luz”. No mesmo dia, postagens de Karina Michelin e Ludmila Lins Grilo divulgaram um vídeo e atribuíram os exemplos a Felipe Marcelo Gimenez, procurador do Estado de Mato Grosso do Sul. A publicação de Michelin traz os três intervalos exatos. Em 24/11, a *Folha de Patrocínio* documentou uma apresentação relacionada, de Paulo Mansur, com os mesmos pares e tempos. Nessa versão, a fala usa 780 km para o Pará e a tela exibe 928 km por estrada. A diferença depende da medida citada e não afeta a leitura dos logs. A publicação mais antiga localizada serve para rastrear a circulação pública. Ela não identifica quem fez a primeira extração dos dados. [Reel de Fatos & Números](https://www.instagram.com/reel/DgF7QyBtpX9/) · [Publicação de 23/11 preservada com o vídeo de Gimenez](https://www.24vids.com/video/o-procurador-do-estado-de-mato-grosso-do-sul-felipe-gimenez-apresenta-uma-p-tw-2124801676271894588) · [Postagem de Lins Grilo arquivada](https://perma.cc/73WA-UR4X) · [Folha de Patrocínio](https://folhadepatrocinio.com/noticias/mesario-em-dois-lugares-logs/)

O relatório da Arvor é uma análise pública posterior, com contagens e metodologia próprias. Reportou **11.585 identificadores** repetidos em ao menos um dos turnos, com deduplicação entre turnos. A grande maioria das repetições de cada turno ficou no mesmo local cadastrado, 94,9% no primeiro e 93,0% no segundo. Esses totais representam números registrados. O ALP utilizou análises públicas para localizar as seções e baixou os originais diretamente do TSE, aplicando seu próprio método de comparação. AFP e Lupa também checaram a circulação da alegação e a distinção entre o número e a identidade da pessoa. [Análise da Arvor](https://brasil.arvor.co/auditoria-2026/mesarios/relatorio.html) · [Localização e análise por seção de Rafael Leite](https://rafnleite.github.io/eleicoes_2026/mesarios/relatorio.html) · [AFP Checamos](https://checamos.afp.com/doc.afp.com.D8UV8T4) · [Agência Lupa](https://www.agencialupa.org/verificacao/2026/11/27/repeticao-de-registro-de-titulo-de-mesario-nao-comprova-fraude-em-eleicao/)

Conferi a fala pela transcrição local do Reel original de 77,3 segundos, com SHA-256 `9c454950aae7658978f7b1bd238d34cc2223ae5ef1acbce238f4a1220d8775b8`. Entre **00:18 e 00:40**, a peça enumera os três pares. Entre **00:42 e 00:53**, atribui a Gimenez a hipótese de atuação do software e ressalva a falta de confirmação ou perícia. Entre **00:57 e 01:17**, cobra explicações, menciona digitação, relógios e falha no sistema, e fecha com a imagem verbal de teletransporte. Essa leitura se refere à fala transcrita e à legenda da publicação. [Reel original](https://www.instagram.com/reel/DgF7QyBtpX9/)

## Reexecução nos arquivos originais

Horários conforme gravados nas urnas, sem medir a sincronização entre equipamentos. As linhas são numeradas a partir de 1 no `logd.dat` interno ao ZIP `.jez`. Cada rótulo mascara integralmente o número encontrado. O turno e a seção permitem localizar os originais sem conhecer o título.

| Par e turno | Identificador | Pedido de leitura em cada urna | Registro em cada urna |
| --- | --- | --- | --- |
| Bragança/PA, Z13 S344 → Rio Maria/PA, Z60 S50 · 1º turno | PA-A | 17:07:51 L5982 → 17:07:53 L6468 · **2 s** | 17:07:57 L5984 → 17:08:00 L6470 · **3 s** |
| Porto Seguro/BA, Z122 S643 → Casa Nova/BA, Z66 S249 · 2º turno | BA-A | 17:02:46 L10064 → 17:03:08 L11397 · **22 s** | 17:02:54 L10067 → 17:03:15 L11399 · **21 s** |
| Limeira/SP, Z66 S200 → São Paulo/SP, Z255 S478 · 1º turno | SP-A | 17:02:15 L5708 → 17:02:38 L6914 · **23 s** | 17:02:24 L5710 → 17:02:43 L6916 · **19 s** |

Nos três pares, a primeira cidade registra A na abertura e no encerramento dos dois turnos. A segunda cidade apresenta o seguinte padrão:

| Segunda cidade | Turno citado | Outro turno | Relação entre os números |
| --- | --- | --- | --- |
| Rio Maria | PA-B na abertura L550, PA-A no encerramento L6470 | PA-B na abertura L7067 e no encerramento L10744 | A sai de B pela omissão do 7º dígito e preenchimento com zero à esquerda. Três outros números se mantêm nos quatro registros de equipe. |
| Casa Nova | BA-B na abertura L7658, BA-A no encerramento L11399 | BA-B na abertura L821 e no encerramento L7052 | A sai de B pela omissão do 2º dígito e repetição de um dígito posterior. Três outros números se mantêm nos quatro registros de equipe. |
| São Paulo | SP-B na abertura L659, SP-A no encerramento L6916 | SP-B na abertura L7525 e no encerramento L11788 | A sai de B pela omissão do 4º dígito e preenchimento com zero à esquerda. Dois outros números se mantêm nos quatro registros de equipe. |

Cada A aparece somente no registro pós-votação da segunda seção no turno do caso, dentro dos ciclos examinados. O log do dia atribui a A **zero eventos explícitos** de habilitação de eleitor em Rio Maria, Casa Nova e São Paulo. O log atribui a PA-A dois eventos desse tipo em Bragança. Nas seções de Casa Nova e São Paulo, os números alternativos BA-B e SP-B têm quatro e dois eventos no respectivo turno. Essa contagem é de mensagens de log no `logd.dat` analisado e registra atribuições do sistema. Para afirmar quem habilitou um eleitor, seria preciso corroborar a identidade e o procedimento. O voto da pessoa permanece secreto. [Recibo com linhas, eventos, URLs e hashes](../resultados/mesarios-reel-2026.json)

### Onde baixar e como conferir

- O [Portal de Dados Abertos do TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026-arquivos-transmitidos-para-totalizacao) oferece os pacotes estaduais do primeiro e do segundo turno. Para estas seções, use o CDN oficial de resultados, pleito **3220** ou **3221**. O `aux.json` de cada seção lista os nomes de arquivo, a pasta e a situação. O [guia oficial de download](https://www.tse.jus.br/eleicoes/eleicoes-2026-content/arquivos/divulgacao-de-resultados/tse-instrucoes-para-download-dos-arquivos-da-divulgacao-2026/%40%40display-file/file/tse-instrucoes-para-download-dos-arquivos-da-divulgacao-2026.pdf) documenta esse procedimento.
- O recibo contém URLs diretos dos **12 logs**, dos auxiliares e dos VSC correspondentes. Todos os pacotes selecionados constavam como totalizados no auxiliar. Calculei SHA-256 e SHA-512 dos ZIPs e confirmei a presença dos 64 bytes do SHA-512 de cada um em seu VSC. A verificação foi de consistência dos bytes. Assinaturas criptográficas e autenticação linha a linha ficaram fora do teste.
- O script lê as mensagens `VOTA`, filtra a data do turno e delimita a fase pelos marcadores explícitos do ciclo. Os seis logs do segundo turno também preservam registros do primeiro turno, por isso a data importa. A comparação mantém zeros iniciais e usa igualdade literal. Os arquivos do Gedai são trilhas de preparação e têm outro objeto. [Código da reprodução](../scripts/conferir_mesarios_reel.py) · [Gedai do segundo turno](https://dadosabertos.tse.jus.br/dataset/resultados-2026-logs-do-sistema-de-preparacao-das-urnas-eletronicas-gedai-2-turno)

1. Na raiz do repositório, execute o script com acesso à internet. Ele
   baixa o `aux.json`, o log `.jez` e o VSC de cada uma das seis seções nos
   dois turnos. O JSON de saída contém os URLs, hashes e localizadores.
2. Para conferir manualmente, abra o `logd.dat` dentro de cada `.jez`,
   localize as linhas indicadas na tabela e filtre a data do turno, o
   subsistema `VOTA` e o ciclo de registro após a votação. Preserve os zeros à
   esquerda ao comparar os números e masque-os ao publicar a conferência.
3. Subtraia os horários entre urnas para o mesmo tipo de evento. Em
   Bragança e Rio Maria, `17:07:53 − 17:07:51 = 2 s` para os pedidos de leitura
   e `17:08:00 − 17:07:57 = 3 s` para os registros. Repita com os outros
   pares e compare `requestSeconds` (2, 22, 23) e `registrationSeconds`
   (3, 21, 19) com o [resultado de referência](../resultados/mesarios-reel-2026.json).

```sh
mkdir local
python -X utf8 scripts/conferir_mesarios_reel.py > local/mesarios-reel-2026.json
```

Já existe uma pasta `local/`? Execute apenas o segundo comando. Se a edição
baixada diferir, compare os hashes e as linhas antes de propor uma atualização.
[Como enviar uma correção](../README.md#abra-o-método-e-contribua)

## Resposta da Justiça Eleitoral e peso da evidência

A nota de 23/11, atualizada em 27/11, atribui a casos de digitação a repetição em algumas localidades. O número pode ser formalmente aceito sem demonstrar quem o digitou. A nota explica que, na própria seção, a digital coletada pode ser comparada ao cadastro quando disponível. Para mesários de outra seção, a coleta pode ser guardada para verificação posterior. As mensagens de pedido, checagem e registro são etapas distintas. A nota consultada não apresenta as atas, os boletins de identificação ou o laudo biométrico individualizado destes três pares. A Resolução 23.751/2026 prevê novo registro de presença ao fim dos trabalhos e o Boletim de Identificação do Mesário, além da ata de comparecimento e substituições. [Nota da Justiça Eleitoral](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/repeticao-de-titulo-em-logs-de-urnas-nao-comprova-existencia-de-mesarios-virtuais) · [Resolução TSE 23.751/2026, arts. 13 e 125–128](https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-751-de-26-de-fevereiro-de-2026?texto=compilado) · [Referência técnica do TSE sobre logs, edição de 2022](https://www.tse.jus.br/eleicoes/eleicoes-2022/arquivos/formato-dos-arquivos-de-log-17-9-22/%40%40download/file/formato-arquivos-log.pdf)

**Enquadramento.** Os segundos são reais como diferença entre carimbos de eventos. Transformá-los em tempo de viagem pressupõe que as duas linhas identificam a mesma pessoa. Os registros disponíveis sustentam apenas a coincidência do número. A peça traz ressalvas legítimas, mas dramatiza a hipótese de atuação pelo software ao apresentar o caso como uma impossibilidade física. A dúvida verificável é quem registrou presença em cada mesa e como aquele número foi digitado. Ata, convocação, BIM e, se necessário, conferência autorizada da biometria são os documentos adequados. Para sustentar uma implicação na votação, seria preciso evidência específica sobre habilitação indevida ou voto computado. A conciliação de BU, RDV e totalização verifica a integridade da contagem.

## Resumo para locução

> Conferimos os arquivos originais do TSE. Os mesmos números de título aparecem, sim, em três pares de cidades. E os dois, vinte e dois e vinte e três segundos do vídeo batem com a hora em que cada urna pediu a leitura de uma digital, já no fim dos trabalhos. Isso não equivale a confirmar a identidade de uma pessoa. Em Rio Maria, Casa Nova e São Paulo, o número repetido aparece no fechamento, no lugar de outro muito parecido que aparece na abertura e volta no outro turno. É um padrão compatível com erro de digitação. Para saber quem estava em cada mesa, é preciso conferir a ata, o boletim de identificação e, se necessário, a biometria. Os três pares não demonstram atuação de mesário virtual nem alteração de votos.
