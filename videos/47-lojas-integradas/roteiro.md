# Roteiro: Lojas integradas: Tray, WooCommerce e Nuvemshop (Gestor Easy)

Vídeo narrado de 3min37 (pc e celular 1080x1080, vertical 1080x1920), gravado nas telas reais do ERP com as lojas simuladas e dados fictícios da "Rota Sul Motopeças" (lojas rotasulmotopecas.com.br). Nenhuma API real foi chamada. Não repete a wBuy (vídeo 37).

Narração em voz neural (pt-BR-AntonioNeural +6%), com Tray = "Trêi", WooCommerce = "Wu Comérce", Nuvemshop = "Nuvem Xópi", WordPress = "Uórd Préss". Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Cena | Narração |
|---|---|---|
| 01 | Abertura | Vende pela sua loja virtual? Veja como o Gestor Easy recebe os pedidos da Tray, do WooCommerce e da Nuvemshop, e devolve o estoque para o site, tudo conferido pelo SKU. |
| 02 | Menu Integrações | As três ficam no menu Integrações. Começando pela Tray. |
| 03 | Tray: conectar | Na aba Configuração, informe a URL da API e as chaves do aplicativo autorizado no painel da Tray, e cole o código de autorização. |
| 04 | Tray: o que sincroniza | Ao lado, o que sincronizar: importar pedidos a cada trinta minutos, gerar fatura quando o pedido for pago, enviar a NF-e e o rastreio, e enviar o estoque. O preço só vai se você ligar. |
| 05 | Tray: importar catálogo | Salve. A loja aparece autorizada. Na aba Produtos e estoque, clique em Importar catálogo. |
| 06 | Tray: catálogo ligado pelo SKU | Cada produto da Tray fica ligado ao do ERP com o mesmo SKU, que na Tray é o campo Referência. A capa de banco não tem cadastro no ERP, e o chaveiro está sem referência: os dois ficam de fora. |
| 07 | Tray: enviar estoque | Enviar estoque e preços atualiza só os produtos ligados, com o saldo do ERP menos o estoque de segurança. |
| 08 | Tray: importar pedidos | Agora, Importar pedidos. Pedido pago vira fatura no ERP, com o cliente cadastrado, o frete e a baixa do estoque. O pedido aguardando pagamento espera. |
| 09 | Tray: fatura com frete | Na fatura, os itens pelo SKU e o total com o frete. Quando a NF-e for autorizada, a chave da nota, e o rastreio quando houver, voltam para a Tray. |
| 10 | WooCommerce: conectar | Agora o WooCommerce. Em Configuração, informe a URL da loja e as duas chaves geradas no WordPress, em WooCommerce, Configurações, Avançado, REST API. |
| 11 | WooCommerce: testar e ativar | Testar conexão confirma a loja e a versão do WooCommerce. Ative a integração e salve. |
| 12 | WooCommerce: mapear produto | Em Produtos, Mapear liga o produto do ERP à loja: cria o produto no WooCommerce, ou vincula a um que já existe. |
| 13 | WooCommerce: sincronizar pedidos | Em Pedidos, Sincronizar Pedidos traz cada pedido com o status da loja, o cliente, os itens e o endereço de entrega. |
| 14 | WooCommerce: importar e Ver Venda | Importar gera a venda no ERP, com cliente, itens, frete e baixa do estoque. Ver Venda abre a fatura. |
| 15 | Nuvemshop: conectar | Por fim, a Nuvemshop. A Redirect URL vai no aplicativo do painel Partners; informe o ID e o segredo e clique em Conectar com a Nuvemshop. Se já tem um token, é só colar com o Store ID. |
| 16 | Nuvemshop: ativar e testar | Escolha o que sincronizar: pedidos, importação automática e envio do estoque. Salve e teste a conexão. |
| 17 | Nuvemshop: importar pedido | Sincronizar pedidos traz os pedidos da loja. Importar transforma cada um em pedido no ERP, com os itens conferidos pelo SKU, o cliente, o endereço e o frete. |
| 18 | Nuvemshop: SKU sem produto | Se um SKU não existe no ERP, o pedido não entra pela metade: fica com erro, dizendo qual SKU cadastrar. |
| 19 | Nuvemshop: pedido no ERP | Ver no ERP abre o pedido importado, já com o status de pago, pronto para gerar a fatura. |
| 20 | Nuvemshop: catálogo e estoque | Em Catálogo e estoque, Importar catálogo liga cada variante pelo SKU, e Enviar estoque manda o saldo do ERP para a loja. |
| 21 | Nuvemshop: atividade | E a aba Atividade registra cada sincronização, importação e erro. |
| 22 | Encerramento | Tray, WooCommerce e Nuvemshop: as vendas do site no mesmo estoque do balcão. Gestor Easy. erp.gestoreasy.com.br. |
