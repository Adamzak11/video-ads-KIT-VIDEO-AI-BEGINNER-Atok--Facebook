import subprocess
D='/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work/'
exec(open(D+'edl.py').read())
fc=[]
for i,s in enumerate(SEGS):
    d=s['b']-s['a']
    fc.append(f"[{s['scene']-1}:v]trim={s['a']}:{s['b']},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,fps=30,setsar=1[v{i}]")
    fc.append(f"[{s['scene']-1}:a]atrim={s['a']}:{s['b']},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.015,afade=t=out:st={d-0.02:.3f}:d=0.02[a{i}]")
fc.append("".join(f"[v{i}][a{i}]" for i in range(len(SEGS)))+f"concat=n={len(SEGS)}:v=1:a=1[v][a]")
open(D+'fc.txt','w').write(";\n".join(fc))
ins=sum([['-i',FILES[k]] for k in (1,2,3,4)],[])
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex_script',D+'fc.txt','-map','[v]','-c:v','libx264','-crf','14','-preset','fast',D+'base.mp4','-map','[a]','-c:a','pcm_s16le',D+'voice.wav'],check=True)
print("TOTAL",TOTAL)
