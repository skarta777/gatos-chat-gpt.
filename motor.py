import json, re, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET

def render(plan, rules):
    color = rules.get(plan['estilo'])
    if not isinstance(color,str) or not re.fullmatch('#[0-9a-fA-F]{6}',color):
        raise ValueError('Estilo pendiente de aprobación')
    title = plan['titulo']
    if not isinstance(title,str) or not 1 <= len(title.strip()) <= 28 or not title.isprintable():
        raise ValueError('Revisar título')
    root = ET.Element('svg', xmlns='http://www.w3.org/2000/svg', viewBox='0 0 720 300')
    ET.SubElement(root,'rect',width='720',height='300',rx='28',fill='#10182c')
    ET.SubElement(root,'text',x='40',y='135',fill='white',style='font: bold 32px sans-serif').text = title
    dot = ET.SubElement(root,'circle',cx='50',cy='210',r='12',fill=color)
    ET.SubElement(dot,'animate',attributeName='cx',values='50;670;50',dur='4s',repeatCount='indefinite')
    data = ET.tostring(root, encoding='utf-8')
    check = ET.fromstring(data)
    if check.find('{*}text').text != title or check.find('{*}circle').get('fill') != color:
        raise ValueError('Datos inconsistentes')
    return data

def run(base=Path('.')):
    rules = json.loads((base/'ordenes.json').read_text(encoding='utf8'))
    output = Path(tempfile.mkdtemp(prefix='lote-',dir=base))
    def worker(path):
        try:
            data = render(json.loads(path.read_text(encoding='utf8')),rules)
            (output/(path.stem+'.svg')).write_bytes(data)
            return path.name, 'ok'
        except Exception as err:
            return path.name, str(err)
    with ThreadPoolExecutor(max_workers=8) as pool:
        log = dict(pool.map(worker,sorted((base/'cola').glob('*.json'))))
    questions = {k:v for k,v in log.items() if v!='ok'}
    for name, obj in [('registro',log),('dudas',questions)]:
        (output/(name+'.json')).write_text(json.dumps(obj,indent=2,ensure_ascii=False),encoding='utf8')
    print(output,log)
    return questions

if __name__=='__main__':
    raise SystemExit(bool(run()))
