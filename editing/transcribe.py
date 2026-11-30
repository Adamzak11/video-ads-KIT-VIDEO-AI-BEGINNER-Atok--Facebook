import sys, json
from faster_whisper import WhisperModel
import subprocess, numpy as np
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
m = WhisperModel("small", device="cpu", compute_type="int8")
U="/root/.claude/uploads/37d72c8a-7ab4-520d-b964-1ae28a17451d/"
files={1:"2b1b24d9-Elderly_man_speaking_at_desk_9d3fa371_1080p_1.mp4",2:"c9181f9d-Older_man_explaining_learning_ma__916dd49c_1080p_2.mp4",3:"91bdf620-Man_promoting_video_package_c9c3b985_1080p_3.mp4",4:"8022c7e0-Elderly_man_gesturing_at_desk_49a53da3_4.mp4"}
out={}
for k,f in files.items():
    segs,_=m.transcribe(load(U+f), language="ms", word_timestamps=True, vad_filter=False)
    ws=[]
    for s in segs:
        for w in s.words: ws.append([round(w.start,2),round(w.end,2),w.word.strip()])
    out[k]=ws
    print(k, " ".join(f"{w[2]}[{w[0]}-{w[1]}]" for w in ws), flush=True)
json.dump(out,open("words.json","w"))
