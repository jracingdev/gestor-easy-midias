# Roteiro: O DAS do mês sem surpresa (Gestor Easy)

**Duração:** 2min57 · pc e celular 1080x1080, vertical 1080x1920

Vídeo narrado, gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS), Simples Nacional, Anexo I (comércio). Competência novembro/2026: receita de R$ 112.400,00 em notas autorizadas (pneu, bateria, kit relação e capacete) e 12 meses anteriores na Apuração de Impostos somando R$ 1.140.000,00.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | Todo mês, a loja do Simples Nacional declara o PGDAS-D e paga o DAS. No Gestor Easy, o resumo do mês mostra o valor antes de você entrar no portal: receita, RBT12, anexo, alíquota efetiva e as receitas que não pagam imposto duas vezes. | Gestor Contador › Fiscal › PGDAS / DAS (resumo), novembro/2026: cartões do resumo e quadro de receitas segregadas |
| 02 | Esta é a Rota Sul Motopeças, do Simples, no Anexo I, o do comércio. Vamos conferir novembro. A receita do mês vem das notas autorizadas: 112 mil e 400 reais. | Faixa da loja (CNPJ 41.725.396/0001-11), campos Mês/Ano e cartão Receita bruta do mês (R$ 112.400,00, NF-e autorizadas desta loja) |
| 03 | O RBT12 é a receita bruta dos doze meses anteriores ao mês que você declara. Novembro não entra na conta: vai de novembro do ano passado até outubro. Aqui, 1 milhão e 140 mil reais, com os doze meses lançados no sistema. | Cartão RBT12 (12 meses anteriores): R$ 1.140.000,00, "12 de 12 meses no ERP" |
| 04 | Pelo RBT12, a loja está na quarta faixa do Anexo I: alíquota nominal de 10,7%, com 22.500 reais a deduzir. A alíquota efetiva é o RBT12 vezes a nominal, menos a parcela a deduzir, dividido pelo RBT12. Dá 8,73%. | Cartão Anexo / alíquota efetiva (I · 8,73%, 4ª faixa, nominal 10,70%) e linhas Faixa do anexo e Alíquota efetiva SN com a fórmula |
| 05 | O DAS do mês é a receita do mês vezes a alíquota efetiva. Não é o RBT12 dividido por doze: num mês forte como novembro, essa conta errada deixaria o DAS abaixo do devido, e a diferença vira multa e juros depois. | Linhas Receita bruta do mês e Alíquota efetiva; cartão DAS a declarar |
| 06 | Agora, o ponto que mais faz loja de motopeças pagar a mais. Pneu, câmara, bateria, vela e lâmpada têm PIS e COFINS monofásico: o fabricante já recolheu. E o que você vende com ICMS-ST já teve o ICMS pago antes. No PGDAS-D, essas receitas são segregadas, e o DAS deixa de cobrar essas fatias. | Quadro Receitas segregadas: revenda monofásica R$ 48.000,00 (− R$ 649,24) e com ICMS-ST R$ 61.000,00 (− R$ 1.783,22) |
| 07 | Nesta loja, a segregação tira 2.432 reais do DAS. O DAS de novembro fica em 7.375 reais e 92 centavos, e vence em 21 de dezembro: o dia 20 cai num domingo, então passa para o dia útil seguinte. | Linha DAS sem segregar → segregado (R$ 9.808,38 → R$ 7.375,92) e "Vence em 21/12/2026" |
| 08 | Antes de declarar, o checklist: CNPJ da loja, receita do mês, RBT12 com os doze meses e as receitas segregadas. O que só você faz, entrar no portal, declarar e pagar, fica na lista para não esquecer. | Checklist antes de declarar: itens conferidos e os que ficam para o portal |
| 09 | Em Valores para digitar no PGDAS-D estão os números, campo a campo. Se quem declara é o seu contador, exporte em CSV ou JSON e mande para ele. | Valores para digitar no PGDAS-D e botões CSV / JSON |
| 10 | O DAS oficial, com código de barras ou Pix, sai só no Portal do Simples Nacional. O Gestor Easy prepara e confere; a declaração e o pagamento são feitos lá, até o vencimento. | Aviso: DAS pagável só no Portal do Simples Nacional; roteiro Como preencher no portal |
| 11 | O DAS do mês sem surpresa: receita, RBT12, alíquota efetiva e segregação conferidos antes do portal. Conheça em erp.gestoreasy.com.br. | Resumo e quadro de segregação; encerramento com o site |

## Conferência fiscal (fontes)

- RBT12 = receita bruta acumulada nos 12 meses anteriores ao do período de apuração (LC 123/2006, art. 18, § 1º); no início de atividade, proporcionalização (§ 2º).
- Alíquota efetiva = (RBT12 × alíquota nominal − parcela a deduzir) ÷ RBT12; Anexo I, 4ª faixa (de 720 mil a 1,8 milhão): 10,70% e R$ 22.500,00.
- DAS vence no dia 20 do mês seguinte; sem expediente, passa ao 1º dia útil seguinte (Resolução CGSN 140/2018, art. 40). 20/12/2026 é domingo: vence 21/12/2026.
- Segregação no PGDAS-D: revenda com PIS/COFINS monofásico (Lei 10.485/2002, Anexo I e art. 5º para pneus e câmaras) sem a fatia de PIS/COFINS; revenda com ICMS-ST já recolhido (substituído) sem a fatia de ICMS. Repartição do Anexo I, faixa 4: PIS 2,76%, COFINS 12,74%, ICMS 33,5%.

## Correções feitas no sistema para o vídeo

1. RBT12 incluía o próprio mês declarado; agora soma os 12 meses anteriores. Sem histórico no ERP, estima mês × 12 e avisa no cartão e no checklist.
2. O DAS do mês era (RBT12 × alíquota efetiva) ÷ 12. Agora é receita do mês × alíquota efetiva. No exemplo, a conta antiga dava R$ 8.290,00 e a certa é R$ 9.808,38 antes da segregação.
3. O resumo não segregava nada. Agora, no Anexo I, tira as fatias de PIS/COFINS (monofásico) e de ICMS (ICMS-ST), como a Apuração de Impostos já fazia: R$ 7.375,92 no exemplo.
4. Novos na tela: vencimento, faixa e alíquota nominal, quadro de receitas segregadas e o checklist (já existia no sistema, mas não aparecia).
5. Até 2026 não aparecem mais linhas de IBS/CBS (o Simples só tem IBS/CBS a partir de 2027) e o texto do DAS unificado lista os tributos certos; CNPJ formatado; roteiro do portal sem numeração dupla.

## Limites (dito com honestidade)

- O ERP não transmite o PGDAS-D nem emite o DAS pagável: prepara e confere; declaração e pagamento são no Portal do Simples Nacional.
- O vencimento considera fim de semana, mas não feriados.
- A segregação automática vale para o Anexo I e depende do NCM, do CST de PIS e do CSOSN 500/CST 60 nas notas.
- O RBT12 vem da Apuração de Impostos da empresa (não separado por loja).
