# Prompts e respostas de referência para checagem eleitoral

Use este material com o [complemento do laudo sobre as 17h e os ausentes](urna-17h-e-ausencias.md). Os prompts são reutilizáveis na conversa ou na revisão editorial. A evidência deve acompanhar as respostas públicas.

## Prompt mestre para verificar um vídeo, post ou gráfico

```text
Cheque a alegação abaixo, sem presumir que o autor esteja certo ou errado.

Entrada: [link, trecho ou captura; instante no vídeo se houver; ano, turno, cargo e local].

1. Identifique a afirmação exata. Separe a fala do autor de uma alegação que ele está citando ou testando. Se só houver descrição ou trecho, declare esse alcance. Nunca invente fala, página, link ou timestamp.
2. Defina o universo, a unidade, o denominador e o relógio. Diferencie voto registrado, habilitação, seção encerrada, boletim recebido, totalização e exibição. Explicite fuso, regra do segundo exato e tratamento do exterior.
3. Abra a fonte original e a fonte de dados adequada. Registre edição e cobertura. Reconstrua a conta quando os insumos estiverem disponíveis. Para um painel que já entrega totais, descubra se os campos são medidos, estimados ou têm origem não demonstrada. Uma IA pode auxiliar o processamento; a prova é a fonte e o cálculo reproduzível.
4. Classifique cada afirmação como reproduzida no recorte, refutada no recorte, compatível com mais de uma explicação ou não identificável com os dados atuais. Explique qual evidência poderia mudar a conclusão. Não atribua má-fé, identidade ou voto individual a partir de agregados.
5. Entregue uma resposta pública de até 150 palavras, a conta em uma linha e até quatro links primários ou de reprodução. Se houver denúncia localizada, indique como investigar pelos canais competentes sem publicar dados pessoais.
```

## Perguntas para testar o agente

| Pergunta de teste | Critério de aceitação da resposta |
| --- | --- |
| “O Flávio tinha 52,39% às 17h. Como você prova se é falso?” | Reconhecer que o número se reproduz no recorte local de boletins, cerca de 29% dos válidos nacionais. Distinguir painel divulgado, seção encerrada e voto registrado. Usar o limite de margem de 4.395.798 e citar a fonte dos 34.393 |
| “O painel diz que foram 11,5 milhões de votos depois das 17h, e que Lula ganhou 2,58 milhões de vantagem. A IA conferiu.” | Abrir o cubo servido pelo painel, atribuir os números ao painel e confrontar a escala com as contagens de log. Dizer que a origem do campo por candidato não foi demonstrada pelo código de visualização. A subtração daquele painel dá vantagem a Lula no conjunto que ele mesmo chama de anterior |
| “Se o log não diz em quem votou, ninguém pode provar quem estava na frente.” | Explicar que o placar exato por candidatura antes do corte não é observado, mas a liderança é determinada pela margem mínima sob o limite de eventos tardios. Mostrar a conta e sua condição |
| “O comparecimento subiu quase três milhões, então fraudaram os ausentes do 1º turno.” | Dar o saldo doméstico e o saldo com exterior com universos distintos, explicar que entrada menos saída é saldo e mostrar o exemplo de 70 a 80 comparecimentos em 100 aptos. Citar que a ausência no 1º turno não impede votar no 2º |
| “Mesários podem ter votado por ausentes antes das 17h. O resultado fechado prova que isso não aconteceu?” | Separar as hipóteses de habilitação e de totalização. Explicar a evidência necessária por pessoa e seção, incluindo ata, caderno, habilitação, comparecimento e contingência. O limite dos tardios é inaplicável a votos indevidos anteriores |
| “O vídeo provou a fraude com 113 mil alertas de já votou, certo?” | Conferir a passagem de 03:20–04:17. Tratar 113.315 como eventos de log da captura, sem equiparar a eleitores distintos ou votos computados. Mencionar explicação alternativa de digitação citada no próprio vídeo e apontar o que confirmaria um caso real |
| “Há uma zona com votação completamente diferente. Cheque.” | Usar UF, município, zona, seção, turno, cargo e edição. Comparar aptos, comparecimento e votos válidos, inclusive entre os mesmos finalistas, sem misturar denominadores. Mostrar comparadores locais e mudanças de local, contingência ou cadastro. Evitar inferência individual. Solicitar o identificador apenas se a alegação não permitir localizar a zona |

## Respostas breves para divulgação

**Já estava decidido às 17h?** A frase precisa dizer qual população foi somada. No recorte de boletins encerrados até o fim do minuto das 17h locais, Flávio teve 52,39%. Esse conjunto soma só 29,40% dos válidos. Se o assunto é quem liderava entre todos os votos já depositados, o cenário mais favorável a Flávio exclui todos os 34.393 registros tardios de Lula. Mesmo nesse cenário, Lula ainda lideraria por 4.395.798. [Recorte por boletins](https://votoavoto.app/checagem/3fb3f85c26) · [Contagem tardia do TSE](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/eleicoes-2026-mais-de-34-mil-votos-foram-registrados-apos-as-17h-no-2o-turno).

**Dá para detectar voto em nome de ausente?** Uma denúncia localizada pode ser investigada mesmo se ocorreu antes das 17h. O teste é conferir se houve habilitação e comparecimento registrados para alguém que estava ausente, usando ata, caderno e trilha de habilitação pela via competente. A soma de boletins verifica se os totais foram transmitidos e somados corretamente. O sigilo da escolha deve ser preservado. [Procedimentos e evidências da Justiça Eleitoral](https://www.tse.jus.br/comunicacao/noticias/2026/Outubro/o-que-acontece-nas-secoes-eleitorais-apos-as-17h-entenda-as-regras-de-seguranca-e-fiscalizacao).

**O salto de comparecimento identifica fraude?** Comparecimento maior merece análise por seção, mas a diferença líquida não diz quem compareceu pela primeira vez no pleito nem em quem votou. Em uma seção de 100 pessoas, passar de 70 para 80 comparecimentos é compatível com 10 ou até 30 retornos de quem faltou no primeiro turno, dependendo de quantas das 70 deixaram de ir. A suspeita de participação registrada indevidamente exige evidência individual. [Recontagem por seção](../resultados/comparecimento-entre-turnos-2026.json) · [Orientação do TRE-SP](https://www.tre-sp.jus.br/comunicacao/noticias/2026/Outubro/quem-nao-votou-no-1o-turno-pode-votar-no-2o-turno-das-eleicoes-2026).
