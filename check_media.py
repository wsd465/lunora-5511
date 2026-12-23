"""Check the restored image sequence, shot ranges, audio and decoded master."""
import csv,hashlib,json,re,struct,subprocess,sys,wave
from pathlib import Path
root = Path(sys.argv[1])
ffmpeg = sys.argv[2] if len(sys.argv)>2 else 'ffmpeg'
def run(*args):
    return subprocess.run([ffmpeg,'-nostdin','-hide_banner',*map(str,args)],check=True,capture_output=True)
def require(flag, detail):
    if not flag:
        raise ValueError(detail)
print(run('-version').stdout.decode().splitlines()[0])
with (root/'shotlist.csv').open(encoding='utf-8-sig',newline='') as f:
    shots = list(csv.reader(f))[1:]
require(len(shots)==6,'shots')
for i,row in enumerate(shots):
    n=f'SH0{i+1}0'
    require(row[0]==n and list(map(int,row[2:6]))==[240*i+1,240*(i+1),10*i,10*(i+1)],n)
    for k in range(1,241):
        file=root/'04_render'/n/f'{k:04d}.png'
        with file.open('rb') as f:
            head=f.read(26)
            require(head[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>IIBB',head[16:])==(1920,1080,16,2),file)
    for j in (1,120,240):
        fn=f'{j:04d}.png'
        require((root/'08_preview/Reference'/n/fn).read_bytes()==(root/'04_render'/n/fn).read_bytes(),fn)
        require((root/'08_preview/Reproduced'/n/fn).stat().st_size>0,fn)
print('PASS 6 x 240 RGB16 PNG | 1920x1080 | 18 reference pairs')
for n in ('score','foley','mix'):
    with wave.open(str(root/'06_audio'/f'Lunora_{n}.wav'),'rb') as a:
        require((a.getnchannels(),a.getsampwidth(),a.getframerate(),a.getnframes())==(2,2,48000,2880000),n)
print('PASS 3 WAV | 48000 Hz | stereo | 16-bit | 60 s')
master=root/'07_output/Lunora_60s_1080p24.mp4'
r=run('-xerror','-i',master,'-map','0:v:0','-map','0:a:0','-f','null','-')
log=r.stderr.decode(errors='replace')
require(all(s in log for s in ['Duration: 00:01:00.00','Video: h264','1920x1080','24 fps','Audio: aac','48000 Hz, stereo']) and int(re.findall(r'frame=\s*(\d+)',log)[-1])==1440,'Decode failed')
with master.open('rb') as f:
    digest=hashlib.file_digest(f,'sha256').hexdigest()
require(digest==json.loads((root/'manifest.json').read_bytes())['video']['sha256'],'Master hash')
print('PASS decoded master | H.264/AAC | 1920x1080 | 24 fps | 1440 frames | 60 s')
print('SHA256',digest)
