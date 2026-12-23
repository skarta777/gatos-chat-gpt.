"""Aísla la cantidad de hilos manteniendo constantes los fotogramas y el codificador."""
from estudio import sequence, export, verify, Path, tempfile, json
from statistics import median

if __name__=='__main__':
    frames=sequence({'escena':'lago'})
    assert frames==sequence({'escena':'lago'},4)
    results={4:[],8:[]}
    with tempfile.TemporaryDirectory() as tmp:
        for workers in (4,8,8,4,4,8,8,4,4,8):
            path=Path(tmp)/f'{workers}.mp4'
            r=export(frames,path,workers)
            results[workers].append(r['video_s'])
        for workers,values in results.items():
            verify(Path(tmp)/f'{workers}.mp4',144)
            print(workers,values,median(values))
