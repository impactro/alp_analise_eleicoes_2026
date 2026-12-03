# Os 14 milhões entre turnos — checagem do Reel de Konstantinos Dogas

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
A saída registra as edições e SHA-256. Leia só o CSV nacional de cada ZIP
para evitar contar de novo os membros estaduais.

1. Filtre eleição ordinária (`CD_TIPO_ELEICAO = 2`) e presidente (`CD_CARGO = 1`).
   Separe por `NR_TURNO`. Some `QT_VOTOS` por `NR_VOTAVEL` 13 e 22. Na conta
   nacional, mantenha Brasil e exterior.
2. Subtraia o primeiro turno do segundo em cada candidatura. Divida o ganho de
   Lula pela soma dos ganhos. O denominador não representa eleitores únicos.
3. No detalhe, restrinja o teste municipal às seções instaladas e não anuladas no
   território nacional. Some `QT_COMPARECIMENTO` por `SG_UF`, `CD_MUNICIPIO`
   e turno. Mantenha as chaves presentes nos dois turnos com menos
   comparecimentos no segundo. Junte os votos de Flávio das seções desse
   universo e subtraia **6.164.892 − 6.205.003**.

```sh
python -m scripts.conferir_reel_dogas --votes votacao_secao_2026_BR.zip --detail detalhe_votacao_secao_2026.zip
```

Para propor uma revisão, inclua a fonte original, a edição, os filtros, as
chaves, o comando e o resultado que outra pessoa deve obter. [Script](../scripts/conferir_reel_dogas.py) · [Saída conferida](../resultados/reel-dogas.json)
