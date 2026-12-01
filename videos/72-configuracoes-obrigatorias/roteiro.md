# Roteiro: Configurações obrigatórias (Gestor Easy)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), cerca de 4min05, gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS), cliente Marcos Vieira, kit relação Trilhax e óleo Lubrivolt. O fio do vídeo é a tela real "Pendências para emitir NF-e", que barra a nota antes da SEFAZ e diminui a cada item corrigido. Certificados A1 fictícios (um vencido e um válido) gerados só para a gravação.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Cena | Narração | Tela |
|---|---|---|---|
| 01 | Abertura | Tem configuração que não é opcional: se não configurar, não funciona. Neste vídeo, o checklist do que é obrigatório para a loja operar no Gestor Easy, e o que o sistema mostra quando falta cada item. | Painel com a faixa "Configuração fiscal pendente" e o card Primeiros passos |
| 02 | O sistema avisa | O próprio sistema avisa. No topo do painel, a faixa laranja lista o que falta para emitir NF-e e NFC-e, e a barra de status mostra o certificado não configurado e o CSC da NFC-e pendente. | Faixa laranja do topo e barra de status: "Certificado A1" e "NFC-e (PDV)" pendentes |
| 03 | Nota barrada antes da SEFAZ | Veja o que acontece ao emitir a nota de uma fatura sem configurar nada: a NF-e é barrada antes de ir para a SEFAZ. Nada é enviado, e a tela lista cada pendência com o botão que leva direto à correção. | Fatura do Marcos Vieira > Emitir NF-e: tela "Pendências para emitir NF-e" (nada foi enviado à SEFAZ; configuração fiscal não encontrada; falta CPF/CNPJ; produto sem NCM e CFOP) |
| 04 | 1. Dados da empresa | Item um: os dados da empresa. Digite o CNPJ e clique na lupa para buscar a razão social e o endereço. Complete a inscrição estadual, ou ISENTO, e confira número, bairro, CEP e UF. Sem isso, a nota não tem emitente válido. | Configurações da Empresa: CNPJ 41.725.396/0001-11 com busca pela lupa, IE, país, CEP, número e bairro |
| 05 | 2. Regime tributário (CRT) | Item dois: o regime tributário, o CRT. Se ficar em branco, a nota sai como regime normal, e para quem é do Simples Nacional isso vira problema fiscal. Por isso, sem CRT, a primeira nota é barrada. Escolha e salve. | Campo CRT: Simples Nacional, salvar e mensagem de sucesso |
| 06 | 3. Série, numeração e CSC | Item três, na configuração fiscal: série e próximo número da NF-e e da NFC-e. Para emitir cupom no PDV, informe o CSC e o ID do CSC, que você gera no portal da SEFAZ do seu estado. Sem eles, a NFC-e não é autorizada. | Fiscal > Configuração: série e próximo número, CSC e ID do CSC da NFC-e, ambiente de homologação |
| 07 | 4. Certificado digital A1 | Item quatro: o certificado digital A1, o arquivo pfx com a senha. Certificado vencido é recusado na hora, e ele também precisa ser do mesmo CNPJ da empresa. Com o certificado válido, a validade aparece aqui. | Envio do certificado A1: o vencido é recusado com aviso; o válido é aceito e mostra a validade |
| 08 | Assistente: dados fiscais completos | Volte ao assistente de configuração, no passo dois, e clique em Verificar novamente. Dados fiscais completos: a empresa já pode emitir notas, e o aviso some do topo. | Assistente de configuração, passo 2: Verificar novamente > dados fiscais completos |
| 09 | Faltam cliente e produto | De volta à nota, a lista diminuiu. Agora faltam os dados do cliente e do produto. | Pendências da NF-e: restam o CPF/CNPJ do cliente e o produto sem NCM |
| 10 | 5. Cliente da NF-e | Item cinco: o cliente da NF-e precisa de CPF ou CNPJ válido. O cadastro mostra o checklist de conformidade da nota. Na aba Endereços, preencha rua, número, bairro, cidade, UF e CEP, e salve. | Cliente Marcos Vieira: CPF, checklist "Compliance NF-e 55" e aba Endereços (Rua Dona Laura, 415, Porto Alegre/RS) |
| 11 | 6. Produto: NCM e grupo tributário | Item seis: o produto. NCM com oito dígitos e o grupo tributário, que traz o CSOSN ou o CST e o CFOP de saída. Sem NCM, nenhuma nota sai com esse item. | Kit relação Trilhax CG 160: aba Tributação com NCM 87141000 e grupo tributário (CSOSN 102, CFOP 5102) |
| 12 | NF-e liberada | Pronto: sem pendências, a NF-e abre preenchida, com o destinatário e os itens, para você conferir e transmitir. | Emitir NF-e abre o formulário preenchido com destinatário e itens |
| 13 | 7. Turno de caixa | Agora o PDV. Item sete: o turno de caixa. Para receber pagamento, o caixa abre o turno com o dinheiro da gaveta. Sem turno, a venda paga é barrada. Quem só atende, sem gaveta, usa o modo orçamento, e o caixa conclui a venda. | PDV: aviso de turno obrigatório, modo orçamento e abertura do turno com R$ 200 |
| 14 | 8. Depósito | Item oito: o depósito. Sem depósito cadastrado, o PDV não mostra nenhum produto. Cadastre o depósito em Estoque, dê entrada nas mercadorias, e os produtos com saldo aparecem para vender. | PDV sem depósito: "Nenhum depósito cadastrado"; cadastro do depósito Loja Farrapos e produtos com saldo no PDV |
| 15 | 9. Pix | Item nove: as formas de recebimento. Pix sem configurar não recebe. O PDV avisa na hora e leva direto às configurações do Pix, para informar as credenciais, o ambiente e a chave. | Venda no Pix sem configuração: aviso "Pagamento PIX indisponível" com o botão Abrir configurações PIX |
| 16 | Contas bancárias | E para receber faturas e ver o saldo, cadastre as contas bancárias e o caixa da loja, ligadas ao plano de contas. | Contas bancárias: "Caixa da loja" ligada ao plano de contas |
| 17 | Tudo pronto | Com tudo configurado, o painel mostra o certificado válido e o CSC ativo. Quando terminar os testes, mude o ambiente para produção. Gestor Easy: configure uma vez e venda sem susto. Conheça em erp.gestoreasy.com.br. | Painel: Certificado A1 válido e CSC ativo |

## O checklist do vídeo

1. Dados da empresa (CNPJ, IE, endereço completo com CEP e UF)
2. Regime tributário (CRT)
3. Série, numeração e CSC da NFC-e
4. Certificado digital A1 válido e do mesmo CNPJ
5. Cliente com CPF/CNPJ e endereço
6. Produto com NCM e grupo tributário
7. Turno de caixa aberto no PDV
8. Depósito cadastrado e estoque com saldo
9. Pix configurado (credenciais, ambiente e chave)
Extra: contas bancárias e caixa ligados ao plano de contas

Correção feita durante a gravação: no PDV, a venda no Pix sem configuração mostrava "Não foi possível concluir a operação PIX" em vez do aviso "Pagamento PIX indisponível" com o botão para as configurações.
