# Roteiro: Janeiro de 2027, o que muda na sua nota (Gestor Easy)

**Duração:** 4min15 · pc e celular 1080x1080, vertical 1080x1920 · mídias 95 / trilha 91 (17ª leva)

Vídeo narrado, gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS, Lucro Presumido, CRT 3) vendendo 4 capacetes, 4 jaquetas e 4 luvas Kronna para a "Moto Escola Avenida" (CNPJ, Porto Alegre), a mesma venda em 18/12/2026 (NF-e 1101) e em 05/01/2027 (NF-e 1102). Os tributos saem do motor do próprio ERP, pelo ano de emissão. Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | Primeiro de janeiro de 2027: a reforma tributária sai do teste e a nota da sua loja muda. Aqui está a mesma venda da Rota Sul Motopeças, de Porto Alegre, para uma moto escola: uma nota em dezembro e outra em janeiro. Vamos comparar. | Fiscal 2026 > lista de NF-e: notas 1/1101 (18/12/2026) e 1/1102 (05/01/2027) da Rota Sul para a Moto Escola Avenida |
| 02 | A nota de dezembro ainda segue as regras de 2026, o ano de teste: CBS de 0,9% e IBS de 0,1%. Eles aparecem na nota, mas quem entrega as obrigações acessórias fica dispensado de recolher. | NF-e 1101: card Detalhes da Nota > quadro "Regras de 2026 nesta nota": CBS 0,9% e IBS 0,1% (ano de teste) |
| 03 | Em 2026, o PIS e a COFINS continuam valendo. Como a Rota Sul é do Lucro Presumido, são 3,65% sobre a venda: vinte e um e cinquenta e oito de PIS e noventa e nove e cinquenta e sete de COFINS. | Quadro: PIS e COFINS valendo > card Tributos Tradicionais (PIS R$ 21,58, COFINS R$ 99,57) |
| 04 | Agora, a mesma venda em janeiro. O quadro das regras do ano já mostra o que mudou: a CBS passa a ser cobrada de verdade, com 11,2%. | NF-e 1102: Data de Emissão 05/01/2027 > quadro "Regras de 2027 nesta nota": CBS 11,2% |
| 05 | De onde vem esse número? O Tribunal de Contas da União calculou a alíquota de referência da CBS em 11,3%, e a lei manda tirar 0,1 ponto em 2027 e 2028. O Senado ainda pode fixar outro valor por resolução. Se não fixar a tempo, vale o cálculo do Tribunal, e o sistema avisa isso na própria nota. | Linha da CBS: referência 11,3% menos 0,1 ponto; aviso do TCU/Senado |
| 06 | E o PIS e a COFINS deixam de existir. A Lei Complementar 214 revoga os dois a partir de primeiro de janeiro de 2027. Na nota de janeiro, eles estão zerados. | Linha PIS e COFINS extintos > Tributos Tradicionais zerados |
| 07 | O IBS continua com 0,1%, mas agora dividido: 0,05% para o estado e 0,05% para o município. Cada item mostra as duas partes, e o XML vai com os dois grupos preenchidos. | Linha do IBS (0,05% UF + 0,05% município) > coluna IBS dos itens |
| 08 | Um detalhe que pesa no bolso: o ICMS não entra na base da CBS e do IBS. De 2026 a 2032, a lei tira da base o ICMS, o ISS, o PIS e a COFINS. Nesta nota, três mil trezentos e dezoito reais de itens, menos quinhentos e sessenta e quatro de ICMS, dá a base de dois mil setecentos e cinquenta e quatro. | Bloco da base: itens R$ 3.318,80 − ICMS R$ 564,19 = base R$ 2.754,61 |
| 09 | Resultado: a CBS da nota de janeiro é trezentos e oito reais e cinquenta e um centavos. Parece muito mais que o PIS e a COFINS, mas a CBS não é cumulativa: você desconta o crédito da CBS que veio nas suas compras, e só paga a diferença. | Card Tributos da Reforma (CBS R$ 308,51) e Tributos Tradicionais |
| 10 | Na nota autorizada, o quadro do split payment já traz o que o banco vai pedir: a chave da nota, a CBS e o IBS. Em 2027 o split é opcional e só entre empresas; a obrigação está prevista para 2028, ainda sem data. | Card Split Payment CGIBS da nota autorizada |
| 11 | E o Imposto Seletivo? Pela Medida Provisória 1.399, ele começa em 2 de fevereiro de 2027, cobrado uma vez, do fabricante ou do importador, em itens como cigarro, bebida e automóvel. Moto ficou fora da lista, e o cadastro do produto mostra isso pelo NCM. | Cadastro da moto Trilhax TX 160 (NCM 8711) > aba Precificação: aviso do Imposto Seletivo |
| 12 | No cadastro do produto, o painel de custo real mostra o capacete com as regras de 2026: 3,65% de PIS e COFINS sobre a venda, e preço mínimo de cento e quarenta e dois reais e sessenta e um. | Cadastro do capacete > Precificação: painel Custo real, Lucro Presumido/2026, despesas 3,65%, preço mínimo R$ 142,61 |
| 13 | Troque o ano de referência dos impostos para 2027 e salve. Sai o PIS e a COFINS, entra a CBS, e a CBS destacada na nota de compra vira crédito: o preço mínimo do mesmo capacete cai para cento e trinta e cinco e sessenta e sete. | Produtos > Custo real: ano de referência 2027 > Salvar > capacete: CBS com crédito, preço mínimo R$ 135,67 |
| 14 | Nada para configurar na virada: com o padrão de 2026 nas configurações fiscais, cada nota usa a alíquota do ano da emissão. Se a sua loja é do Simples Nacional, a CBS fica dentro do DAS no lugar do PIS e da COFINS; a escolha de pagar por fora tem vídeo próprio. | Fiscal 2026 > Configurações: aviso "alíquotas por ano" e campo CBS 0,9 (padrão de 2026) |
| 15 | Janeiro de 2027 no Gestor Easy: CBS de verdade, PIS e COFINS fora, IBS dividido e a base certa, nota por nota. Conheça em erp.gestoreasy.com.br. | NF-e 1102: quadro Regras de 2027; encerramento com o site |

