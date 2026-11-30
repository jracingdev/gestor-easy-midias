# Amostras de pronúncia (edge-tts pt-BR-AntonioNeural +6%). Uso no PC: py -3.14 gerar_amostras.py
import asyncio,os,edge_tts
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(AQUI,'testes-pronuncia'); os.makedirs(D,exist_ok=True)
A={
 'tray-a':'Começando pela Trêi. A loja Trêi aparece autorizada.',
 'tray-b':'Começando pela Tray. A loja Tray aparece autorizada.',
 'tray-c':'Começando pela Trei. A loja Trei aparece autorizada.',
 'woo-a':'Agora o Wu Comérce. Testar conexão confirma a versão do Wu Comérce.',
 'woo-b':'Agora o WooCommerce. Testar conexão confirma a versão do WooCommerce.',
 'woo-c':'Agora o Uú Cômerce. Testar conexão confirma a versão do Uú Cômerce.',
 'nuvem-a':'Por fim, a Nuvem Xópi. Clique em Conectar com a Nuvem Xópi.',
 'nuvem-b':'Por fim, a Nuvemshop. Clique em Conectar com a Nuvemshop.',
 'nuvem-c':'Por fim, a Nuvem Shóp. Clique em Conectar com a Nuvem Shóp.',
 'wordpress-a':'As duas chaves são geradas no Uórd Préss, em Rést á pê í.',
 'wordpress-b':'As duas chaves são geradas no WordPress, em Rést á pê í.',
}
async def main():
    for k,t in A.items():
        await edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='+6%').save(os.path.join(D,k+'.mp3')); print(k,'ok')
asyncio.run(main())
