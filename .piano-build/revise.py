from pathlib import Path
p=Path('.piano-build/page.txt')
s=p.read_text(encoding='utf-8-sig')
for a,b in [["if(!n&&i%song.unit)continue;","if(!n&&(i-atNote(i))%song.unit)continue;"],["if(!n&&i+1<stop&&song.unit===2&&song.nums[i+1])continue;","if(!n&&song.unit===2&&i+1<len&&song.nums[i+1])continue;"],["let j=i+1;while(j<len&&!song.nums[j])j++;","let j=i+1;while(j<len&&!song.nums[j])j++;"],["dotted=n&&dur===1.5","dotted=n&&dur>1&&dur%1!==0"],["#score .dense .note{border-radius:8px}","#score .dense .note{border-radius:8px}\n#score .dense .note.dotted strong:after{right:-4px;width:3px;height:3px}\n#score .dense .note.short strong:after{bottom:-1px}"],[".note.low strong:before{",".note.low strong:before{"],["if(!compact.matches)list.querySelector('.selected')?.scrollIntoView({block:'nearest'})","list.querySelector('.selected')?.scrollIntoView({block:'nearest'})"],["/4　'+s.bpm+' BPM","/4　'+s.bpm+' BPM"],["#songList{max-height:clamp(94px,calc(86dvh - 210px),495px);","#songList{max-height:clamp(94px,calc(86dvh - 210px),495px);"]]:
 if a not in s:print('Missing',a[:70])
 s=s.replace(a,b)
p.write_text(s,encoding='utf-8')
