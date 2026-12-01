# Roteiro: Tarefas automáticas do WMS e o Bom dia da loja (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP (WMS e Telegram, com as correções feitas nesta leva) e dados fictícios: loja "Rota Sul Motopeças", armazém "CD Rota Sul", operadores Carlos Mendes e Bruna Lima. As mensagens do Telegram foram simuladas no ambiente de gravação (o celular na tela mostra o que o bot enviou de verdade pelo ERP); no ERP real elas vão pela API oficial do Telegram.

Narração em voz neural (pt-BR-AntonioNeural +6%). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Cena | Narração | Tela |
|---|---|---|---|
| 01 | Abertura | Prateleira de venda vazia enquanto a caixa está parada no fundo do estoque? E lote vencido esquecido no lugar de venda? No Gestor Easy, o armazém cria sozinho as tarefas para resolver isso. E de manhã, ainda te dá bom dia com a agenda do dia. | Painel do WMS, atalhos novos "Fila de tarefas" e "Mínimo e máximo do picking" |
| 02 | Mínimo e máximo | Tudo começa no painel do WMS, em Mínimo e máximo do picking. Picking é o endereço de onde a peça sai para a venda. Escolha o endereço e o produto, informe o mínimo e o máximo, e salve. | Cadastro PK-01-03 / filtro de ar FA-FAN / mínimo 6 / máximo 24 |
| 03 | Situação | A tabela mostra quanto tem agora em cada endereço de picking. Barra vermelha: ficou abaixo do mínimo e vai gerar ressuprimento. | Linha do filtro de ar e coluna Situação |
| 04 | Gerar | Na Fila de tarefas, o sistema confere tudo sozinho, de hora em hora. Se não quiser esperar, clique em Gerar tarefas automáticas agora. Os quadros contam as tarefas de cada tipo. | Fila de tarefas, botão Gerar, quadros por tipo (4 ressuprimentos, 2 vencidos) |
| 05 | Ressuprimento | No ressuprimento, o sistema escolhe na reserva o lote que vence primeiro e calcula quanto falta para completar o máximo. Se o picking zerou, a prioridade sobe para urgente. | Tarefa do óleo com lote L2607-A; pastilha urgente |
| 06 | Vencidos | Já o lote vencido que ainda está num endereço de venda vira uma tarefa de retirada para a área de avaria, que fica bloqueada para venda. | Lubrificante de corrente e fluido de freio vencidos indo para AVARIA |
| 07 | Operador | O supervisor escolhe quem vai fazer. A tarefa sai de Sem dono e vai para o quadro do operador. | Tarefa do óleo atribuída ao Carlos Mendes |
| 08 | Concluir | Feito o serviço, conclua. Confirme a quantidade levada: o estoque sai da reserva e entra no picking junto com o lote, e a movimentação fica registrada. | Janela de conclusão com resumo e quantidade |
| 09 | Planta 3D | Na planta do armazém, o cartão Tarefas na planta lista o que está aberto. E na vista em 3D, as setas mostram de onde sai e para onde vai cada peça. | Planta do CD Rota Sul, cartão de tarefas e setas no 3D |
| 10 | Ligar o Bom dia | Agora, o Bom dia. Em Integrações, Telegram, ligue a agenda de hoje e escolha a hora. Se quiser, ela vai também para o WhatsApp do dono. | Integrações > Telegram, Bom dia às 07:00 e WhatsApp do dono |
| 11 | Mensagem | Na hora marcada, ela chega no grupo da equipe: contas a receber e a pagar de hoje, pedidos do Mercado Livre e da Shopee para despachar, ordens de serviço prometidas, estoque no mínimo e as tarefas do armazém. E a qualquer hora, o comando barra hoje mostra a agenda atualizada. | Celular com o grupo "Equipe Rota Sul": mensagem do Bom dia e /hoje |
| 12 | Fechamento | Gestor Easy: o armazém se organiza sozinho, e o seu dia começa com tudo na mão. Acesse erp.gestoreasy.com.br. | Cartão final "O armazém se organiza e o dia começa em dia" |
