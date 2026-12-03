# Roteiro: Um preço para o balcão, outro para a oficina e outro para a revenda (Gestor Easy)

**Duração:** 3min02 · pc e celular 1080x1080, vertical 1080x1920

Vídeo narrado, gravado nas telas reais do ERP com dados fictícios: loja "Rota Sul Motopeças", clientes "Oficina do Beto Motos" e "Moto Peças Serra Ltda", vendedor "Carlos Andrade". Produtos: kit relação 43/14 (R$ 189,90, custo R$ 98,50), pastilha de freio (R$ 38,90), óleo 4T 20W50 1 L (R$ 29,90), filtro de óleo, cabo de embreagem e pneu.

Narração em voz neural (pt-BR-AntonioNeural). Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | Na loja de motopeças, o mesmo kit relação tem três compradores: o consumidor do balcão, a oficina que compra toda semana e a revenda que leva em quantidade. Cada um pede um preço diferente. No Gestor Easy, isso se resolve com as tabelas de preço, em Produtos, Tabelas de preço. | Produtos › Tabelas de preço: explicação de como funcionam as tabelas (segmentos) |
| 02 | O balcão usa o preço do cadastro, então você só cria as tabelas de quem paga diferente. Digite o nome, Oficina, e salve. A tabela da Revenda já está criada logo abaixo. | Nova tabela (segmento): nome Oficina e Salvar; Revenda já cadastrada na lista |
| 03 | Agora a regra da oficina. Abra as políticas da tabela, cole a lista de SKUs das peças, escolha variação percentual sobre o preço de venda e informe menos dez. Aplicar em lote: todas as peças da lista ganham dez por cento de desconto na tabela da oficina. | Políticas da tabela Oficina: lista de SKUs, variação % sobre o preço de venda, −10, Aplicar em lote (6 produtos) |
| 04 | Na Revenda a conta é outra: o preço sai do custo de compra mais quarenta por cento. E dá para premiar quem compra em caixa: o óleo, com quantidade mínima de doze litros, tem preço fixo de dezenove e noventa. | Tabela Revenda: +40% sobre o custo para todos; óleo OL-4T-20W50 com preço final R$ 19,90 a partir de 12 unidades |
| 05 | No cadastro do produto, a aba Tabelas de preço mostra o resultado. O kit relação custa cento e oitenta e nove e noventa no balcão, cento e setenta e noventa e um na oficina e cento e trinta e sete e noventa na revenda. | Produto Kit relação 43/14 › aba Tabelas de preço: balcão R$ 189,90, Oficina R$ 170,91, Revenda R$ 137,90 |
| 06 | Para não marcar cliente por cliente, crie um grupo. Oficinas parceiras usa a tabela Oficina. Todo cliente que entrar nesse grupo herda essa tabela. | Grupo de clientes: Oficinas parceiras usa a tabela Oficina |
| 07 | No cadastro do cliente, a Oficina do Beto entra no grupo de preço. E se um cliente tiver a tabela marcada no próprio cadastro, ela vale no lugar da do grupo. | Cadastro do cliente Oficina do Beto Motos: campo Grupo de preço = Oficinas parceiras; tabela própria do cliente ao lado |
| 08 | Agora o PDV. Sem cliente, o carrinho sai com o preço do balcão: kit relação, pastilha e óleo pelo preço do cadastro. | PDV sem cliente: kit relação, pastilha e óleo pelo preço do cadastro (R$ 258,70) |
| 09 | Escolha o cliente Oficina do Beto. O PDV troca sozinho para a tabela Oficina e refaz os preços do carrinho. Cada item mostra de qual tabela veio o preço. | PDV: cliente Oficina do Beto; a tabela muda sozinha para Oficina e o carrinho cai para R$ 232,83, com o selo "Tabela Oficina" em cada item |
| 10 | Precisa vender para uma revenda sem cadastro? Troque a tabela à mão. Os preços passam para custo mais quarenta por cento, sem o vendedor fazer conta. | PDV: troca manual para a tabela Revenda (custo + 40%, R$ 186,62) |
| 11 | E o desconto? Ele tem teto por vendedor. Em Usuários, no cadastro do Carlos, o limite de desconto do PDV fica em cinco por cento. Quem precisa passar disso, como o gerente, recebe a permissão de ultrapassar o teto. | Usuários › Carlos Andrade: limite de desconto no PDV = 5%; permissão "Ultrapassar o teto" fica com o gerente |
| 12 | Agora o Carlos no caixa, vendendo no balcão. Ele tenta dar dez por cento de desconto. Na mesma hora, o PDV avisa em vermelho que o limite dele é cinco por cento, e a venda não fecha assim. Com cinco por cento, o pagamento passa normalmente. | PDV do Carlos: 10% de desconto mostra o aviso vermelho do limite de 5%; com 5% o pagamento em dinheiro conclui a venda |
| 13 | Tabela por tipo de cliente, grupo que aplica sozinho e teto de desconto por vendedor. Cada cliente paga o preço certo e a sua margem fica protegida. Gestor Easy, erp.gestoreasy.com.br. | Lista das tabelas de preço; encerramento com o site |

## Como o preço é escolhido

1. Preço digitado à mão na linha (quando permitido).
2. Tabela marcada no próprio cadastro do cliente.
3. Tabela do grupo de preço do cliente.
4. Sem nada disso: preço de venda do cadastro do produto (balcão).

No PDV, a tabela também pode ser trocada à mão no seletor do carrinho. O teto de desconto vale por vendedor (PDV, pedido, fatura e orçamento, em Usuários) e só quem tem a permissão "Ultrapassar o teto" passa dele.

## Correções feitas no sistema para o vídeo

- **Cliente › Editar:** o campo "Grupo de preço" não aparecia na edição do cliente (só no cadastro novo). Agora aparece.
- **PDV online, cliente com a tabela errada:** o seletor de cliente do PDV usa o número do usuário; quando esse número coincidia com o de outro cadastro de cliente, o PDV aplicava a tabela de preço do cliente errado. Agora o PDV procura primeiro o cliente ligado àquele usuário.
- **PDV online, tabela do cliente não era aplicada:** ao escolher o cliente, a tabela dele (ou do grupo) não entrava sozinha no carrinho, porque a função que faz isso não era carregada na tela do PDV. Agora entra e o carrinho é refeito.
- **Selo de origem do preço:** cada item mostra "Tabela Oficina" (com o nome da tabela), não só "Tabela".
- **Teto de desconto no PDV:** o aviso de que o desconto passou do limite do vendedor só aparecia ao finalizar o pagamento. Agora aparece em vermelho na hora em que o desconto é digitado.

Sem migrate e sem seeder.
