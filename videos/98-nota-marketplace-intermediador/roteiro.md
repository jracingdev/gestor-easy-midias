# Roteiro: Nota de marketplace sem rejeição — o intermediador (Gestor Easy)

**Duração:** 2min45 · pc e celular 1080x1080, vertical 1080x1920 · mídias 98 / trilha 94

Vídeo narrado gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças" (Porto Alegre/RS), conta do Mercado Livre "ROTASULMOTOPECAS", clientes Marcos Vieira (Canoas), Patrícia Lemos (Caxias do Sul) e Rafael Duarte (Porto Alegre). Voz neural pt-BR-AntonioNeural (+6%). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

Base legal: NT 2020.006 (NF-e e NFC-e): indIntermed 0 = sem intermediador (site ou plataforma própria), 1 = operação em site ou plataforma de terceiros; obrigatório com indPres 2, 3, 4 ou 9 (rejeição 434 se faltar; com presença 0, 1 ou 5 não vai); com 1, o grupo infIntermed (CNPJ + idCadIntTran) é obrigatório (rejeição 438) e o CNPJ tem que ser válido (rejeição 440). CNPJs publicados: Mercado Livre 03.007.331/0001-41, Amazon 15.436.940/0001-03, Shopee 35.635.824/0001-12 (fontes em config/fiscal_intermediadores.php).

| # | Narração | Tela |
|---|---|---|
| 01 | Vendeu pelo Mercado Livre, pela Shopee ou pela Amazon? Então a nota fiscal precisa dizer que a venda passou por uma plataforma: o intermediador. Se faltar, a SEFAZ rejeita. Veja como o Gestor Easy preenche isso sozinho e avisa antes de emitir. | Fatura #INVO00301 (Marcos Vieira, Canoas/RS) com Origem "Mercado Livre"; botão Emitir NF-e |
| 02 | A regra é da Nota Técnica 2020.006 e vale para a NF-e e a NFC-e. Na venda não presencial, a nota informa o indicador do intermediador: zero, quando a venda foi no seu próprio site; um, quando foi em site ou plataforma de terceiros, o marketplace. | Emitir NF-e > Nova Nota Fiscal: campos Presença do comprador (2 — Internet) e Intermediador (1 — Com intermediador) |
| 03 | Com o indicador um, a nota leva mais dois dados: o CNPJ da plataforma e a identificação da sua loja dentro dela. Sem esses dados, a rejeição é a 438. Com um CNPJ inválido, é a 440. | Campos CNPJ do intermediador (03.007.331/0001-41) e Identificação no intermediador (ROTASULMOTOPECAS); quadro verde |
| 04 | Nesta venda do Mercado Livre, clique em Emitir NF-e. A nota já abre com a presença pela Internet, o intermediador um, o CNPJ do Mercado Livre e o apelido da sua conta, que vem da integração. | Os quatro campos já preenchidos e o quadro verde "Venda no marketplace Mercado Livre" |
| 05 | O CNPJ é o publicado por cada plataforma. Mercado Livre, Shopee e Amazon já vêm no sistema, e aparecem no atalho Preencher com, para a nota digitada à mão. | Atalho "Preencher com: Mercado Livre, Amazon, Shopee" abaixo do CNPJ |
| 06 | Salve a nota. Na tela da nota aparece o intermediador, e a checagem antes de enviar não acusa nada. Na emissão em lote das faturas, a regra é a mesma. | Nota salva (1/1201): linha "Intermediador: Mercado Livre — CNPJ 03.007.331/0001-41 · sua loja: ROTASULMOTOPECAS", sem pendências na conferência |
| 07 | Agora, uma venda da Shopee lançada à mão, sem a conta conectada. O sistema já sabe o CNPJ da Shopee, mas não sabe o nome da sua loja: o aviso amarelo mostra o que falta. | Fatura #INVO00302 (Patrícia Lemos, Caxias do Sul) com Origem "Shopee" > Emitir NF-e: CNPJ 35.635.824/0001-12 preenchido, identificação vazia, aviso amarelo |
| 08 | Se você salvar assim, a checagem antes de enviar bloqueia a nota, com o motivo e o código da rejeição. Nada vai para a SEFAZ até corrigir. | Nota 1/1202 salva: "Conferência antes de enviar à SEFAZ" com bloqueio "Venda por marketplace sem os dados do intermediador (rejeição 438/440)" |
| 09 | Clique em Editar, informe o nome da sua loja na Shopee, do jeito que está no seu cadastro de vendedor, e salve. Pronto: o bloqueio sumiu e a nota pode seguir. | Editar > Identificação no intermediador = rotasul.motopecas > salvar: bloqueio some; linha do intermediador com a loja |
| 10 | E se alguém marcar sem intermediador numa venda que veio do Mercado Livre? A SEFAZ não tem como saber, mas a nota estaria errada. Por isso, a checagem avisa antes de enviar. | Nota 1/1200 (2ª venda do ML, Rafael Duarte) marcada "Sem intermediador": aviso "Venda do marketplace Mercado Livre marcada como Sem intermediador" |
| 11 | Venda no seu próprio site é sem intermediador, e a venda presencial, no balcão, nem leva esse campo. Para Magalu e TikTok Shop, o sistema não inventa número: informe o CNPJ que a própria plataforma publicar. | Editar da nota 1/1200: opções do Intermediador (Automático, 0, 1), CNPJ e o atalho Preencher com |
| 12 | Assim, a venda do marketplace sai com a nota certa na primeira tentativa. Gestor Easy: erp.gestoreasy.com.br. | Fiscal 2026 > lista de notas; encerramento com o site |

## Correções feitas no sistema para o vídeo

1. Emitir NF-e a partir da fatura (o caminho mais usado) não preenchia o intermediador: a nota da venda do Mercado Livre, Shopee ou Amazon abria com presença "Não presencial/outros" e intermediador "Automático", e saía com indIntermed 0 (sem intermediador). Agora a tela já abre com presença Internet, intermediador 1, CNPJ da plataforma e a identificação da loja, com um quadro verde (completo) ou amarelo (o que falta). Só a emissão em lote fazia isso antes.
2. Intermediador "Automático" numa nota de fatura de marketplace passa a usar o da fatura ao salvar e na emissão (antes virava 0).
3. Atalho "Preencher com" (Mercado Livre, Amazon, Shopee) na criação e na edição da nota, para a nota digitada à mão.
4. Conferência antes de enviar: novo aviso quando a venda veio de marketplace e a nota foi marcada "Sem intermediador", e quando o intermediador está marcado com presença presencial (nesse caso ele não vai para a SEFAZ).
5. A tela da nota mostra o intermediador (marketplace, CNPJ e a sua loja).
6. Pré-checagem da fatura avisa o que falta do intermediador.

Magalu e TikTok Shop seguem sem CNPJ no sistema (não há publicação oficial confirmada): o sistema avisa e o lojista informa o CNPJ que a plataforma passar.
