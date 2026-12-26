"""One-time local TTS model installation. No text or audio is uploaded."""
from urllib.request import urlopen
from shutil import copyfileobj
from profiles import digest
from sound import MODEL

FILES={
    'kokoro-v1.0.int8.onnx':'6e742170d309016e5891a994e1ce1559c702a2ccd0075e67ef7157974f6406cb',
    'voices-v1.0.bin':'bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d'
}
if __name__=='__main__':
    MODEL.mkdir(parents=True,exist_ok=True)
    for name,expected in FILES.items():
        target=MODEL/name
        if not target.exists():
            temp=target.with_suffix('.download')
            url='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'+name
            with urlopen(url,timeout=90) as src, temp.open('wb') as out:
                copyfileobj(src,out)
            if digest(temp)!=expected: raise ValueError(f'Checksum mismatch: {temp}')
            temp.replace(target)
        if digest(target)!=expected:raise ValueError(f'Check existing model: {target}')
        print('Verified',target)