## Base legal conferida (texto vigente, 03/12/2026)

- LC 214/2025, art. 12, § 2º, V: de 2026 a 2032 ficam fora da base do IBS e da CBS o ICMS, o ISS, o PIS e a COFINS.
- LC 214/2025, art. 346: 2026 é ano de teste (CBS 0,9% e IBS 0,1%), com dispensa de recolhimento para quem cumpre as obrigações acessórias.
- LC 214/2025, art. 344: IBS de 0,1% em 2027 e 2028, sendo 0,05% estadual e 0,05% municipal.
- LC 214/2025, art. 347: CBS de 2027 e 2028 = alíquota de referência menos 0,1 ponto percentual.
- LC 214/2025, art. 542: PIS e COFINS revogados a partir de 1º/01/2027.
- TCU, Acórdão 2933/2026: referência da CBS 11,3468%, arredondada para 11,3% (11,2% efetiva). O Senado pode fixar outra por resolução; sem resolução a tempo, vale o cálculo do TCU.
- MP 1.399/2026: alíquotas do Imposto Seletivo para 2027, com efeitos a partir de 02/02/2027; motocicletas fora da lista.
- Split payment: opcional e só entre empresas em 2027; obrigação prevista para 2028, ainda sem data.

## Correções feitas no sistema para o vídeo (deploy sem migrate e sem seeder)

1. Base do IBS/CBS: o motor calculava a CBS e o IBS sobre o valor cheio do item, com o ICMS dentro. Agora tira da base o ICMS próprio (CSTs 00, 10, 20, 51, 70 e 90), o DIFAL e o FCP da partilha, e o PIS e a COFINS (só até 2026 ou em nota de ajuste), de 2026 a 2032, como manda o art. 12, § 2º, V. Na transmissão com DIFAL, a base é recalculada depois da partilha.
2. Nota de 2027 com CBS de 0,9%: a alíquota de teste de 2026, gravada como padrão na configuração e nos itens, era tratada como "informada" e ia para a nota de 2027. Agora, fora de 2026, os 0,9% e 0,1% de teste dão lugar à alíquota do ano (CBS 11,2%, IBS 0,05% + 0,05%); uma alíquota diferente, informada de propósito, continua valendo.
3. NF-e: novo quadro "Regras de <ano> nesta nota", com a CBS do ano (e o aviso TCU/Senado), o IBS dividido, PIS e COFINS, e a conta da base (itens − ICMS − DIFAL − PIS/COFINS).
4. Configurações fiscais: aviso de que, com o padrão de 2026, cada nota usa a alíquota do ano da emissão.
5. Testes: 7 testes novos (tests/Unit/Fiscal2026/BaseIbsCbsSemIcmsPisCofinsTest.php), todos passando.

## Pontos de atenção (dito com honestidade)

- Em produção, FISCAL_IMPOSTO_SELETIVO e FISCAL_SPLIT_PAYMENT_TRIBUTARIO estão desligados por padrão no .env. O aviso do Imposto Seletivo no cadastro depende da primeira; o quadro do split aparece em toda nota autorizada.
- Rascunhos já salvos só atualizam a base ao recalcular (a caixa "recalcular tributos" na transmissão vem marcada).
- A alíquota de 11,2% segue o TCU; se o Senado publicar resolução com outro valor até 15/12, basta atualizar a tabela única (AliquotasReformaTributaria).
