# Roteiro: Revisão fiscal dos produtos (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS, Simples Nacional), cliente Marcos Vieira, fornecedores Trilhax e Kronna (notas de entrada fictícias), óleo Lubrivolt. O fio do vídeo é a nota que voltaria por cadastro fiscal incompleto e a revisão que corrige em lote.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | A venda está feita, mas a nota não sai. Quase sempre o problema está no cadastro do produto: falta o NCM, o CFOP, o CSOSN, o CEST ou o código ANP. Neste vídeo, a revisão fiscal dos produtos do Gestor Easy. | Fatura do Marcos Vieira > Emitir NF-e: tela "Pendências para emitir NF-e" (nada foi enviado à SEFAZ) |
| 02 | Esta fatura tem uma coroa e um óleo. Antes de enviar a NF-e para a SEFAZ, o sistema confere cada item. A coroa está sem CFOP de saída. O óleo, vendido com CFOP de lubrificante, está sem o código ANP. Do jeito que está, a nota voltaria rejeitada. | Pendências: coroa sem CFOP de saída; óleo Lubrivolt (CFOP 5656) sem código ANP |
| 03 | Cada pendência tem o atalho Revisar dados fiscais. Mas não espere a venda travar: na lista de produtos, o aviso mostra quantos itens ainda não podem sair em nota. | Botão "Revisar dados fiscais"; lista de produtos com o aviso "11 produtos com dados fiscais incompletos — revisar" |
| 04 | Um clique abre a revisão fiscal. Ela lista só os produtos que a emissão barraria: aqui, onze. Para cada um, o que falta e a sugestão de valor. Nada é gravado sem a sua confirmação, e campo já preenchido não é trocado. | Produtos > Revisão fiscal: 11 produtos, o que falta e a sugestão de cada campo |
| 05 | Cada sugestão mostra de onde veio e a confiança: do XML da nota de compra, do que a loja aprendeu com notas do mesmo fornecedor, ou de um produto igual já vendido. Os filtros separam por NCM, por campo vazio, como o ANP, e por confiança. | Origem e confiança da sugestão (do XML, aprendido com notas deste fornecedor, igual ao produto já vendido); filtros Busca, NCM, Campo vazio (ANP) e Confiança |
| 06 | Com muitos produtos, corrija pelo NCM. A aba Por NCM agrupa as pendências: sete peças de moto no mesmo código, dois capacetes e o óleo. | Aba Por NCM: 87141000 (7 produtos), 65061000 (2 capacetes), 27101932 (óleo) |
| 07 | Abra o grupo. Cada produto mostra o que será gravado. O protetor de cárter não tem nota de entrada, então fica para conferir à parte: desmarque. Com os campos em branco, vale a sugestão de cada produto; preenchidos, o mesmo valor vai para todos os marcados. | Grupo NCM 87141000: protetor de cárter (sem nota de entrada) desmarcado; campos CFOP, CST/CSOSN, CEST e Origem em branco |
| 08 | Confirme. Seis produtos corrigidos de uma vez, só nos campos que estavam vazios. | "NCM confirmado em 18 campo(s) de 6 produto(s)" |
| 09 | Na lista por produto, sobraram cinco. Marque os que têm sugestão segura, clique em Aplicar em lote, confira o resumo e grave. Os dois capacetes estão resolvidos. | Por produto: Marcar todos desta página > Aplicar em lote > resumo > Gravar este lote (2 capacetes) |
| 10 | Gravou algo errado? Cada lote pode ser desfeito: volta a ficar vazio só o campo que a revisão preencheu e que ninguém mudou depois. | Card "Desfazer um lote" (tela e por NCM) |
| 11 | O protetor tem sugestão de confiança média. Confira e confirme só este item, ou use Editar para informar outro valor. | Protetor de cárter: sugestão de confiança média > Confirmar item |
| 12 | O retrovisor está sem NCM. Abrir cadastro já leva à aba Tributação, no campo que falta. Informe o NCM e escolha o grupo tributário de revenda, que traz o CSOSN e o CFOP de saída. Salve. | Retrovisor sem NCM > Abrir cadastro (aba Tributação): NCM 70091000 e grupo tributário "Revenda de peças — Simples Nacional" > Salvar |
| 13 | Falta o óleo. Filtre pelo campo ANP e abra o cadastro. O código ANP e a descrição oficial estão na nota de compra do fornecedor; quando o XML de entrada é importado, o sistema preenche sozinho. Salve. | Filtro Campo vazio = ANP > óleo > Abrir cadastro: Código ANP fiscal e Descrição oficial ANP (copiados da NF-e de compra) > Salvar |
| 14 | Para conferir CEST, alíquotas e MVA, consulte as tabelas NCM para CEST e Regras por UF. Elas são mantidas pela plataforma e valem para todas as lojas. | Produtos > NCM → CEST e Regras por UF (tabelas globais, só consulta) |
| 15 | De volta à revisão: nenhum produto com dados fiscais incompletos. | Revisão fiscal: "Nenhum produto desta loja está com os dados fiscais incompletos para emitir" |
| 16 | E a nota da coroa e do óleo agora abre preenchida, pronta para conferir e transmitir. Gestor Easy: cadastro fiscal em dia, nota que não volta. Conheça em erp.gestoreasy.com.br. | Emitir NF-e da mesma fatura: abre o formulário preenchido |

## Correções feitas durante o ensaio

1. A contagem "produtos com dados fiscais incompletos" (aviso da lista de produtos, revisão e aba Por NCM) contava todo produto sem CEST ou sem código ANP, mesmo os que não precisam deles. Agora conta só o que a emissão barra de fato (CEST só com ST, ANP só com CFOP de combustível/lubrificante, CFOP/CST resolvidos pelo grupo tributário).
2. A contagem ficava até 2 minutos desatualizada depois de aplicar um lote ou salvar o produto. Agora atualiza na hora.
3. A conferência "Pendências para emitir NF-e" deixava passar óleo com CFOP 5656 sem código ANP (e saída com ST sem CEST); a nota só falhava na transmissão. Agora aparece como pendência, com o botão "Revisar dados fiscais".
4. "Abrir cadastro" na revisão abria o produto na aba Cadastro; agora abre na aba Tributação, no campo que falta.
5. O lote gravado pela aba Por NCM aparecia como "comando" no Desfazer; agora aparece "por NCM".
6. Sugestões vazias de campos que o produto não precisa (CEST sem ST, grupo tributário) não poluem mais o cartão do produto.
