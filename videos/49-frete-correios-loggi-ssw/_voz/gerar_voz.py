# Gera a narração (edge-tts pt-BR-AntonioNeural +6%). Uso no PC: py -3.14 gerar_voz.py [arquivo.json] [pasta_saida]
import asyncio, json, os, sys, edge_tts
AQUI=os.path.dirname(os.path.abspath(__file__))
ARQ=sys.argv[1] if len(sys.argv)>1 else 'narracao-voz.json'
OUT=sys.argv[2] if len(sys.argv)>2 else 'narracao'
async def main():
    os.makedirs(os.path.join(AQUI,OUT),exist_ok=True)
    for k,t in json.load(open(os.path.join(AQUI,ARQ),encoding='utf-8')):
        await edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='+6%').save(os.path.join(AQUI,OUT,k+'.mp3')); print(k,'ok')
asyncio.run(main())
