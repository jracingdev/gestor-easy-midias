# Roteiro: Frete com Correios, Loggi e SSW (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Rio de Janeiro), cliente Rafael Albuquerque (Belo Horizonte), nota de compra 48215 da Distribuidora Paulista. As respostas das APIs dos Correios, da Loggi e da SSW foram simuladas na gravação.

Narração em voz neural (pt-BR-AntonioNeural +6%). Tela inteira o tempo todo; aproximação curta só em destaques pequenos. Não repete Rotas e MotoFollow (vídeo próprio).

| # | Cena | Narração | Tela |
|---|---|---|---|
| 01 | Abertura | Cliente de Belo Horizonte pediu um kit relação e quer saber quanto fica o frete? No Gestor Easy, você cota, gera a etiqueta e acompanha a entrega nos Correios, na Loggi e nas transportadoras da SSW. | Integração Correios: últimas etiquetas |
| 02 | Painel dos Correios | No painel dos Correios ficam o status da integração, o total de etiquetas e as últimas postagens, com atalhos para calcular o frete, criar etiqueta, rastrear e fechar a PLP. | Status, total de etiquetas, últimas etiquetas e Ações rápidas |
| 03 | Configuração | Em Configurações vão o usuário, o cartão de postagem, o contrato, o serviço padrão e os dados do remetente. Testar conexão confere o acesso à API dos Correios. | Configurações: credenciais da API, remetente e Testar conexão |
| 04 | Calcular frete | Na calculadora, o CEP de origem já vem da configuração. Digite o CEP do cliente, o peso de 1,4 kg e as medidas da caixa, e calcule. | Calculadora: CEP 30140-071, 1,4 kg, 30x20x12 cm |
| 05 | PAC ou SEDEX | Os Correios devolvem preço e prazo de cada serviço do contrato: PAC por R$ 30,44 em 7 dias úteis, SEDEX por R$ 43,12 em 2. Escolha o serviço e clique em Etiqueta. | Resultado com PAC e SEDEX do contrato, botão Etiqueta |
| 06 | Nova etiqueta | A etiqueta já abre com o serviço, o peso e as medidas. Vincule ao pedido 1, do Rafael, e o destinatário se preenche sozinho: nome, CPF, telefone e endereço. | Nova etiqueta preenchida; Pedido #1 · Rafael Albuquerque preenche o destinatário |
| 07 | Declaração de conteúdo | O pedido não tem nota fiscal, então o pacote segue com a declaração de conteúdo. Um clique e ela é emitida com os itens do pedido. Venda para empresa com inscrição estadual exige a NF-e. | Pedido sem NF-e: Emitir declaração de conteúdo (DCE emitida, Ver e PDF) |
| 08 | Etiqueta gerada | Gere a etiqueta. O código de rastreio volta na hora, e o valor do frete fica gravado no envio. | Lista de etiquetas com o código de rastreio e o valor do frete |
| 09 | PLP | Na pré-postagem, marque as etiquetas do dia e gere a PLP, a lista que acompanha os pacotes na agência. As etiquetas passam para Postada. | Pré-postagem: marcar a etiqueta, Gerar PLP, histórico de PLPs |
| 10 | Rastreio Correios | Para rastrear, abra Rastrear objeto e escolha o código. A linha do tempo mostra cada evento dos Correios, da postagem até a entrega em Belo Horizonte. | Rastrear objeto: linha do tempo até a entrega em Belo Horizonte |
| 11 | Custo do frete | Em Relatórios, o custo de frete por serviço: quantas etiquetas, o total e o custo médio de cada um, com exportação em CSV. | Relatório de custos por serviço com CSV |
| 12 | Cotação Loggi | Na Loggi, em Envios e cotação, informe o CEP, o peso e cote. Valor e prazo aparecem na hora, e Usar no envio leva tudo para o formulário. | Envios Loggi: cotação para 01310-100 e Usar no envio |
| 13 | Envio Loggi | Complete o destinatário e crie o envio. A lista mostra destino, frete, status e o código, que abre o rastreio da Loggi. | Criar envio (Juliana Prado) e Envios recentes com status e rastreio |
| 14 | Transportadora SSW | E a mercadoria que você comprou e vem por transportadora? A integração com a SSW acompanha a entrada. Na nota de compra, clique em Criar rastreamento. | Nota de compra 48215: Criar rastreamento |
| 15 | Rastreio da entrada | O sistema consulta a SSW pela chave da nota: status, previsão de entrega, volumes e peso do CT-e, e a linha do tempo por unidade da transportadora. | Rastreamento de entrada: resumo, dados da carga (CT-e) e timeline SSW |
| 16 | Link público | Compartilhar copia um link público, para o estoque acompanhar a chegada sem entrar no sistema. | Compartilhar e página pública de acompanhamento |
| 17 | Encerramento | Gestor Easy: frete cotado, etiqueta pronta e entrega acompanhada. Conheça em erp.gestoreasy.com.br. | Logo, site e WhatsApp |
