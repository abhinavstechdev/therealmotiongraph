"""Synthesize each cue locally, leaving enough time for its consonants."""
from pathlib import Path
import os, subprocess, wave, hashlib, json
import numpy as np
from imageio_ffmpeg import get_ffmpeg_exe
FF = get_ffmpeg_exe()
MODEL = Path(os.environ.get('REEL_MOTION_MODELS', Path.home()/'.cache/reel-motion'))
SR=48000

def write_wav(path, audio, rate=SR):
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,rate,0,'NONE','not compressed'))
        f.writeframes((np.clip(audio,-1,1)*32767).astype('<i2').tobytes())

def fit(x, duration):
    # Resample, then adjust tempo with pitch preservation.
    tempo=len(x)/24000/duration
    if not .70 <= tempo <= 1.40:
        raise ValueError(f'Clip needs {tempo:.2f}x speed. Adjust line length or pace.')
    run=subprocess.run([FF,'-loglevel','error','-f','f32le','-ar','24000','-i','-',
        '-af',f'atempo={tempo:.6f},aresample={SR}','-f','f32le','-'],
        input=x.astype('<f4').tobytes(),stdout=subprocess.PIPE,check=True)
    samples=np.frombuffer(run.stdout,'<f4').copy()
    # Correct the few milliseconds of atempo rounding with a tiny linear resample.
    return np.interp(np.linspace(0,len(samples)-1,round(duration*SR)),np.arange(len(samples)),samples)

def effects(length, pace, preset='editorial'):
    # Non-musical transients only. The opening impact and spring follow the spin.
    out=np.zeros(length)
    rng=np.random.default_rng(17)
    def put(f,x):
        start=round(f*SR/(60*pace))
        n=min(len(x),length-start)
        out[start:start+n]+=x[:n]
    t=np.arange(int(SR*.27))/SR
    put(0,.21*np.sin(2*np.pi*(48*t+2.6*(1-np.exp(-50*t))))*np.exp(-19*t))
    whooshes={'editorial':[(125,.54,.085),(189,.30,.035),(335,.78,.072)],
              'orbit':[(132,.55,.068),(318,.55,.068)],
              'cutout':[(143,.3,.075),(332,.3,.075)]}
    for f,length_s,gain in whooshes[preset]:
        t=np.arange(round(SR*length_s/pace))/SR
        wind=np.convolve(rng.normal(size=len(t)),np.ones(32)/np.sqrt(32),'same')
        put(f,gain*wind*np.sin(np.pi*t/t[-1])**4)
    t=np.arange(round(SR*.43))/SR
    freq=330+300*np.sin(2*np.pi*5*t-1.2)*np.exp(-7*t)+260*np.exp(-16*t)
    if preset=='cutout':
        for f in (14,28,43,164,193,222,353,382,411):
            t=np.arange(int(SR*.055))/SR
            put(f,.155*rng.normal(size=len(t))*np.exp(-135*t))
    if preset=='editorial':put(161,.125*np.sin(np.cumsum(freq)*2*np.pi/SR)*np.exp(-11*t)*(1-np.exp(-500*t)))
    return out

def synth(job, style, dest, frames, cache):
    from kokoro_onnx import Kokoro
    cache.mkdir(parents=True,exist_ok=True)
    rate=style['pace']
    narrator=None
    voice=style['voice']
    mix=np.zeros(frames*800)
    for text,(a,b) in zip(job['narration'],[(.073,2.39),(2.46,5.46),(5.53,9.70)],strict=True):
        key=hashlib.sha256(json.dumps([text,voice,rate,1.18,'v1']).encode()).hexdigest()
        saved=cache/(key+'.npy')
        if not saved.exists():
            if narrator is None:
                narrator=Kokoro(str(MODEL/'kokoro-v1.0.int8.onnx'),str(MODEL/'voices-v1.0.bin'))
            raw,sr=narrator.create(text,voice=voice,speed=1.18,clause_pause=.055,
                                   lang='en-gb' if voice.startswith('b') else 'en-us')
            assert sr==24000
            audible=np.flatnonzero(abs(raw)>.003)
            raw=raw[max(0,audible[0]-450):audible[-1]+1250]
            np.save(saved,raw)
        raw=np.load(saved,allow_pickle=False)
        # Give a short line some air instead of forcing an unnaturally slow read.
        span=(b-a)/rate
        if len(raw)/24000 < span*.70:
            span=len(raw)/24000/.86
        x=fit(raw,span)
        x*=.151/max(.001,np.sqrt(np.mean(x*x)))
        x[:160]*=np.linspace(0,1,160)
        x[-420:]*=np.linspace(1,0,420)
        start=round(a/rate*SR)
        mix[start:start+len(x)]=x
    write_wav(dest.with_suffix('.voice.wav'),np.tanh(mix))
    temp=cache/(dest.stem+'-premix.wav')
    write_wav(temp,np.tanh(mix+effects(len(mix),rate,job.get('preset','editorial'))*style['fx']))
    subprocess.run([FF,'-loglevel','error','-y','-i',str(temp),'-af',
        f'pan=stereo|c0=c0|c1=c0,loudnorm=I=-14.3:TP=-1.6:LRA=6,aresample=48000,apad,atrim=end_sample={frames*800}',
        str(dest.with_suffix('.mix.wav'))],check=True)

