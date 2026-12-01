# Roteiro da narração: Conciliação de anúncios do Mercado Livre

Texto da narração (edge-tts pt-BR-AntonioNeural, +6%), na ordem das cenas. No texto enviado à voz: SKU = "ésse cá ú", ERP = "é érre pê", NCM = "ene cê ême", Shopee = "Xópi", Gestor Easy = "Gestor Ízi"; aqui ficam na grafia normal.

Gravado no ERP real (tela /integracoes/marketplaces/conciliacao?mk=ml) com a loja fictícia Rota Sul Motopeças, anúncios e produtos fictícios. A API do Mercado Livre foi simulada: nenhum anúncio real foi alterado.

Versão 2 (01/12/2026): inclui kits (produto do tipo Kit, composição, saldo pela peça que acaba primeiro, baixa peça por peça, SKU "peça + peça" e pendências de composição) e o vínculo automático por SKU igual na importação do pedido.

Complementa o vídeo 15 (Mercado Livre). A mesma tela atende a Shopee (aba Shopee), mostrada só de passagem.

**n01.** No Mercado Livre, o que você vende é o anúncio. No Gestor Easy, o que você controla é o produto: estoque, custo, NCM e tributação. Se o anúncio não aponta para o produto certo, o estoque enviado, a baixa do pedido e a nota fiscal saem errados.

**n02.** Na página de produtos do Mercado Livre, clique em Conciliar anúncios. A mesma tela também fica em Integrações, Marketplaces.

**n03.** Cada canal tem a sua aba: a Shopee usa a mesma tela, do mesmo jeito. Aqui é o Mercado Livre. O filtro começa em A conciliar, com sete anúncios. Dá para ver os já vinculados ou buscar por título, código ou SKU.

**n04.** Este anúncio de pastilha está sem produto do ERP. O sistema compara o SKU e o código de barras e sugere até cinco produtos, cada um com uma nota e o motivo. Código de barras igual vale cem por cento, e a sugestão já vem marcada.

**n05.** Clique em Confirmar vínculo. O aviso lembra que o estoque enviado ao Mercado Livre passa a sair deste produto. Com Gravar o SKU do ERP no anúncio marcado, o SKU do cadastro também vai para o anúncio.

**n06.** Este outro está ligado a um cadastro provisório, criado na importação de um pedido, mas o SKU é igual ao do produto certo. O óleo também. Marque os dois e use Confirmar selecionados.

**n07.** Aqui o SKU bate, mas o anúncio é um kit com duas unidades e o produto é unitário. A nota cai para sessenta e aparece o aviso para conferir antes de ligar.

**k01.** O melhor caminho para esse anúncio é um produto do tipo Kit no ERP. Como ele já existe, aparece em Nome parecido: Kit 2 pastilhas, com noventa e um por cento. Marque e confirme: cada venda baixa duas pastilhas.

**n08.** Quando só o nome se parece, a nota sobe conforme as palavras em comum. A tela também avisa quando o produto está sem NCM no cadastro. Confirme se for o produto certo.

**n09.** Nenhuma sugestão serviu? Busque o produto no próprio anúncio, pelo nome, SKU, código de barras ou número do cadastro, escolha e confirme.

**n10.** Anúncio com variações mostra cada opção abaixo do título. Quando o SKU da opção é igual ao da variação da grade, aparece SKU exato. Conciliar por SKU exato liga todas de uma vez, cada tamanho na sua variação.

**n11.** Em Já vinculados, cada anúncio mostra o envio do SKU: na fila, e logo depois, gravado no anúncio. Só o SKU muda: preço, estoque, título e fotos continuam iguais.

**n12.** Ligou errado? Desfazer último vínculo volta o produto anterior e restaura o SKU antigo no anúncio. Tudo fica registrado.

**n13.** Daqui para frente, quando o SKU ou o código de barras é exatamente o de um único produto, a sincronização e a importação de pedidos ligam o anúncio sozinhas. Variação, kit e nome parecido ficam sempre para você confirmar.

**k02.** E quando o anúncio é um kit de peças com SKUs diferentes? Em Produtos e Serviços, o tipo Kits e Combos não tem estoque próprio. O kit revisão leva óleo, filtro e vela, cada um com o seu saldo: óleo dez, filtro seis, vela três.

**k03.** Na aba Composição do Kit ficam as peças e quantas vão em cada kit. O sistema calcula quantos kits dá para montar, e vale a peça que acaba primeiro: com três velas, são três kits, mesmo com dez óleos.

**k04.** É esse número que vai para o anúncio. No Mercado Livre, o kit está com dez. Clique em Atualizar estoque: o anúncio passa para três. Se a conta tiver estoque de segurança, ou houver pedido ainda não faturado, isso também é descontado.

**k05.** Chegou um pedido com dois kits revisão e um retrovisor. O retrovisor ainda não tinha vínculo, mas o SKU é igual ao do cadastro. Ao importar, o anúncio é ligado sozinho ao produto do ERP.

**k06.** Na fatura, o kit vira uma linha por peça: dois óleos, dois filtros e duas velas. O valor do kit é dividido na proporção do preço de cada peça no ERP, sem mudar o total da venda, e o estoque baixa peça por peça.

**k07.** Depois da venda: óleo oito, filtro quatro, vela uma. Como a vela acaba primeiro, o kit cai para um. O Mercado Livre recebe sozinho o kit com um e o óleo com oito: cada movimento de uma peça atualiza o anúncio dela e o dos kits que a usam.

**k08.** O SKU do anúncio também pode montar o kit, no formato peça mais peça. Se alguma peça não existe, ou o SKU aponta para mais de um produto, o pedido entra na fatura sem baixar peça errada, e o caso vai para Pendências de composição.

**n14.** Conciliação de anúncios no Gestor Easy: anúncio ligado ao produto certo, kit com baixa peça por peça e nota com os dados fiscais do seu cadastro. erp.gestoreasy.com.br
