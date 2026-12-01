# Amostras de pronúncia (edge-tts pt-BR-AntonioNeural +6%). Uso no PC: py -3.14 testes_pronuncia.py
import asyncio, os, edge_tts
AQUI=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(AQUI,'testes-pronuncia'); os.makedirs(D,exist_ok=True)
T={'asaas-a':'Feita em parceria com o Assás.','asaas-b':'Feita em parceria com o Asaas.','asaas-c':'Feita em parceria com o A-sás.',
   'ted-a':'Pix por chave, píks copia e cola ou téd.','ted-b':'Pix por chave, píks copia e cola ou tê é dê.',
   'pin-a':'Digita o pín de seis dígitos.','pin-b':'Digita o PIN de seis dígitos.',
   'ofx-a':'Em ó éfe xís ou cê ésse vê.','ofx-b':'Em OFX ou CSV.'}
async def main():
    for k,t in T.items():
        await edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='+6%').save(os.path.join(D,k+'.mp3')); print(k,'ok')
asyncio.run(main())
