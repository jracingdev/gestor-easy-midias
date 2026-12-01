# Roteiro: Etiquetas RFID/NFC no endereço e Antifraude QR (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), cerca de 3min05, gravado nas telas reais do WMS do ERP (com as correções desta leva) e dados fictícios: loja "Rota Sul Motopeças", armazém "CD Loja Matriz". A parte do app (Conferir endereço por NFC) aparece no protótipo aprovado que deu origem à tela real do app, porque o Android não roda no ambiente de gravação.

Narração em voz neural (pt-BR-AntonioNeural +6%). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Cena | Narração | Tela |
|---|---|---|---|
| 01 | Abertura | Peça guardada no endereço errado, saldo que não bate e capacete com selo do Inmetro falsificado. No Gestor Easy, o WMS ataca esses três problemas com etiquetas NFC no endereço e com o Antifraude QR. | Painel do WMS, ações rápidas |
| 02 | Vincular a etiqueta NFC | Em WMS, Etiquetas RFID e NFC, você vincula a etiqueta colada na prateleira ao endereço: tipo NFC, o código da etiqueta e o endereço. O produto fica em branco, porque a etiqueta é do endereço, não da peça. | WMS > Etiquetas RFID e NFC: tipo NFC, EPC/UID 04A2C9FE, endereço A-01-01-1, produto em branco |
| 03 | Etiquetas da loja | Gravada, ela entra na lista. A etiqueta UHF, para leitor RFID próprio, também é cadastrada aqui, até por pallet. | Lista "Últimas etiquetas" com a nova NFC e a etiqueta UHF do pallet PLT-0042 |
| 04 | Conferir endereço no app | No celular, o app do Gestor Easy tem Conferir endereço. O conferente encosta o celular na etiqueta, e o endereço abre com o que o sistema espera encontrar ali. | App (tela Conferir endereço): endereço A-01-01-1 aberto pela etiqueta, itens previstos |
| 05 | Bipar e comparar | Depois é só bipar o código de barras de cada peça da prateleira e finalizar. O app compara com o saldo: confere, falta, sobra ou fora do lugar. E nada é ajustado no estoque: divergência se corrige pelo inventário. | App: pastilha falta 1, cabo confere, filtro fora do lugar (cadastrado em A-01-01-2), acurácia 33% |
| 06 | Conferências no ERP | No ERP, cada conferência fica registrada por endereço, com a acurácia. Clique em Itens e veja o que faltou e qual peça estava fora do lugar, com o endereço certo dela. | Conferências por endereço com acurácia; Itens abre o que faltou e a peça fora do lugar |
| 07 | Mapa de calor: acurácia | Na planta do armazém, as conferências viram mapa de calor. Em Acurácia, cada endereço vai do verde ao vermelho pela última conferência. Cinza é endereço que nunca foi conferido. | Planta do armazém, modo Acurácia (verde ao vermelho, cinza nunca conferido) |
| 08 | Sem conferência, movimento, fora do lugar | Sem conferência mostra há quantos dias ninguém confere o endereço. Movimento conta as conferências dos últimos noventa dias. E Fora do lugar acende onde apareceu peça de outro endereço. | Modos Sem conferência, Movimento (90 dias) e Fora do lugar |
| 09 | Antifraude QR | Agora, o Antifraude QR. Ele rastreia peça por peça: unidades em estoque, conferidas no Inmetro, fraudes, suspeitas e peças sem nota de entrada. | WMS > Antifraude QR: indicadores e leituras por dia |
| 10 | Selo digital do Inmetro | Desde primeiro de julho de 2026, capacete, extintor e cilindro de GNV só podem ser vendidos com o selo digital do Inmetro. E o QR do selo tem que abrir um site do governo, ponto gov ponto br. | Aviso da Portaria do Inmetro e selos .gov.br conferidos |
| 11 | Selo falso no recebimento | No recebimento, bipe o QR do selo do capacete. Este link imita o Inmetro, mas não é do governo: a peça entra como suspeita, com o motivo. | Leitor QR no recebimento: selo de site falso, resultado suspeito com o motivo |
| 12 | QR repetido | E se um QR que já existe aparecer de novo na entrada, pode ser selo copiado. A unidade fica suspeita até alguém conferir. | QR repetido na entrada marcado como suspeito |
| 13 | Ficha da unidade | Na ficha da unidade fica o histórico de cada leitura. Conferiu a peça e era só uma bipagem dupla? Libere dizendo o que foi conferido. Se não bater, bloqueie: ela não pode ser separada nem vendida. | Ficha da unidade: histórico, Liberar com observação e Bloquear |
| 14 | Etiquetas QR da loja | Peça sem QR de fábrica? Gere etiquetas QR da loja por produto e endereço, e imprima na térmica. | Etiquetas QR da loja (formato térmica 50x30) |
| 15 | Fechamento | Gestor Easy: estoque conferido no endereço e peça original rastreada. Acesse erp.gestoreasy.com.br. | Painel Antifraude QR e cartão final |
