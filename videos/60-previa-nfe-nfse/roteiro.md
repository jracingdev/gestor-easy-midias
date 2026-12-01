# Roteiro da narração: Prévia de NF-e e NFS-e antes da emissão

Texto da narração (edge-tts pt-BR-AntonioNeural, +6%), na ordem das cenas. No texto enviado à voz, siglas foram escritas de forma fonética (NF-e = "ene éfe é", CFOP = "cê fópi", DANFE = "dânfe", DPS = "dê pê ésse", SEFAZ = "sefáz"); aqui ficam na grafia normal.

Gravado em homologação, com empresa, clientes, produtos e certificado fictícios. Nenhuma nota foi transmitida à SEFAZ nem ao emissor nacional.

Complementa o vídeo 14 (Notas fiscais), que mostra a prévia no caso em que a nota sai certa. Aqui o foco é a prévia pegando o erro antes do envio.

**n01.** Nota rejeitada é venda travada e retrabalho. E se você visse a nota pronta, e os erros, antes de mandar para a SEFAZ?

**n02.** Uma oficina de Campinas, em São Paulo, comprou um kit relação e um óleo. Busco o cliente, coloco os produtos e salvo a NF-e.

**n03.** A nota fica pendente: nada foi para a SEFAZ e nenhum número foi gasto. Agora, clico em Pré-visualizar.

**n04.** O sistema monta o XML de verdade, valida no layout oficial e passa a nota pela auditoria. E aqui ele pegou um problema: corrija antes de autorizar.

**n05.** O CFOP 5102 é de venda dentro do estado, mas o cliente é de São Paulo. Assim, a SEFAZ rejeitaria a nota. A prévia ainda mostra de onde veio esse CFOP: do grupo tributário.

**n06.** A correção vem pronta: 6102, o par oficial para venda interestadual. Aplico só nesta nota. O cadastro do produto e as outras notas não mudam.

**n07.** A prévia é gerada de novo, com os tributos recalculados. Agora sim: pronta para autorizar.

**n08.** Ao lado, o DANFE de prévia, com a tarja de sem valor fiscal. Confiro o cliente, os itens, o CFOP novo e os impostos antes de transmitir.

**n09.** Quem quiser ir mais fundo abre o XML da prévia e vê até a chave que a nota vai ter.

**n10.** Conferiu? Volto para a nota e autorizo. Ela vai para a SEFAZ uma vez só, do jeito certo.

**n11.** Na oficina é igual. A ordem de serviço faturada separa as notas: a mão de obra vai na NFS-e e as peças vão na NF-e.

**n12.** Antes de emitir, clico em Pré-visualizar NFS-e. A DPS é montada e validada no padrão nacional, sem enviar nada e sem gastar número.

**n13.** E a DANFSe de prévia aparece na tela, com o tomador, o valor e os códigos de tributação. Se algo estiver errado, é só voltar e corrigir.

**n14.** Gestor Easy. Confira antes, emita uma vez. Acesse erp.gestoreasy.com.br ou chame no WhatsApp.

## Base técnica

- CFOP 5102 (venda de mercadoria dentro do estado) com destinatário em outra UF: a NF-e sai com idDest = 2 e a SEFAZ rejeita (rejeição 733, CFOP de operação interna com idDest diferente de 1). O par oficial para venda interestadual é o 6102.
- A prévia monta e assina o XML localmente (valida no XSD), roda a auditoria pré-emissão e desfaz tudo: não usa número, não grava e não transmite.
- NFS-e: a prévia da ordem de serviço monta a DPS do padrão nacional em modo de simulação e desenha a DANFSe com a tarja de prévia, sem gastar número da DPS.
