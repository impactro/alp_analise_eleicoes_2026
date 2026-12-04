# Os 14 milhões entre turnos — checagem do Reel de Konstantinos Dogas

Assista ao episódio 2 do Pergunte Aí. [YouTube Shorts](https://www.youtube.com/shorts/hS_2kSnki_E) · [Instagram Reels](https://www.instagram.com/reel/DggA2PjvPMJ/)

O Reel combina números de duas escalas. Entre **00:29 e 00:41**, mostra o
placar de uma seção de Ceilândia. Entre **00:48 e 01:05**, propõe uma
interpretação nacional. Entre **01:40 e 02:02**, discute municípios em que o
comparecimento caiu. A verificação abaixo distingue o que reproduzimos e o
que ainda depende da especificação do autor. [Reel original](https://www.instagram.com/reel/DfDZD42BDMY/)

| Alegação ou pergunta | Resultado no recorte do ALP |
| --- | --- |
| DF, zona 8, seção 646 | **Confere.** Flávio 141 → 142. Lula 105 → 128. |
| Aproximadamente 14 milhões de ganho dos finalistas | **Confere.** Lula +10.376.694 e Flávio +3.721.538 somam **14.098.232**. |
| Lula ficou com 74% | **Confere como arredondamento** da participação de Lula na soma dos ganhos, **73,6028%**. |
| De quem vieram os votos | **Em aberto.** As somas por seção e turno não permitem seguir a escolha individual. |
| Flávio perdeu cerca de 50 mil votos onde o comparecimento caiu | **Recorte a esclarecer.** No recorte abaixo, 1.126 de 5.571 chaves e saldo de **−40.111**. A lista, os filtros e as exclusões do autor são necessários para comparar os resultados. |

## Arquivos e passos

Baixe o [ZIP de votação por seção para presidente](https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip)
e o [ZIP de detalhe por seção](https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip).
Os dois fazem parte da página [Resultados 2026 do TSE](https://dadosabertos.tse.jus.br/dataset/resultados-2026).
A partir da raiz do repositório, guarde os ZIPs em `local/`. O script confere
o SHA-256 dos dois arquivos com a edição de referência e lê somente
`votacao_secao_2026_BR.csv` e `detalhe_votacao_secao_2026_BR.csv` dentro deles.
Os hashes, as datas de geração e os nomes dos membros estão na
[saída conferida](../resultados/reel-dogas.json).

1. Filtre o ano de 2026, eleição ordinária (`CD_TIPO_ELEICAO = 2`) e presidente
   (`CD_CARGO = 1`). Separe por `NR_TURNO` e some `QT_VOTOS` por `NR_VOTAVEL`
   13 e 22. Para Ceilândia, use apenas DF, zona 8 e seção 646. Na conta
   nacional, mantenha Brasil e exterior.
2. Subtraia o primeiro turno do segundo para cada candidatura. Lula
   teve **64.256.232 − 53.879.538 = 10.376.694** e Flávio Bolsonaro teve
   **59.826.041 − 56.104.503 = 3.721.538**. Os ganhos somam **14.098.232**.
   A participação de Lula nessa soma é **100 × 10.376.694 ÷ 14.098.232 =
   73,6028%**. O denominador reúne duas diferenças agregadas.
3. Para o teste municipal, exclua o exterior (`SG_UF = ZZ`) no arquivo de
   detalhe e mantenha as seções instaladas e não anuladas
   (`ST_SECAO_INSTALADA = SIM`, `ST_SECAO_ANULADA = NÃO`). Some
   `QT_COMPARECIMENTO` por UF, código de município e turno. Das 5.571 chaves
   municipais presentes nos dois turnos, mantenha as 1.126 em que o
   comparecimento absoluto caiu. Cruze as seções elegíveis de cada turno
   com a votação do candidato 22 pelas chaves de UF, município, zona e
   seção dentro do mesmo turno. O saldo desse grupo é **6.164.892 −
   6.205.003 = −40.111**.

```sh
python -X utf8 -m scripts.conferir_reel_dogas --votes local/votacao_secao_2026_BR.zip --detail local/detalhe_votacao_secao_2026.zip > local/reel-dogas.json
```

Compare os campos `ceilandiaZone8Section646`, `sumOfGains`, `lulaPctOfSum` e
`flavioNetInDecliningMunicipalities` com a referência. Se o TSE trocar uma
edição, registre o novo hash e compare as versões antes de atualizar o
resultado. [Script](../scripts/conferir_reel_dogas.py) · [Saída conferida](../resultados/reel-dogas.json) · [Como enviar uma correção](../README.md#abra-o-método-e-contribua)
