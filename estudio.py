from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import perf_counter
from xml.etree import ElementTree as ET
import json, re, tempfile
import jardin, lago, escena
from formas import svg
from salida import export, verify

def sequence(plan,workers=8):
    name=plan['escena']
    if name=='jardin':
        if not all(re.fullmatch('#[0-9a-fA-F]{6}',plan[k]) for k in ('cielo','alas')):
            raise ValueError('Color inválido')
        states=[jardin.estado(i/24) for i in range(144)]
        layers=jardin.capas(plan)
        def build(fn):
            return [fn(s) for s in states]
    elif name=='lago':
        layers=[lago.vista,lago.actor,lago.salto,lago.frente]
        build=lago.layer
    elif name=='merienda':
        layers=[escena.fondo,escena.cara,escena.manos,escena.fx]
        build=escena.layer
    else:
        raise ValueError('Escena pendiente de diseño')
    with ThreadPoolExecutor(max_workers=workers) as pool:
        frames=[svg(''.join(parts)).encode() for parts in zip(*pool.map(build,layers))]
    if len(frames)!=144 or len(set(frames))<100:
        raise ValueError('Secuencia incompleta o estática')
    for frame in frames:
        ET.fromstring(frame)
    return frames

def run(plan,workers=8):
    if plan['escena']=='bruma':
        from bruma.motor import run as vertical
        return vertical(plan,workers)
    start=perf_counter()
    frames=sequence(plan,workers)
    info={'plan':plan,'svg_s':round(perf_counter()-start,4)}
    out=Path(tempfile.mkdtemp(prefix='lote-',dir='.'))
    path=out/'video.mp4'
    info.update(export(frames,path,workers))
    info['cambio_maximo']=verify(path,144)
    info['total_s']=round(perf_counter()-start,4)
    (out/'informe.json').write_text(json.dumps(info,indent=2))
    print(out,info)
    return out

if __name__=='__main__':
    run(json.loads(Path('plan.json').read_text()))
