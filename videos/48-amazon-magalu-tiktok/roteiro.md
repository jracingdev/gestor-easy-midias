# Roteiro: Amazon, Magalu e TikTok Shop (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" e 10 motopeças de demonstração. As APIs da Amazon (SP-API), do Magalu (Open API) e do TikTok Shop foram simuladas localmente só para a gravação; as telas e as regras são as do sistema.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos. Só aparece o que existe no código.

| # | Cena | Narração | Tela |
|---|---|---|---|
| 01 | Abertura | Já vende no Mercado Livre e na Shopee? Com o Gestor Easy, a sua loja de motopeças também vende na Amazon, no Magalu e no TikTok Shop, com um estoque só e os pedidos caindo direto no sistema. | Painel da Amazon SP-API da Rota Sul Motopeças |
| 02 | Amazon: configuração | Começando pela Amazon. Em Configurações ficam o Seller ID e as credenciais da SP-API, o depósito da loja, o depósito FBA e o estoque de segurança. Testar conexão confirma o acesso à conta de vendedor. | Configurações: Seller ID, credenciais LWA, depósito da loja, depósito FBA, estoque de segurança; Testar conexão |
| 03 | Amazon: vincular por SKU | Em Produtos, Vincular por SKU confere quais itens do ERP já estão anunciados na Amazon com o mesmo SKU, e liga cada um ao ASIN do anúncio. | Produtos: Vincular por SKU liga 6 de 10 itens do ERP aos anúncios (ASIN) |
| 04 | Amazon: estoque e preço | Sincronizar Todos manda o estoque e o preço do ERP para os anúncios. O estoque enviado já desconta a margem de segurança. No óleo, que fica no FBA, só o preço é enviado. | Sincronizar Todos: 6 de 6 anúncios atualizados; óleo no FBA só com preço |
| 05 | Amazon: estoque FBA | No painel, Sincronizar FBA traz o saldo guardado nos centros da Amazon, sem mexer no estoque da loja. | Painel: Sincronizar FBA traz o saldo dos centros da Amazon |
| 06 | Amazon: pedidos | Em Pedidos, Importar Pedidos traz as vendas da Amazon. Cada pedido vira uma fatura no ERP e baixa o estoque pelo SKU. O pedido FBA fica fora da baixa, porque saiu do estoque da Amazon. | Pedidos: Importar Pedidos traz 4 vendas, cada uma com fatura no ERP; pedido FBA enviado pela Amazon |
| 07 | Magalu: conta conectada | Agora o Magalu. A conta é conectada pelo ID Magalu, com a autorização oficial, e você escolhe o depósito e o que sincronizar. Dá para ter mais de uma conta. | Configurações Magalu: autorização pelo ID Magalu, depósito, sincronizações e contas vinculadas |
| 08 | Magalu: produtos | Em Produtos, a sincronização traz o catálogo do Magalu, liga cada SKU ao produto do ERP e mostra o score de cada oferta. Os botões Estoque e Preços enviam o saldo e o preço atuais. | Produtos: sincronização com SKU, vínculo e score; botões Estoque e Preços |
| 09 | Magalu: pedidos | Os pedidos pagos entram como venda no ERP, já com a fatura e o cliente. Daqui você expede o pedido e baixa a etiqueta de envio. | Pedidos: 3 pedidos pagos com fatura; Expedir e Etiqueta |
| 10 | Magalu: atendimento | No Atendimento ficam as perguntas, o SAC e o chat dos compradores. Você responde pelo ERP, e a resposta vai direto para o Magalu. | Atendimento: perguntas, SAC e chat; resposta enviada pelo ERP |
| 11 | Magalu: financeiro | No Financeiro, cada pedido mostra o total, a taxa do Magalu e o valor líquido. | Financeiro: total, taxa do Magalu e líquido por pedido |
| 12 | TikTok Shop: produtos | Por último, o TikTok Shop. Com a loja autorizada, Sincronizar Produtos traz os anúncios e liga cada um ao produto do ERP pelo SKU. | Painel TikTok Shop: Sincronizar Produtos |
| 13 | TikTok Shop: publicar | Para anunciar um item novo, use Publicar: escolha o produto, a categoria da TikTok Shop, e confirme. Foto, preço e estoque saem do cadastro do ERP. | Publicar: Manopla Esportiva Par na categoria Acessórios › Manoplas |
| 14 | TikTok Shop: pedidos | Em Pedidos, Sincronizar Pedidos traz as vendas do TikTok. Criar Invoice transforma o pedido em venda e baixa o estoque, e o novo saldo segue para o TikTok. | Pedidos: Sincronizar Pedidos e Criar Invoice com o frete do comprador |
| 15 | TikTok Shop: envio | Na mesma linha, você marca o pedido como enviado e baixa a etiqueta. | Marcar como enviado e etiqueta |
| 16 | Fechamento | Amazon, Magalu e TikTok Shop no mesmo ERP do Mercado Livre e da Shopee. Gestor Easy: teste em erp.gestoreasy.com.br ou chame no WhatsApp. | Painel do TikTok Shop; encerramento com site e WhatsApp |
