# Roteiro: Vender para outro estado (Gestor Easy)

**Duração:** 4min19 · pc e celular 1080x1080, vertical 1080x1920

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS, Lucro Presumido), clientes Ana Souza (Niterói/RJ, Mercado Livre), Carlos Menezes (Salvador/BA, loja virtual), Juliana Prado (Belo Horizonte/MG) e Litoral Motopeças (ES, com inscrição estadual). Produtos: capacete Kronna Sprint, intercomunicador BT-S2 (importado, origem 2) e jaqueta Cordura.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | Vender para outro estado, pelo site ou pelo marketplace, muda o ICMS da nota. No Gestor Easy, a nota sai com a alíquota interestadual certa, o DIFAL calculado item a item e a GNRE pronta para pagar. Veja como funciona, e o erro mais comum. | Fiscal 2026 > lista de NF-e: notas 1052 (RJ), 1053 (BA) e 1054 (MG) destacadas |
| 02 | Três perguntas decidem tudo: quem compra, uma empresa com inscrição estadual ou um consumidor final; de onde vem a mercadoria, nacional ou importada; e o regime da sua loja. Aqui, a Rota Sul, de Porto Alegre, é do Lucro Presumido. | Lista: Litoral Motopeças (ES, com IE) e Ana Souza (RJ, CPF) > abre a NF-e 1052: card Detalhes da Nota |
| 03 | Esta venda foi pelo Mercado Livre, para a Ana, de Niterói, com CPF. É consumidor final sem inscrição estadual, por isso a nota sai com CFOP 6108: venda a não contribuinte. | NF-e 1052: Pedido Mercado Livre, Destinatário (CPF, sem IE) e coluna CFOP 6108 do quadro "Venda para outro estado" |
| 04 | A alíquota interestadual só tem três valores. Doze por cento é a regra, como do Rio Grande do Sul para o Rio de Janeiro. Sete por cento quando a mercadoria sai do Sul ou do Sudeste, menos o Espírito Santo, para o Norte, o Nordeste, o Centro-Oeste ou o Espírito Santo. E quatro por cento para mercadoria importada, como este intercomunicador. | Quadro Venda para outro estado RS → RJ: coluna Interest. (capacete 12%, intercomunicador origem 2 a 4%) |
| 05 | O DIFAL é a diferença entre a alíquota interna do estado de destino e a interestadual. O Rio cobra vinte por cento: no capacete, vinte menos doze dá oito; no intercomunicador, vinte menos quatro dá dezesseis. E o Rio ainda cobra dois por cento de FCP, o Fundo de Combate à Pobreza. | Colunas Interna UF (20%), DIFAL e FCP (2%) item a item |
| 06 | Nesta nota, são cento e dois reais e trinta e seis centavos de DIFAL, mais dezessete e oitenta de FCP, tudo para o Rio de Janeiro. Quem recolhe é a sua loja, e os valores já vão no XML da nota, no grupo de partilha do ICMS. | Rodapé "Total a recolher para RJ": DIFAL R$ 102,36 e FCP R$ 17,80; texto sobre o grupo de partilha no XML |
| 07 | Com a nota autorizada, clique em Gerar GNRE. O DIFAL e o FCP saem em guias separadas, cada uma com o seu código de receita: 100102 e 100129. | Botão Gerar GNRE > Fiscal > GNRE: "2 guias da NF-e 1052 prontas", linhas GNRE DIFAL (100102) e GNRE FCP (100129) |
| 08 | O vencimento é o dia da saída. Sem inscrição estadual no Rio, a guia é paga antes de a mercadoria sair, e o comprovante acompanha a nota. Se você vende muito para um estado, pode pedir lá a inscrição de substituto e pagar uma vez por mês, até o dia quinze. | Coluna Venc. 02/12/2026 e card "Como funciona" (pagamento antes da saída; IE de substituto até o dia 15) |
| 09 | O pagamento é feito no portal da GNRE. O Gestor Easy calcula, registra e guarda o controle de cada guia, com a nota de origem e o cliente. | Aviso do topo: o sistema calcula e registra, o pagamento é no portal da GNRE; coluna Guia com a nota e o cliente |
| 10 | Agora, uma venda da loja virtual para Salvador. Do Sul para o Nordeste, a interestadual cai para sete por cento, e a Bahia cobra vinte e meio. O DIFAL desta nota fica em treze e meio por cento. | NF-e 1053 (loja virtual, Salvador): RS → BA 7%, interna 20,5%, DIFAL 13,5%, sem FCP |
| 11 | E quando quem compra é outra loja, com inscrição estadual, para revender? A nota sai com CFOP 6102 e sem DIFAL. Se a compra for para uso ou consumo, quem apura a diferença é o próprio comprador. | NF-e 1051 (Litoral Motopeças, ES, com IE): CFOP 6102, sem DIFAL; texto sobre uso e consumo |
| 12 | Agora, o erro mais comum de quem vende pelo site: emitir como se fosse venda de balcão. Esta nota para Belo Horizonte saiu com CFOP 5102, de operação interna. Na prévia, o Gestor Easy barra a nota antes da SEFAZ rejeitar. | NF-e 1054 (Juliana Prado, BH, CPF) com CFOP 5102 > Pré-visualizar > Bloqueios (1): CFOP interno para outro estado |
| 13 | E já sugere o CFOP certo para o cliente: consumidor final sem inscrição estadual, 6108. Um clique e o CFOP está corrigido. Depois, a prévia ainda avisa o que falta: a alíquota de dezessete por cento é de venda interna; para Minas, é doze. | Card "CFOP sugerido para esta nota" (6108) > Aplicar nesta nota > prévia com os avisos que faltam (alíquota 17% interna; para MG é 12%) |
| 14 | E a loja do Simples Nacional? O Supremo decidiu, na ADI 5464, que o Simples não paga DIFAL na venda para consumidor final de outro estado. A nota sai sem o grupo de partilha e sem GNRE, e a tela explica o motivo. | Loja no Simples Nacional (CRT 1): NF-e 1052 mostra só a explicação da ADI 5464, sem tabela de DIFAL nem botão de GNRE |
| 15 | Atenção: isso vale para a venda. Na compra de outro estado para revender, o seu estado pode cobrar a diferença de alíquota na entrada, mesmo no Simples. Confira sempre com o seu contador. | Mesmo quadro: texto do Simples; lembrete do diferencial de alíquota na entrada |
| 16 | Vender para outro estado no Gestor Easy: alíquota certa, DIFAL calculado, guias prontas e o erro barrado antes da SEFAZ. Conheça em erp.gestoreasy.com.br. | Fiscal > GNRE: card Como funciona e as guias registradas; encerramento com o site |

