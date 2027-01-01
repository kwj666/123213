from pathlib import Path
import base64,json
root=Path(__file__).parent
samples={}
for path in sorted(root.glob('*.mp3')):
 m=(int(path.stem[-1])+1)*12+dict(C=0,Ds=3,Fs=6,A=9)[path.stem[:-1]]
 samples[m]=base64.b64encode(path.read_bytes()).decode()
assert len(samples)==17
dest=root.parent/'\u7434\u5c7f\u94a2\u7434.html'
dest.write_text((root/'page.txt').read_text(encoding='utf-8-sig').replace('/*SAMPLES*/{}',json.dumps(samples)),encoding='utf-8')
print(dest.absolute(),dest.stat().st_size)
