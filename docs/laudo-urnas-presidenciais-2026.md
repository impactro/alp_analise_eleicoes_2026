# Alegações de fraude nas urnas em 2026

Laudo técnico sobre o segundo turno presidencial brasileiro · 28 de novembro de 2026

[Complemento sobre o corte das 17h, a abstenção e os relatos de voto em nome de ausentes](urna-17h-e-ausencias.md) · [Prompts e respostas para checagem](prompts-checagem-urnas-2026.md)

## Conclusão do laudo

As alegações examinadas **não demonstram fraude sistêmica nem alteração do resultado presidencial de 2026**. A recontagem do CSV oficial por seção, conciliado com o detalhe de votação, chegou aos números proclamados para os dois finalistas. A margem foi de **4.430.191 votos**. A conclusão abrange os mecanismos e as fontes examinados até 28 de novembro de 2026.

Unanimidade em algumas seções, desvios da Lei de Benford e mudanças na liderança ocorreram nos dados. Cada observação tem uma unidade e um mecanismo próprios. A evidência que permitiria atribuir irregularidades a eleitores, urnas ou processos específicos varia conforme a alegação. [Resultados abertos do TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026) · [Proclamação do 2º turno](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/presidente-do-tse-anuncia-reeleicao-de-lula-e-faz-balanco-do-2o-turno-das-eleicoes-2026)

## A soma nacional fecha com o resultado proclamado

| Presidente · 2º turno de 2026 | Soma por seção em 499.205 seções elegíveis |
| --- | ---: |
| Lula | 64.256.232 |
| Flávio Bolsonaro | 59.826.041 |
| Votos válidos | 124.082.273 |
| Brancos | 1.430.496 |
| Nulos | 2.723.305 |
| Comparecimento no recorte | 128.236.074 |

