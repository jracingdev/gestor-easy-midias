# Roteiro: IBS e CBS na prática, débito menos crédito (Gestor Easy)

**Duração:** 3min13 · pc e celular 1080x1080, vertical 1080x1920 · mídias 97 / trilha 93

Vídeo narrado gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS, Lucro Presumido), competências 10/2026 e 11/2026. Vendas por NF-e com IBS 0,1% e CBS 0,9% (ano de teste) para lojas de motopeças do RS e uma do ES; compras de fornecedores fictícios (Distribuidora Sul Pneus, Freios Sul, Kronna, Moura). Outubro fechou com CBS a recuperar (compra maior que venda), que abate novembro.

Base legal conferida no texto compilado da LC 214/2025 (Planalto): art. 45 (apuração débito − crédito, entregue à RFB e ao Comitê Gestor; saldo credor abate os meses seguintes), art. 46 (apuração assistida; silêncio até o prazo = valor confessado), art. 47 (crédito separado por tributo, § 1º; Simples dá crédito do valor pago, § 9º), art. 48 (crédito sem prova de pagamento enquanto não há split payment, com destaque correto), art. 39 (ressarcimento), art. 57 (uso e consumo pessoal sem crédito), art. 348 (2026: dispensa de recolhimento para quem cumpre as obrigações acessórias). IBS e CBS **não** vão na DCTFWeb.

Narração em voz neural (pt-BR-AntonioNeural +6%). Tela inteira o tempo todo.

| # | Narração | Tela |
|---|---|---|
| 01 | Na reforma tributária, o IBS e a CBS funcionam numa conta simples: o imposto das suas vendas, menos o crédito das suas compras. Veja como o Gestor Easy fecha essa conta todo mês, e o que conferir antes do prazo. | Gestor Contador > Fiscal > Apuração de Impostos (tela vazia) |
| 02 | No Gestor Contador, abra Fiscal e Apuração de Impostos. O aviso já diz: aqui, o IBS e a CBS não são a soma das notas. São débito menos crédito. | Caminho no topo e aviso "débito − crédito" |
| 03 | Clique em Apurar Impostos, escolha novembro e a CBS, e clique em Apurar. O sistema lê as notas de venda e de compra do mês. | Apurar Impostos: competência 11/2026, tipo CBS |
| 04 | O débito é a CBS das notas de venda: mil quatrocentos e vinte e dois reais. O crédito é a CBS das notas de compra: oitocentos e oitenta. E ainda entra o saldo que sobrou de outubro. Fica para recolher duzentos e dezoito reais e setenta e sete centavos. | Quadro do resultado: Débito R$ 1.422,70 − Crédito R$ 880,20 − saldo de outubro R$ 323,73 = R$ 218,77 |
| 05 | Agora o IBS. A conta é a mesma, mas separada: crédito de IBS só abate IBS, e crédito de CBS só abate CBS. Um não paga o outro. | Apuração do IBS: R$ 158,08 − R$ 97,80 − R$ 35,97 = R$ 24,31 |
| 06 | Lembre: 2026 é o ano de teste, com CBS de zero vírgula nove por cento e IBS de zero vírgula um. Quem cumpre as obrigações, como emitir as notas com IBS e CBS, fica dispensado de recolher. Em 2027, a conta é a mesma, com a CBS na alíquota cheia. | Linhas IBS e CBS da lista; quadro dos códigos de receita (IBS/CBS sem DARF do ERP) |
| 07 | Para ver o mês inteiro, clique em Conferência IBS/CBS. Os quadros mostram a conta: débito, menos crédito, menos o saldo do mês anterior, igual ao saldo. | Conferência IBS/CBS: quadros IBS e CBS com a conta completa |
| 08 | Logo abaixo, nota por nota: as compras que deram crédito e as vendas que deram débito. O crédito só vale com nota eletrônica e o imposto destacado certo. | Notas do mês: 3 compras (crédito) e 4 vendas (débito) |
| 09 | Atenção a um erro comum: o IBS e a CBS não vão na DCTFWeb. A Receita, para a CBS, e o Comitê Gestor, para o IBS, montam uma apuração assistida com as notas da sua loja. | Aviso "Conferência, não declaração" e regras da LC 214 (art. 45 e 46) |
| 10 | Você confirma ou ajusta essa apuração. Se não responder até o prazo, o valor do Fisco vale como dívida confessada. Por isso, compare antes: os valores daqui com os de lá. | Regra da apuração assistida e roteiro "Como conferir antes do prazo" |
| 11 | E quando a compra passa da venda? Em outubro, a loja encheu o estoque, e o crédito ficou maior que o débito. O saldo a recuperar não se perde: abateu novembro, ou pode virar pedido de ressarcimento. | Outubro: CBS a recuperar R$ 323,73; volta a novembro, saldo do mês anterior abatido |
| 12 | Para o contador, o pacote vem pronto: débito, crédito e saldo de cada imposto, e onde sai cada guia. Baixe em CSV, JSON ou XML, e guarde com os XML das notas. | Pacote para o contador e download do CSV |
| 13 | O checklist do mês mostra o que já está feito e o que falta, e o quadro ao lado resume as regras da lei. | Checklist do mês e regras da conferência |
| 14 | IBS e CBS no Gestor Easy: débito menos crédito nota por nota, conferido antes do prazo, e o contador com tudo pronto. Conheça em erp.gestoreasy.com.br. | Quadros de saldo, encerramento |

## Correções feitas no sistema para o vídeo

1. A tela "DCTFWeb IBS/CBS" mandava declarar IBS e CBS na DCTFWeb e pagar o IBS por DARF/Sicalc, o que está errado pela LC 214 (arts. 45 e 46). Virou "Conferência da apuração IBS/CBS": quadros débito − crédito − saldo anterior = saldo, notas do mês, roteiro para conferir a apuração assistida, pacote CSV/JSON/XML para o contador. Textos do DAS híbrido, DARF, obrigações e hub fiscal acertados.
2. O saldo a recuperar (crédito maior que débito) não passava para o mês seguinte. Agora abate o mês seguinte (art. 45), sem levar saldo de 2026 para 2027.
3. Apurar de novo o mesmo imposto no mesmo mês duplicava a linha. Agora atualiza (exceto apuração já paga).
4. Notas de venda e compra lançadas depois da primeira apuração ficavam de fora. Mês aberto agora sempre relê as notas.
5. A apuração mostrava o resultado num alert(); agora mostra um quadro com a conta e destaca a linha. Badge "Pendente" estava ilegível. O atalho da conferência abre na competência apurada.

## Limites (dito com honestidade)

- A tela é conferência: o ERP não transmite nada. A apuração assistida é confirmada ou ajustada no portal da Receita (CBS) e do Comitê Gestor (IBS).
- O vídeo mostra o regime regular. Regimes específicos (como combustíveis) e o split payment, que ainda não começou, não aparecem nele.
