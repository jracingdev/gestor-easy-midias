# Gera a narração (edge-tts pt-BR-AntonioNeural +6%) do vídeo "Prévia de NF-e e NFS-e". No PC: py -3.14 gerar.py
import asyncio, json, os, edge_tts
AQUI=os.path.dirname(os.path.abspath(__file__))
async def main():
    os.makedirs(os.path.join(AQUI,'narracao'),exist_ok=True)
    for k,t in json.load(open(os.path.join(AQUI,'narracao-voz.json'),encoding='utf-8')):
        await edge_tts.Communicate(t,'pt-BR-AntonioNeural',rate='+6%').save(os.path.join(AQUI,'narracao',k+'.mp3')); print(k,'ok',flush=True)
asyncio.run(main())