Das 499.248 seções no detalhe presidencial, 41 estavam marcadas como não instaladas e duas tinham zero votos nominais. A soma de votos por opção foi conciliada por UF, município TSE, zona e seção. Em publicação separada, o projeto Auditoria TSE 2026 reportou soma idêntica usando BWEB e comparação com o relatório SISTOT, sem diferença de votos para os finalistas em nenhuma UF. O trabalho de terceiros usa arquivos do próprio sistema eleitoral. [Dados por seção](https://dadosabertos.tse.jus.br/dataset/resultados-2026) · [Boletins publicados](https://dadosabertos.tse.jus.br/dataset/resultados-2026-boletim-de-urna) · [Auditoria TSE 2026, execução publicada](https://auditoria-tse-2026.com.br/soma-oficial.html)

A investigação posterior de Gabriel Carvalho relata **499.177 pareamentos BU–RDV**, com igualdade nos votos dos dois finalistas. As 586 diferenças relatadas referem-se à classificação de nulos. O estudo WMIT relata 110.950 comparações em seis UFs sem diferença de contagem, em amostra própria. Ambos são resultados publicados por seus autores. As diferenças na cobertura de 499.177, 499.205 e outras contagens dependem da camada de arquivo, da presença de votos válidos e dos critérios de pareamento. [Relatório A4 de Gabriel Carvalho](https://github.com/Gabriel-Alexandre/investigacao-segundo-turno-2026/blob/main/RELATORIO.md) · [Relatório WMIT](https://wmit.com.br/pdf/RELATORIO_FORENSE_2026.pdf)

### Conferência própria dos BWEB do Amazonas e de Roraima

Os CSVs BWEB, com SHA-512 igual ao publicado pelo TSE, conciliaram os votos dos dois finalistas nas **8.157 seções do Amazonas** e **1.519 de Roraima**. A conferência foi direcionada para estas UFs. O SHA-512 confirma os bytes do ZIP frente ao checksum publicado. Vias obtidas em campo fornecem uma trilha de evidência adicional. [BWEB e checksums oficiais](https://dadosabertos.tse.jus.br/dataset/resultados-2026-boletim-de-urna)

A seção 8.2 do relatório WMIT dá 0,02% para uma estimativa de 2.063 votos sobre a margem nacional. A divisão por 4.430.191 resulta em cerca de 0,047%. O numerador representa lacunas declaradas pelos autores. [Relatório WMIT](https://wmit.com.br/pdf/RELATORIO_FORENSE_2026.pdf)

## Benford se desvia nos dois anos e para os dois candidatos

O relatório que circulou como documento do TSE usou o primeiro dígito dos votos por seção para sugerir fraude. Recalculei o primeiro e o segundo dígitos dos dois finalistas em 2022 e 2026. A presença do número **1** como primeiro dígito ficou de **60,81% a 61,88%**, ante **30,10%** na distribuição teórica de Benford. A discrepância aparece nos quatro grupos. [Documento examinado pela Justiça Eleitoral](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/relatorio-apocrifo-distorce-dados-para-sugerir-fraude-nas-eleicoes-2026)

| Segundo turno | Candidato | Primeiro dígito 1 | Distância no 1º dígito | Distância no 2º dígito |
| --- | --- | ---: | ---: | ---: |
| 2022 | Lula | 61,13% | 36,22 pp | 5,13 pp |
| 2022 | Jair Bolsonaro | 61,35% | 31,99 pp | 3,25 pp |
| 2026 | Lula | 60,81% | 35,61 pp | 5,11 pp |
| 2026 | Flávio Bolsonaro | 61,88% | 33,66 pp | 4,55 pp |

A distância é metade da soma dos desvios absolutos entre frequências observadas e teóricas, em pontos percentuais. Excluí zeros para o primeiro dígito e contagens menores que dez para o segundo. As contagens por seção têm limites de tamanho e dependem da geografia eleitoral. Um teste contra a distribuição de Benford mede aderência a essa referência. Ele não estima quantos votos foram manipulados. O segundo dígito pode servir à triagem com controles adequados. Estudos originais mostram limites de sensibilidade e falsos alarmes. [Deckert, Myagkov e Ordeshook](https://doi.org/10.1093/pan/mpr014) · [Walter Mebane](https://www.umich.edu/~wmebane/fraud06.pdf) · [Klimek et al.](https://doi.org/10.1073/pnas.1210722109)

## A unanimidade dos votos válidos foi rara e ocorreu nos dois sentidos

A alegação de **124 mil urnas** não corresponde ao universo recontado. Em 2026, **106 de 499.205 seções** tiveram votos válidos exclusivamente para Lula e quatro exclusivamente para Flávio Bolsonaro. Nas 106, Lula somou **14.860 votos**, com 362 votos brancos ou nulos. A comparação nacional de 2022 encontrou **143** seções só com votos válidos para Lula e quatro só para Jair Bolsonaro. Os grupos somaram 110 seções em 2026 e 147 em 2022, cerca de 0,022% e 0,031% dos respectivos universos analisados. [Checagem e denominadores do TSE](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/e-falso-que-124-mil-urnas-tenham-registrado-votos-apenas-para-lula-no-2o-turno-das-eleicoes-2026) · [Vídeo de Gabriel Carvalho](https://www.youtube.com/watch?v=l5aT6mD0Hpo)

Placar repetido e unanimidade justificam localizar as chaves das seções e verificar os documentos. Seções pequenas, vizinhas ou com eleitorados semelhantes podem produzir resultados parecidos. A chance calculada com uma probabilidade nacional única por eleitor pressupõe uma homogeneidade incompatível com a distribuição geográfica do voto. Para testar duplicação, compare a identificação, o conteúdo, a assinatura e as vias do boletim de cada seção. [Modelo de anomalias sensível à agregação](https://doi.org/10.1073/pnas.1210722109)

## O horário de divulgação não identifica a hora em que se votou

Houve prorrogação extraordinária até as 19h nas seções que ainda estavam abertas, com suspensão temporária do recebimento e da divulgação. Três relógios precisam ser mantidos separados: registro do voto, fechamento da seção e recebimento ou publicação do boletim. Uma seção fechada após as 17h contém votos de todo o dia. A curva do painel acumula os boletins que chegaram, e variações na composição geográfica dos lotes podem mudar a liderança. A revisão histórica do ALP conferiu 21 observações nacionais em capturas preservadas e encontrou uma observação estadual sem correspondência naquela coleção. [Painel e cronologia do TSE](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/como-a-totalizacao-dos-votos-evoluiu-ferramenta-do-tse-permite-acompanhar-o-processo) · [Material público da pesquisa ALP](https://www.youtube.com/watch?v=WZJsq1Vimto)

O TSE publicou **34.393 registros de voto após as 17h** em território nacional, incluindo pessoas que já poderiam votar por estarem na fila. A revisão anterior do ALP reproduziu 34.393 na captura preservada do autor. A versão final dele usou **34.424**, com ajuste de fuso de 31 registros no oeste do Amazonas que segue sem reconciliação independente neste laudo. O RDV preserva o sigilo, portanto o lote de registros tardios não traz a distribuição por candidatura. Mesmo atribuindo todos os 34.393 a um candidato, sua retirada direta alteraria a margem em apenas **0,78% da diferença final**. A conta não estima o efeito causal da decisão ou de dificuldades de acesso e transporte. [Contagem e recorte publicados pelo TSE](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/eleicoes-2026-mais-de-34-mil-votos-foram-registrados-apos-as-17h-no-2o-turno)

## Óbito, duplicidade e ausência exigem comprovação individual

**Idade e população.** O projeto ALP reproduziu **297.977** eleitores cadastrados com 100 anos ou mais em 2026 e **149.424** residentes com 96 anos ou mais no Censo de 2022. A diferença de **148.553** compara data, condição e universo diferentes. O arquivo de comparecimento usado naquela reprodução continha apenas o primeiro turno, no qual registrou 2.141 comparecimentos na faixa 100+. Também foram encontrados **120 municípios** em que o comparecimento de 2026 supera a população residente do Censo de 2022, com vantagem de Flávio em 45 deles. São cortes que justificam conciliar domicílio eleitoral, crescimento, mobilidade, limites territoriais e a edição das fontes. Para testar voto em nome de falecido, a unidade adequada é uma inscrição validada contra registro de óbito e comparecimento no turno, com acesso legal aos registros. [Cadastro e resultados TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026) · [Censo IBGE, tabela 9514](https://sidra.ibge.gov.br/tabela/9514) · [Estimativas de 2026, IBGE](https://www.ibge.gov.br/estatisticas/sociais/populacao/9103-estimativas-de-populacao.html)

**“Eleitor já votou” e habilitação alternativa.** A análise ALP reproduziu **113.315 avisos** na captura do autor. A contagem é de eventos em log. Para investigar uma denúncia, é preciso distinguir tentativa de habilitação, repetição de evento, urna substituída, comparecimento e voto efetivamente computado. A habilitação sem digital pode decorrer de identificação alternativa prevista. Uma suspeita individual pode ser investigada com registros de habilitação, caderno e ata da mesa, contingência e cadeia de custódia. Os arquivos públicos não vinculam a identidade do eleitor à sua escolha. O vídeo posterior de Gabriel Carvalho cita casos individuais. O desfecho processual do caso de Salvador citado no vídeo não foi confirmado em fonte primária nesta pesquisa. [Vídeo sobre mesários](https://www.youtube.com/watch?v=GMi7q2QetgQ) · [Procedimentos de identificação](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/voto-espirita-e-falso-que-mesarios-votaram-no-lugar-de-eleitores-mortos-ou-ausentes-apos-as-17h) · [Orientação sobre divergência de comparecimento](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/e-enganosa-a-orientacao-de-fotografar-caderno-de-votacao-e-registrar-boletim-de-ocorrencia-se-outro-eleitor-votar-em-seu-lugar)

## Os saldos explicam a aritmética da virada

Flávio liderou o primeiro turno por **2.224.965 votos**. Entre turnos, Lula ganhou **10.376.694 votos nominais válidos** e Flávio ganhou **3.721.538**. Juntos, os ganhos de **14.098.232** são a soma dos **9.316.747** votos válidos de outras candidaturas no primeiro turno e do aumento de **4.781.485** no total de válidos. Essa é uma identidade contábil nacional. Mudanças de comparecimento, brancos e nulos também influenciam o total de válidos, e o saldo por município pode ocultar fluxos em ambas as direções. Uma regressão ecológica sobre seções depende de hipóteses e exposição a confundidores. [Resultado por turno, TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026) · [Comparação de comparecimento e votos entre turnos](https://www.justicaeleitoral.jus.br/fato-ou-boato/checagens/2026/e-falso-que-virada-de-votos-no-segundo-turno-seja-impossivel-ou-comprove-fraude-nas-eleicoes) · [Modelo e controles do estudo de Gabriel Carvalho](https://github.com/Gabriel-Alexandre/investigacao-segundo-turno-2026/blob/main/RELATORIO.md)

## Como investigar e quantificar uma divergência

1. **Definir a acusação antes da conta.** Identificar turno, cargo, UF, município, zona, seção, mecanismo suspeito e hipótese alternativa. Fixar cobertura, fontes e regra de decisão antes de examinar os casos extremos.
2. **Preservar a evidência correspondente.** Para a totalização, confrontar uma via impressa ou QR obtido na seção com BU eletrônico, conferir assinatura e seguir a trilha até a publicação. Para contagem, conferir RDV e BU e os testes com votos conhecidos. Para identidade e contingência, consultar registros autorizados e atas. Para tempo, cruzar eventos de log e relógios documentados, respeitando fuso, correções de relógio, reinícios e substituições.
3. **Calcular discrepâncias por unidade e por candidato.** Para uma seção validada, calcular votos publicados menos votos do documento comparável para cada candidato. Investigar casos ainda abertos, duplicação, retificação e sobreposição de hipóteses. Somar apenas diferenças atribuíveis ao mecanismo e manter documentação da direção do efeito.
4. **Medir a alteração da margem, se houver prova da diferença.** Uma adição ou retirada unilateral muda a margem em uma unidade por voto. Uma transferência entre os dois finalistas muda em duas. Com margem de 4.430.191, seriam necessárias ao menos **4.430.192** alterações unilaterais favoráveis ou **2.215.096** transferências no sentido de inverter o resultado, mantidos os demais votos. Esses são limiares aritméticos. Uma amostra direcionada sem desenho probabilístico não fornece taxa nacional.

O TSE publicou **648 testes de integridade nos dois turnos**, 597 tradicionais e 51 com biometria, e o TCU acompanhou os trabalhos. São verificações amostrais com votos conhecidos. Procurei a publicação do relatório conclusivo do TCU no processo 020.282/2026-5 e encontrei o registro da fiscalização. A conclusão final do TCU não foi utilizada como evidência. A concordância entre arquivos digitais da mesma cadeia verifica consistência. Vias de BU obtidas em campo, testes de integridade e documentos com cadeia de custódia reforçam a independência das verificações. [Relatórios dos testes](https://www.tse.jus.br/eleicoes/eleicoes-2026-content/testes-de-integridade-relatorios-referentes-aos-1o-e-2o-turnos) · [Ação de controle do TCU](https://pesquisa.apps.tcu.gov.br/doc/acordao-completo/2558/2026/Plen%C3%A1rio) · [Oportunidades de fiscalização e auditoria](https://www.justicaeleitoral.jus.br/urna-eletronica/oportunidades-de-auditoria-e-fiscalizacao.html)

## Escopo e reprodução

O cálculo próprio usou quatro ZIPs oficiais preservados no ALP, de votação e detalhe por seção para **2022 e 2026**, com SHA-256 conferido. Leu somente o membro nacional _BR.csv de cada arquivo. Filtrou eleições ordinárias, presidente, segundo turno, seção instalada, não anulada e com nominal positivo. Exigiu reconciliação de candidatos, brancos, nulos e comparecimento na chave UF, município TSE, zona e seção. Uma opção esparsa só foi tratada como zero dentro de uma seção conciliada.

A amostragem de vídeos e sites é temática, concentrada nas alegações que permitem testes distintos. Inclui os dois vídeos de Gabriel Carvalho, a narrativa atribuída a um relatório apócrifo, o estudo subsequente do autor, os trabalhos Atlas/Auditoria TSE e WMIT e fontes de auditoria oficial. O laudo verifica as afirmações delimitadas acima. Outras hipóteses exigem seus próprios recortes e evidências. A recontagem de votos de candidatos não identifica votos individuais. O alcance inclui apenas os artefatos públicos e os controles descritos. [Resultados oficiais de 2022](https://dadosabertos.tse.jus.br/dataset/resultados-2022) · [Resultados oficiais de 2026](https://dadosabertos.tse.jus.br/dataset/resultados-2026)

### Arquivos e hashes verificados

- [votacao_secao_2022_BR.csv](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2022_BR.zip) · geração interna 01/11/2022 16:05:25 · SHA-256 `9353993de5cf03778aef44e01d4925e7ee105f5262491d344a2f0dbc956b0139`.
- [detalhe_votacao_secao_2022_BR.csv](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2022.zip) · geração interna 15/02/2024 15:56:11 · SHA-256 `ad22c50b9e6d9dfb096a2170680a190f1734895ba89d8977b95fd63ca02c03da`.
- [votacao_secao_2026_BR.csv](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip) · geração interna 26/10/2026 12:07:25 · SHA-256 `c928321f63f2d095706fca73d4607c048d2ada23bda6876455d6911aaf1bc9c1`.
- [detalhe_votacao_secao_2026_BR.csv](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip) · geração interna 26/10/2026 09:49:06 · SHA-256 `8ef9ce3a85cde260471faf7a83a9b4f5ccf3993fdda942aacaa658574344789c`.
- [bweb_2t_AM_261020260742.zip](https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes2026/buweb/bweb_2t_AM_261020260742.zip) · [checksum publicado](https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes2026/buweb/bweb_2t_AM_261020260742.zip.sha512) · SHA-512 `c87f558d88f478afaed40d452855e34eb99772fb4214b2c913824fd5adb816d324c6c040ab35d5e17e953e0d752b882c27304bd3c9139a9f96a765e2356c5ce8`.
- [bweb_2t_RR_261020260742.zip](https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes2026/buweb/bweb_2t_RR_261020260742.zip) · [checksum publicado](https://cdn.tse.jus.br/estatistica/sead/eleicoes/eleicoes2026/buweb/bweb_2t_RR_261020260742.zip.sha512) · SHA-512 `3986628e101b7a9fc24ab5377e0ed8b2eb94fa735b5999aa408df37d3be91d1c4d8ab11c8bec03398dcc0005b76782617a5045cb170e0efafdeabd1602d6d4cf`.

[Programa de reprodução](../scripts/conferir_digitos_eleitorais.py). A partir da raiz do repositório:

```text
python -s -m scripts.conferir_digitos_eleitorais --year ANO --votes ZIP_VOTACAO --detail ZIP_DETALHE
```

Na análise dos BWEB, inclua `--bu ZIP_BWEB ARQUIVO_SHA512` uma vez por UF. O programa imprime os totais, denominadores, frequências e indicadores de conciliação em JSON.
