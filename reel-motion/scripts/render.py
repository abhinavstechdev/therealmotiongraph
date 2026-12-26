"""Render a vertical comparison reel. All rasterization and speech run locally."""
import argparse, json, subprocess
from pathlib import Path
from profiles import ASSETS, ROOT, CATALOG, selected, preset_id, validate, read, digest, connect, current, now
from scene import Scene
from designs import Editorial,Poster,validate_job
from sound import synth, FF

def check(path, frames):
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(path)]))
    v,a=probe['streams']
    if (int(v['nb_frames'])!=frames or v['avg_frame_rate']!='60/1' or a['codec_type']!='audio'
        or abs(float(a['duration'])-frames/60)>.005):
        raise RuntimeError('Incorrect video frame count or audio duration')

def receipt(dest,style,art,job,num,frames,kind,preset):
    doc=dict(preset=preset,clip=dest.name,sha256=digest(dest),created=now(),style=style,
             base_version=num,frames=frames,audio=kind,art_sha256=digest(art),
             second_sha256=digest(art.parent/job['art_second']) if job.get('art_second') else None,
             track_sha256=digest(ROOT/'references'/CATALOG[preset]['blueprint']),content=job)
    dest.with_suffix('.render.json').write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n',encoding='utf8')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    parser.add_argument('--job',type=Path,required=True)
    parser.add_argument('--preset',choices=CATALOG)
    parser.add_argument('--width',type=int,choices=[360,720,1080],default=1080)
    parser.add_argument('--also-source-audio',type=Path)
    parser.add_argument('--style',type=json.loads,default={})
    args=parser.parse_args()
    jobpath=args.job
    job=json.loads(jobpath.read_text(encoding='utf-8-sig'))
    preset=preset_id(args.preset or job.get('preset') or selected())
    layout=CATALOG[preset]['layout']
    db=connect(preset)
    num=current(db)
    legacy='title' in job and 'headline' not in job
    if legacy and layout!='editorial':
        if jobpath.resolve()!=(ASSETS/'brains.json').resolve():
            raise ValueError('Add headline, idea, hook and sections to use this legacy job with another preset')
        job.update(headline='Brains',hook='Two ways of thinking',idea='Two modes of thought',sections=['System one','System two'])
        legacy=False
    if not legacy:validate_job(job)
    job['preset']=preset
    job.pop('style',None)
    style=validate({**read(db,num),**job.get('overrides',{}),**args.style})
    art=(jobpath.parent/job['art']).resolve(strict=True)
    dest=args.output.resolve()
    alt=dest.with_name(dest.stem+'-source-audio.mp4')
    if dest.suffix!='.mp4' or dest.exists() or dest.with_suffix('.render.json').exists():
        raise ValueError('Use a new .mp4 output name')
    dest.parent.mkdir(parents=True,exist_ok=True)
    frames=round(592/style['pace'])
    if args.also_source_audio and (frames!=592 or alt.exists() or not args.also_source_audio.is_file()):
        raise ValueError('Reference audio comparison requires a fresh name, the source file and original pace')
    if layout=='editorial':
        scene=(Scene if legacy else Editorial)(job,style,art,args.width)
    else:
        if layout not in ('orbit','cutout'):raise ValueError('No renderer for this layout')
        scene=Poster(job,style,art,args.width,layout)
    synth(job,style,dest,frames,dest.parent/'.speech-cache')
    tmp=dest.with_suffix('.part.mp4')
    cmd=[FF,'-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24',
         '-s',f'{scene.W}x{scene.H}','-r','60','-i','-','-i',str(dest.with_suffix('.mix.wav')),
         '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
         '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',
         '-c:v','libx264','-threads','6','-crf','16','-preset','fast',
         '-c:a','aac','-b:a','192k','-movflags','+faststart',str(tmp)]
    with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
        for n in range(frames):
            f=round(n*591/(frames-1))
            proc.stdin.write(scene.frame(f).tobytes())
            if n%100==0:print(n,'/',frames,flush=True)
        proc.stdin.close()
        if proc.wait()!=0:raise RuntimeError('Encoding failed')
    check(tmp,frames)
    tmp.replace(dest)
    receipt(dest,style,art,job,num,frames,'local',preset)
    if args.also_source_audio:
        subprocess.run([FF,'-loglevel','error','-n','-i',str(dest),'-i',str(args.also_source_audio),
             '-map','0:v','-map','1:a:0','-c','copy','-movflags','+faststart',str(alt)],check=True)
        check(alt,frames)
        receipt(alt,style,art,job,num,frames,'user-supplied',preset)
    print('Ready:',dest)

if __name__=='__main__': main()

