# A SEFAZ caiu no sábado de Natal: a venda não para (mídias 115 / trilha 111)

Telas: Fiscal › Saúde Fiscal (robô SEFAZ e quadro novo "Notas em contingência"), Fiscal › Configurações › Contingência automática (duas chaves, NF-e em EPEC e NFC-e off-line), PDV (venda, "Emitir NFC-e agora" e DANFCE em contingência), Fiscal › NF-e 1027 em EPEC e PDV › Pedidos do PDV. Loja fictícia Rota Sul Motopeças (Porto Alegre-RS, Simples Nacional), ambiente de homologação.

Como foi gravado: a queda da SEFAZ é a simulação de homologação do próprio sistema (FISCAL_SIMULAR_SEFAZ_INDISPONIVEL=108, que só funciona fora de produção e em homologação; o rodapé do card mostra "SIMULACAO (homologacao)"). A venda no PDV, a assinatura da NFC-e off-line (tpEmis 9) e o DANFCE são reais. Duas NFC-e off-line e a NF-e 1027 em EPEC foram semeadas no estado em que o sistema as grava. A volta da SEFAZ grava nas notas o mesmo resultado que o robô fiscal:contingencia:retransmitir grava quando a SEFAZ autoriza (o container não acessa a SEFAZ).

## 01. SEFAZ fora do ar

Sábado antes do Natal, loja cheia, fila no balcão. E a SEFAZ sai do ar. Muita loja para de vender. No Gestor Easy, a venda continua: o sistema entra em contingência sozinho e transmite tudo quando a SEFAZ volta.

## 02. O aviso do robô

O primeiro aviso vem do robô que vigia a SEFAZ. Em Saúde Fiscal, o serviço do Rio Grande do Sul aparece indisponível, com o código que ela devolveu. Aqui, em homologação, a queda foi simulada. O robô também manda e-mail, e o sino do topo mostra as notas que esperam a SEFAZ.

## 03. Contingência ligada

A contingência já vem ligada. Em Fiscal, Configurações, são duas chaves: a NF-e sai em EPEC, com até sete dias para transmitir, e a NFC-e do balcão sai off-line, com até vinte e quatro horas.

## 04. A venda no PDV

No PDV, nada muda para o vendedor. Bipa a peça, escolhe dinheiro e confirma. Pagamento concluído.

## 05. NFC-e off-line

Na hora de emitir a NFC-e, a SEFAZ não responde. O sistema assina a nota em contingência off-line, com número e chave próprios, e avisa: a venda não parou.

## 06. O cupom em contingência

O cupom sai com a marca emitida em contingência e o QR Code de consulta. É só entregar ao cliente. Depois, a SEFAZ recebe exatamente esse mesmo XML.

## 07. NF-e em EPEC

Na venda para a oficina, com NF-e, o caminho é o EPEC. O sistema registra a nota no Ambiente Nacional, e o envio para a SEFAZ do estado fica para a retomada automática.

## 08. Notas em contingência

De volta à Saúde Fiscal, o quadro Notas em contingência mostra cada nota: tipo, cliente, valor, quando foi emitida e quanto tempo falta para transmitir.

## 09. Pedido em amarelo

Nos pedidos do PDV, a venda fica amarela, em contingência. O DANFCE pode ser reimpresso sempre que precisar.

## 10. A SEFAZ voltou

Quando a SEFAZ volta, o robô transmite as notas a cada cinco minutos, sem ninguém clicar. A NFC-e vai com o mesmo XML do cupom. O pedido fica verde, e o quadro esvazia.

## 11. Encerramento

SEFAZ fora do ar não fecha mais o seu caixa. Gestor Easy: erp.gestoreasy.com.br.
