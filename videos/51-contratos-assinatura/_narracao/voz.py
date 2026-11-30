# Monta narracao-voz.json (texto falado) a partir de narracao.json, com as pronúncias aprovadas.
import json,re,os
AQUI=os.path.dirname(os.path.abspath(__file__))
def voz(t):
    t=t.replace('erp.gestoreasy.com.br','erp ponto gestorízi ponto com ponto bê érre').replace('Gestor Easy','Gestor Ízi')
    t=re.sub(r'\bCPF\b','cê pê éfe',t); t=re.sub(r'\bPDF\b','pê dê éfe',t); t=re.sub(r'\bIP\b','í pê',t)
    t=re.sub(r'\bCB 300\b','cê bê trezentas',t)
    return t
out=[[k,voz(t)] for k,t in json.load(open(os.path.join(AQUI,'narracao.json'),encoding='utf-8'))]
json.dump(out,open(os.path.join(AQUI,'narracao-voz.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('narracao-voz.json ok')
