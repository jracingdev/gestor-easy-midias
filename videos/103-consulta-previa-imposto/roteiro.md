# Roteiro: Consulta prévia do imposto antes de vender (Gestor Easy)

**Duração:** 3min24 · pc e celular 1080x1080, vertical 1080x1920

Vídeo narrado, gravado nas telas reais do ERP com dados fictícios: loja "Garagem Carioca Motopeças" (Rio de Janeiro/RJ, Lucro Presumido), data de 03/12/2026. Peça: kit relação + pastilhas de moto, NCM 8714.10.00, CEST 01.076.00, R$ 1.000,00. Três consultas: oficina de Belo Horizonte (MG, contribuinte), oficina de São Paulo (SP, contribuinte) e motociclista de São Paulo (consumidor final).

Narração em voz neural (pt-BR-AntonioNeural), gerada no PC. Tela inteira o tempo todo; aproximação curta só em destaques pequenos.

| # | Narração | Tela |
|---|---|---|
| 01 | Vendeu a peça para outro estado e só depois descobriu que tinha substituição tributária para pagar? A consulta prévia do Gestor Easy mostra o ICMS, a ST, a MVA, o FCP, o DIFAL e agora também o IBS e a CBS, antes de emitir a nota. | Cadastro da peça "Kit relação + pastilhas CG 160", aba Tributação: NCM 87141000 e CEST 0107600 |
| 02 | No menu Fiscal 2026, abra Consulta prévia. A Garagem Carioca, do Rio de Janeiro, está no Lucro Presumido, e a UF de origem já vem com o estado da loja. | Menu Fiscal 2026 › Consulta prévia; UF de origem RJ (estado da loja) e regime Lucro Presumido |
| 03 | Uma oficina de Belo Horizonte pediu um kit de relação e pastilhas, de mil reais. Destino MG, cliente contribuinte, NCM 8714.10.00, CEST 01.076.00, CFOP 6403 e o valor. Simular. | Destino MG, cliente contribuinte, NCM, CEST, CFOP 6403, valor R$ 1.000,00 › Simular |
| 04 | Entre o Rio e Minas, a alíquota interestadual é de doze por cento: cento e vinte reais de ICMS próprio. A alíquota interna de Minas é de dezoito. | Quadro ICMS próprio: interestadual 12%, interna de MG 18%, ICMS destacado R$ 120,00 |
| 05 | Rio e Minas participam do Protocolo ICMS 41, de 2008, das autopeças e motopeças. Então quem retém a ST é você, na sua nota. A MVA original de 71,78% vira 84,35% ajustada, porque Minas cobra dezoito e a sua nota só levou doze. ICMS-ST: duzentos e onze reais e oitenta e três centavos. | Quadro ICMS-ST: Protocolo ICMS 41/2008, "Você retém na nota", MVA original 71,78%, ajustada 84,35%, base R$ 1.843,50, ICMS-ST R$ 211,83 |
| 06 | O total da nota fica em mil duzentos e onze e oitenta e três. É esse o preço que você combina com a oficina, não mil. E, sem inscrição de substituto em Minas, a ST vai por GNRE, paga antes da saída. | Total da nota para o cliente R$ 1.211,83; alerta do protocolo (inscrição de substituto em MG ou GNRE antes da saída) |
| 07 | Agora a Reforma: 2026 e 2027 lado a lado. Em 2026, CBS de 0,9% e IBS de 0,1%, só de teste: quem cumpre as obrigações acessórias não recolhe. E a base já tira o ICMS, o PIS e a COFINS. | Quadro IBS e CBS: 2026 com base R$ 843,50 (sem ICMS R$ 120,00 e PIS/COFINS R$ 36,50), CBS R$ 7,59, IBS R$ 0,84; nota do art. 348 |
| 08 | Em 2027, o PIS e a COFINS acabam, e a CBS vai a 11,2%: noventa e oito reais e cinquenta e seis centavos nesta venda. Os 11,3% de referência são o cálculo do TCU; o Senado ainda pode fixar outro número. | 2027: base R$ 880,00, CBS 11,2% R$ 98,56, IBS 0,1% R$ 0,88; nota do TCU e do Senado |
| 09 | Agora a mesma peça para uma oficina de São Paulo. Desde primeiro de outubro, São Paulo tirou as autopeças da substituição tributária e saiu do protocolo. Ninguém retém nem paga ST: a nota leva só os doze por cento. | Destino SP, CFOP 6102 › Simular: "SP tirou autopeças e baterias de chumbo (Anexo XIV) da ST" (Portaria SRE 34/2026) |
| 10 | E se quem compra é um motociclista de São Paulo, consumidor final? Aí não tem ST, tem DIFAL: seis por cento, sessenta reais, por GNRE. E o CFOP 6102 está errado: o sistema avisa que é o 6108. | Cliente consumidor final › Simular: DIFAL 6% = R$ 60,00, FCP de SP 0%; alerta "o CFOP certo é 6108" |
| 11 | No Histórico ficam todas as consultas, com a ST ou o DIFAL e a CBS mais o IBS de cada ano. Abrir mostra a consulta de novo. E, no cadastro da peça, a aba fiscal tem o botão da Consulta Prévia, que já leva o NCM e o CEST. | Histórico com as 3 consultas (ST, DIFAL, CBS+IBS por ano) › Abrir a consulta de MG; produto › aba Tributação › botão Consulta Prévia Fiscal |
| 12 | Consulta prévia no Gestor Easy: o imposto certo antes de vender. Conheça em erp.gestoreasy.com.br. | Consulta reaberta e encerramento com o site |