## Correções feitas no sistema para o vídeo

1. GNRE do DIFAL: a guia somava DIFAL e FCP numa só. Agora saem duas guias, com os códigos de receita próprios (100102 DIFAL e 100129 FCP), vencimento na data de saída, destinatário e nota de origem; gerar de novo não duplica.
2. GNRE: a tela pedia o "ID da NF-e" (número interno do banco). Agora lista as notas autorizadas com DIFAL ou FCP para escolher; explica por que não gera (nota não autorizada, venda no estado, sem DIFAL, loja do Simples).
3. NF-e: novo quadro "Venda para outro estado" na nota, com alíquota interestadual, interna, DIFAL e FCP item a item, total por UF e o botão Gerar GNRE. Na loja do Simples, explica a ADI 5464.
4. Pré-checagem da NF-e: CFOP 5102 numa venda para consumidor final de outro estado sugeria 6102 (venda a contribuinte). Agora sugere 6108; e 6102/6101 para CPF sem IE gera aviso com 6108/6107, aplicável pelo botão "Aplicar nesta nota".
5. PDF da GNRE: mostra o nome da receita e a nota de origem (número e chave), e não usa mais a chave da nota como número da guia.

## Limites que continuam (dito com honestidade)

- O DIFAL é calculado por base única (valor × diferença de alíquotas). Estados que exigem base dupla na venda a consumidor final precisam de conferência com o contador.
- A transmissão da GNRE ao portal ainda não é automática: o sistema calcula, registra e gera o PDF de controle; o pagamento é feito no portal da GNRE.
- Alíquotas internas e FCP vêm da tabela do sistema (config icms_difal); confira mudanças de alíquota do estado de destino.
