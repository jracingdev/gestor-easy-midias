# Monta narracao-voz.json (texto falado) a partir de narracao.json. Uso: python voz.py tray=a woo=a nuvem=a wp=a
import json,re,sys,os
AQUI=os.path.dirname(os.path.abspath(__file__))
op=dict(a.split('=') for a in sys.argv[1:])
TRAY={'a':'Trêi','b':'Tray','c':'Trei'}[op.get('tray','a')]
WOO={'a':'Wu Comérce','b':'WooCommerce','c':'Uú Cômerce'}[op.get('woo','a')]
NUV={'a':'Nuvem Xópi','b':'Nuvemshop','c':'Nuvem Shóp'}[op.get('nuvem','a')]
WP={'a':'Uórd Préss','b':'WordPress'}[op.get('wp','a')]
def voz(t):
    t=t.replace('erp.gestoreasy.com.br','erp ponto gestorízi ponto com ponto bê érre').replace('Gestor Easy','Gestor Ízi')
    t=t.replace('WooCommerce',WOO).replace('Nuvemshop',NUV).replace('WordPress',WP)
    t=re.sub(r'\bTray\b',TRAY,t)
    t=re.sub(r'\bSKU\b','ésse cá ú',t); t=re.sub(r'\bAPI\b','á pê í',t); t=re.sub(r'\bERP\b','é érre pê',t)
    t=re.sub(r'\bURL\b','u érre éle',t); t=t.replace('NF-e','ene éfe é').replace('REST','Rést')
    return t
if __name__=='__main__':
    out=[[k,voz(t)] for k,t in json.load(open(os.path.join(AQUI,'narracao.json'),encoding='utf-8'))]
    json.dump(out,open(os.path.join(AQUI,'narracao-voz.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print('narracao-voz.json ok')
