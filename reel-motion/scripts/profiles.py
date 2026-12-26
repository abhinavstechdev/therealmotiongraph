"""Local, versioned rendering defaults. One transaction per approval or rollback."""
import argparse, datetime, hashlib, json, os, re, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets'
DEFAULT = json.loads((ASSETS / 'brains.json').read_text('utf8'))['style']
STATE = Path(os.environ.get('REEL_MOTION_STATE', Path.home()/'.codex'/'reel-motion'))
LIMITS = {'weight':(450,850),'serif_weight':(400,800),'float':(0,2),
          'shadow':(0,.4),'grid':(0,2),'fx':(0,2),'pace':(.65,1.3),
          'title_lift':(0,1.6),'closeup':(.85,1.12)}

def validate(s):
    if set(s) != set(DEFAULT):
        raise ValueError(f'Unknown or missing options: {set(s)^set(DEFAULT)}')
    if not re.fullmatch('#[a-fA-F0-9]{6}',s['accent']) or not re.fullmatch('[ab][fm]_[a-z]+',s['voice']):
        raise ValueError('Expected #RRGGBB and an English Kokoro voice')
    for k,(lo,hi) in LIMITS.items():
        if type(s[k]) not in (int,float) or not lo <= s[k] <= hi:
            raise ValueError(f'{k} must be within {lo}..{hi}')
    return s

def digest(file):
    with Path(file).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')

CATALOG=json.loads((ASSETS/'presets.json').read_text('utf8'))

def preset_id(name):
    if name not in CATALOG:
        raise ValueError(f"Unknown preset {name!r}. Choose from {', '.join(CATALOG)}")
    return name

def selected():
    path=STATE/'selected.txt'
    saved=path.read_text('utf8').strip() if path.exists() else None
    return saved if saved in CATALOG else 'editorial'

def select(name):
    STATE.mkdir(exist_ok=True,parents=True)
    tmp=STATE/f'selected-{os.getpid()}.tmp'
    tmp.write_text(preset_id(name),'utf8')
    tmp.replace(STATE/'selected.txt')

def connect(preset='editorial'):
    preset_id(preset)
    factory=validate({**DEFAULT,**CATALOG[preset]['defaults']})
    filename='profiles.sqlite3' if preset=='editorial' else preset+'.sqlite3'
    STATE.mkdir(exist_ok=True,parents=True)
    db=sqlite3.connect(STATE/filename,timeout=15)
    db.create_function('preset',0,lambda:preset)
    db.executescript("""
        CREATE TABLE IF NOT EXISTS versions(id INTEGER PRIMARY KEY,parent INTEGER,
            time TEXT,settings TEXT,feedback TEXT,clip TEXT,hash TEXT);
        CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY,at TEXT,action TEXT,target INTEGER);
    """)
    with db:
        db.execute("INSERT OR IGNORE INTO versions VALUES(0,NULL,?,?,?,NULL,NULL)",
                   (now(),json.dumps(factory),'Initial measured preset' if preset=='editorial' else 'Initial '+preset+' preset'))
        db.execute("INSERT OR IGNORE INTO events VALUES(0,?,'init',0)",(now(),))
    return db

def current(db):
    return db.execute('SELECT target FROM events ORDER BY id DESC LIMIT 1').fetchone()[0]

def read(db, number=None):
    number=current(db) if number is None else number
    row=db.execute('SELECT settings FROM versions WHERE id=?',(number,)).fetchone()
    if not row:
        raise ValueError('No such revision')
    return validate(json.loads(row[0]))

def approve(db,path,feedback,only=None):
    path=Path(path).resolve(strict=True)
    if not path.name.endswith('.render.json') or not feedback.strip():
        raise ValueError('Supply a render receipt and the actual approval')
    receipt=json.loads(path.read_text('utf8'))
    clip=path.with_name(path.name[:-12]+'.mp4')
    if receipt['clip']!=clip.name or digest(clip)!=receipt['sha256']:
        raise ValueError('Video missing or changed since render')
    if receipt.get('preset','editorial')!=db.execute('select preset()').fetchone()[0]:
        raise ValueError('This render belongs to a different preset')
    recipe=validate(receipt['style'])
    with db:
        db.execute('BEGIN IMMEDIATE')
        parent=current(db)
        style=read(db,parent)
        fields=only or list(recipe)
        if receipt.get('audio')=='user-supplied':
            fields=[k for k in fields if k not in ('voice','fx')]
            if not fields:
                raise ValueError('Source audio has no local voice or effects settings')
        style.update({k:recipe[k] for k in fields})
        validate(style)
        version=db.execute('INSERT INTO versions(parent,time,settings,feedback,clip,hash) VALUES(?,?,?,?,?,?)',
            (parent,now(),json.dumps(style),feedback,str(clip),receipt['sha256'])).lastrowid
        db.execute("INSERT INTO events(at,action,target) VALUES(?,'approve',?)",(now(),version))
    return version

def restore(db,number=None):
    with db:
        db.execute('BEGIN IMMEDIATE')
        if number is None:
            number=db.execute('SELECT parent FROM versions WHERE id=?',(current(db),)).fetchone()[0]
        if number is None:
            raise ValueError('Already at the initial preset')
        read(db,number)
        db.execute("INSERT INTO events(at,action,target) VALUES(?,'rollback',?)",(now(),number))
    return number

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='action',required=True)
    sub.add_parser('status')
    sub.add_parser('history')
    a=sub.add_parser('approve')
    a.add_argument('receipt',type=Path)
    a.add_argument('--feedback',required=True)
    a.add_argument('--only',nargs='+',choices=list(DEFAULT))
    sub.add_parser('rollback').add_argument('number',nargs='?',type=int)
    for command in ('status','history','rollback'):
        sub.choices[command].add_argument('--preset',choices=CATALOG)
    args=parser.parse_args()
    if args.action=='approve':
        name=json.loads(args.receipt.read_text(encoding='utf8')).get('preset','editorial')
    else:
        name=args.preset or selected()
    db=connect(name)
    if args.action=='approve':
        approve(db,args.receipt,args.feedback,args.only)
    elif args.action=='rollback':
        restore(db,args.number)
    elif args.action=='history':
        for r in db.execute('SELECT id,parent,time,feedback,clip FROM versions ORDER BY id'):
            print(json.dumps(r))
        print('Actions',db.execute('SELECT at,action,target FROM events ORDER BY id').fetchall())
    print(json.dumps({'preset':name,'active':current(db),'style':read(db)},indent=2))
