# Cadê a peça que eu comprei? Mercadorias em trânsito (mídias 110 / trilha 106)

Vídeo narrado, 2min58, pc e celular 1080x1080 e vertical 1080x1920. Loja fictícia Rota Sul Motopeças (Campinas/SP), fornecedores e transportadoras fictícios; a SSW foi simulada com o formato real da WebAPI. Tela: Compras › Mercadorias em trânsito (/purchases/inbound-tracking).

| Cena | Tela | Narração |
|---|---|---|
| c01 | Abertura: lista de Compras › Mercadorias em trânsito | Cadê a peça que eu comprei? O fornecedor diz que já mandou, o cliente da oficina quer saber quando chega, e você fica ligando para a transportadora. Em Compras, Mercadorias em trânsito, o Gestor Easy mostra onde está cada nota que vem para a sua loja. |
| c02 | Compras › Entrada de Notas › Configurações: "adicionar automaticamente ao rastreamento as NF-e recebidas da SEFAZ", ligar e salvar | Para a nota entrar sozinha, abra as configurações da Entrada de Notas Fiscais e ligue esta opção: adicionar automaticamente ao rastreamento as NF-e recebidas da SEFAZ. Com o certificado A1, cada nota emitida contra o seu CNPJ entra no rastreio, sem duplicar, e o sino avisa quantas chegaram. |
| c03 | Lista: NF/remetente, onde está (volumes e peso), transportadora, status colorido e previsão | Na lista, cada linha é uma nota: o fornecedor, onde a carga está agora, volumes e peso, a transportadora, o status e a previsão de entrega. Azul é em trânsito, azul-claro saiu para entrega, verde já chegou, e amarelo ainda espera a coleta. |
| c04 | NF 1288 de Joinville: SSW "não localizado", status Aguardando coleta | Esta nota de Joinville acabou de ser emitida. A transportadora ainda não coletou, então a SSW responde que não localizou o documento. A nota fica em aguardando coleta, e o sistema volta a consultar sozinho, a cada quarenta minutos, até a carga aparecer. |
| c05 | Detalhe da NF 7715 (pneus, Caxias do Sul): Resumo e Dados da carga (SSW) | Abrindo a nota dos pneus, que vem de Caxias do Sul: o resumo mostra o remetente, o status e a previsão de entrega. Em dados da carga, o que veio do CT-e: doze volumes, cento e cinquenta e seis quilos, com destino a Campinas. |
| c06 | Timeline de eventos da transportadora | Na linha do tempo está cada passo na transportadora: o documento emitido em Caxias, a saída da unidade, a chegada em Curitiba e a saída para Campinas, com data e hora. |
| c07 | Sincronizar agora: evento novo "Chegada em unidade Campinas" no topo | Precisa da posição agora? Clique em sincronizar agora. A consulta vai na SSW na mesma hora, e o evento novo aparece no topo: a carga chegou na unidade de Campinas. |
| c08 | Rota logística no mapa até o endereço da loja | Mais abaixo, o mapa desenha a rota pelas unidades da transportadora até o endereço da sua loja. |
| c09 | Compartilhar: link copiado | O vendedor perguntou da peça? Clique em compartilhar. O link é copiado na hora, e é só colar no WhatsApp. |
| c10 | Página pública do link (sem login, sem valores) | Quem abre o link vê a situação, a previsão, os eventos e a rota, sem login e sem os valores da nota. Se não quiser mais compartilhar, o link pode ser desativado. |
| c11 | Linhas Entregue (NF 31902) e Recebido no WMS (NF 30877) | Quando a transportadora registra a entrega, o status vira entregue. E quando a peça é conferida no recebimento do WMS, o rastreio fecha como recebido no WMS e para de consultar. |
| c12 | Novo rastreamento: CNPJ do fornecedor e várias NFs, uma por linha | Nota que não veio pela SEFAZ? Em novo rastreamento, informe o CNPJ do fornecedor e cole os números das notas, uma por linha, ou as chaves de quarenta e quatro dígitos. O sistema rastreia todas de uma vez. |
| c13 | Encerramento | Funciona com as transportadoras que usam o sistema SSW. Gestor Easy: erp.gestoreasy.com.br. |
