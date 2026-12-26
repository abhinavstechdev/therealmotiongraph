"""Select a preset or prepare a new idea brief for Reel Motion."""
import argparse,json
from pathlib import Path
from profiles import CATALOG,selected,select,connect,current,ROOT

def main():
    ap=argparse.ArgumentParser()
    sub=ap.add_subparsers(dest='action',required=True)
    sub.add_parser('list')
    sub.add_parser('refresh')
    sub.add_parser('select').add_argument('name',choices=CATALOG)
    ideas=sub.add_parser('ideas')
    ideas.add_argument('--preset',choices=CATALOG)
    new=sub.add_parser('new')
    new.add_argument('file',type=Path)
    new.add_argument('--preset',choices=CATALOG)
    new.add_argument('--idea',required=True)
    a=ap.parse_args()
    if a.action=='refresh':
        gallery=ROOT/'gallery'
        for k,p in CATALOG.items():
            for f in (gallery/(k+'.mp4'),gallery/(k+'.jpg'),ROOT/'references'/p['blueprint']):
                if not f.is_file():ap.error('Missing '+str(f))
        html=gallery/'index.html'
        src=html.read_text('utf8')
        start=src.index('const library=')+len('const library=')
        end=src.index(';\nconst $=',start)
        payload=json.dumps(CATALOG,ensure_ascii=False).replace('<',r'\u003c')
        html.write_text(src[:start]+payload+src[end:],'utf8')
        print('Updated',html)
        return
    if a.action=='select':select(a.name)
    if a.action in ('list','select'):
        for key,meta in CATALOG.items():
            mark='*' if key==selected() else ' '
            print(f"{mark} {key} v{current(connect(key))} | {meta['origin']} | {meta['description']}")
        print('Gallery', ROOT/'gallery'/'index.html')
        return
    key=a.preset or selected()
    meta=CATALOG[key]
    if a.action=='ideas':
        print(meta['best'])
        for item in meta['ideas']:print('-',item)
        return
    if not a.idea.strip():ap.error('Supply a topic or ask Reel Motion to suggest one.')
    brief=dict(preset=key,idea=a.idea.strip(),headline='',hook='',art='hero.png',
               sections=['',''],lists=[['']*3 for _ in range(2)],narration=['']*3)
    a.file.parent.mkdir(parents=True,exist_ok=True)
    with a.file.open('x',encoding='utf8') as file:
        json.dump(brief,file,ensure_ascii=False,indent=2)
    print('Draft only. Complete copy, art and narration before rendering:',a.file.resolve())
    print('Read',ROOT/'references'/meta['blueprint'])

if __name__=='__main__':main()