## Base legal conferida

- ICMS interestadual: 12% entre RJ e MG (ambos Sul/Sudeste), 7% de Sul/Sudeste (exceto ES) para N/NE/CO/ES, 4% para importados (Resoluções do Senado 22/1989 e 13/2012).
- RJ: alíquota modal de 20% + 2% de FECP (22%), conforme a tabela da SEFAZ-RJ (atualizada em 23/06/2026). MG: 18%.
- Protocolo ICMS 41/2008 (autopeças e motopeças): MVA original 71,78%; MVA ajustada = [(1 + MVA) × (1 − alíquota interestadual) / (1 − alíquota interna do destino)] − 1 = 84,35% (12% e 18%). ICMS-ST = base × 18% − ICMS próprio = R$ 211,83. Remetente sem inscrição de substituto no destino recolhe por GNRE a cada saída.
- São Paulo: Protocolo ICMS 93/2026 tirou SP do Protocolo 41/2008 e a Portaria SRE 34/2026 tirou autopeças da ST interna, ambos a partir de 01/10/2026.
- Venda a consumidor final não contribuinte de outro estado: DIFAL (EC 87/2015 e LC 190/2022) pela alíquota interna do destino menos a interestadual (18% − 12% = 6%); CFOP 6108 (6107 para produção própria). Loja do Simples não recolhe o DIFAL na venda (STF, ADI 5464).
- IBS/CBS 2026: CBS 0,9% e IBS 0,1% (LC 214/2025, arts. 343 e 346); dispensa de recolhimento para quem cumpre as obrigações acessórias (art. 348, § 1º); não se aplicam ao Simples (art. 348). Base sem ICMS, PIS e Cofins (art. 12, § 2º, V).
- IBS/CBS 2027: PIS/Cofins extintos; CBS = referência − 0,1 p.p. (art. 347): 11,3% calculados pelo TCU (Acórdão 2933/2026) − 0,1 = 11,2%, ainda sujeita à resolução do Senado; IBS 0,05% estadual + 0,05% municipal (art. 344).

## O que mudou no sistema para o vídeo

1. A consulta prévia não mostrava os números: só uma lista de regras cadastradas (vazia na maioria das contas). Agora mostra os quadros de ICMS próprio, ICMS-ST (acordo, quem retém, MVA original e ajustada, base, ICMS-ST, FCP-ST e total da nota) ou DIFAL/FCP, e IBS/CBS de 2026 e 2027 com a base e as deduções.
2. IBS e CBS entraram na consulta, com as regras de cada ano e o caso do Simples.
3. O alerta interestadual estava fixo para destino RJ e 5 UFs de origem; agora vale para qualquer par de UFs, avisa o acordo de ST (participa ou não), a saída de SP da ST, o DIFAL e os CFOP errados (5 x 6, 6102 x 6108, 6403 com ST).
4. Campos novos Cliente (contribuinte ou consumidor final) e Origem da mercadoria (importada = 4%); a UF da loja vem preenchida; o histórico mostra ST/DIFAL e CBS+IBS e tem o botão Abrir.
5. O botão Consulta Prévia Fiscal no cadastro do produto só aparecia para quem já tinha grupo tributário; agora fica sempre abaixo do CEST e leva o NCM e o CEST digitados.
