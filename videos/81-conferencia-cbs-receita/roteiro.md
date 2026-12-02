# Conferência da CBS com a Receita (mídias 81 / trilha 78)

Vídeo narrado (pc e celular 1080x1080, vertical 1080x1920), cerca de 4min19, gravado na tela real do ERP (Gestor Contador > Fiscal > Conferência CBS (Receita)) com dados fictícios: loja "Rota Sul Motopeças" (Niterói/RJ, regime regular, CNPJ fictício 11.222.333/0001-81), notas de outubro a dezembro de 2026 com CBS de 0,9%. A API da Receita foi simulada no ambiente de gravação (nada foi enviado à Receita).

## Base legal e técnica usada na narração

- LC 214/2025 e EC 132/2023: em 2026 a CBS é cobrada em caráter de teste (alíquota de 0,9%), com dispensa de recolhimento para quem cumpre as obrigações acessórias; a partir de 2027 a CBS passa a ser cobrada e substitui o PIS e a COFINS.
- Apuração assistida da CBS (Receita Federal) e APIs de consulta de débitos e créditos v2, liberadas em 28/10/2026 em produção (beta), com credencial nova pelo serviço Gerar Credencial de Acesso (a chave da versão anterior precisa ser cancelada).
- Regras da API usadas no vídeo (documentação técnica e FAQ em docs.receitafederal.gov.br/apuracao-cbs): pedido assíncrono com tíquete, processamento de até 4 horas, 4 aberturas por dia por API, arquivo disponível por 48 horas, consulta incremental (só o que mudou), máximo de 8 dias quando já existe consulta concluída nos últimos 3 meses, e início no dia 1º do mês corrente na primeira consulta.
- O IBS não vem nessas consultas; pagamentos ficam de fora da comparação.

## Cenas

| Cena | Duração | Tela | Narração |
|---|---|---|---|
| n01 | 20.5s | Abertura | Em 2026, a CBS já aparece nas notas fiscais, em fase de teste, e a Receita Federal monta a apuração assistida a partir dessas notas. Será que a CBS que o seu sistema calculou bate com a da Receita? No Gestor Easy, você confere isso em Gestor Contador, Fiscal, Conferência CBS. |
| n02 | 17.5s | Somente leitura e beta | Antes de tudo: a tela é somente leitura. Ela compara a CBS calculada pelo Gestor Easy com a apuração da Receita, e não muda nota, XML, apuração nem emissão. E as consultas da Receita ainda estão em versão beta: os valores de lá podem ser revistos. |
| n03 | 14.4s | O que entra e o que fica de fora | Entra só a CBS, no valor apurado de cada documento. O IBS não vem nessas consultas, e pagamentos e recolhimentos ficam de fora. Se a Receita estiver fora do ar, o resto do sistema segue normal. |
| n04 | 16.1s | Credencial da Receita | Para começar, gere a credencial no portal da Receita, no serviço Gerar Credencial de Acesso, como contribuinte ou procurador. Atenção: ela não é o certificado A1 da nota. E se você tinha uma chave da versão anterior, cancele e gere outra. |
| n05 | 15.0s | CNPJ base, identificador e segredo | No formulário, informe o CNPJ base da matriz, que são os oito primeiros dígitos: as filiais entram junto. Depois, o identificador e o segredo da credencial. O segredo fica criptografado e não volta para a tela. |
| n06 | 15.8s | URL do token, tolerância, salvar | A URL do token vem do manual Receita Integra. Se a plataforma já tiver configurado, deixe em branco. A tolerância padrão é de um centavo: diferença de um centavo não vira divergência. Marque Consultar esta empresa e salve. |
| n07 | 9.4s | Testar token | Agora a conferência está pronta para consultar. Clique em Testar token: ele só confirma que a credencial funciona, sem abrir nenhuma consulta. |
| n08 | 12.3s | Semanas depois: Consultar agora | Daí em diante, o sistema consulta a Receita sozinho, de hora em hora. Veja a mesma loja algumas semanas depois. Para não esperar a rodada automática, clique em Consultar agora. |
| n09 | 15.8s | Em processamento, cota e 48 horas | O pedido entra na Receita e fica em processamento, que pode levar até 4 horas. A Receita aceita até 4 pedidos de débitos e 4 de créditos por dia, e o arquivo fica disponível por 48 horas. O sistema acompanha e baixa sozinho. |
| n10 | 8.8s | Arquivo baixado e conferido | Quando a Receita conclui, o arquivo é baixado e conferido. A consulta é incremental: cada pedido traz só o que mudou desde o anterior. |
| n11 | 20.4s | Por competência e "Fora das consultas" | Por competência, você vê a CBS de débitos e de créditos no Gestor Easy e na Receita, lado a lado com a apuração mensal do sistema. Repare em outubro: a primeira consulta foi em novembro, e a Receita começa no dia primeiro do mês da primeira consulta. Por isso, outubro aparece fora das consultas e não gera divergência falsa. |
| n12 | 10.5s | Os três tipos de divergência | Abaixo estão as divergências, em três tipos. Só no ERP, Só na Receita e Valor diferente. Use o filtro para ver um tipo de cada vez. |
| n13 | 14.0s | Só na Receita | Só na Receita: a Receita apurou um crédito de CBS numa nota que não está no sistema. Em geral, é uma nota de compra emitida para o seu CNPJ que não foi lançada. Procure pela chave e lance a entrada. |
| n14 | 11.0s | Valor diferente | Valor diferente: a mesma nota está dos dois lados, mas a CBS passa da tolerância. Abra a nota e confira a base de cálculo, a alíquota e a classificação tributária. |
| n15 | 13.1s | Só no ERP | Só no ERP: a nota está no sistema, mas não veio nos arquivos da Receita já baixados. Confira se ela foi mesmo autorizada. Se for muito recente, pode entrar na próxima consulta. |
| n16 | 14.4s | Prazo de 8 dias | Fique de olho no prazo: quando já existe consulta, a Receita devolve no máximo os últimos 8 dias. Com 6 dias sem consulta concluída, a tela avisa. Com 8, avisa que um período pode ter ficado de fora. |
| n17 | 18.3s | Fecho | Em 2026, a CBS é de teste, e quem cumpre as obrigações acessórias está dispensado de recolher. Em 2027 ela passa a ser cobrada no lugar do PIS e da COFINS. Comece a conferir agora, com o Gestor Easy: erp.gestoreasy.com.br. |
