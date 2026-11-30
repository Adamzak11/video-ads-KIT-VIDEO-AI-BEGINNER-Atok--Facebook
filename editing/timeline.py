import json
exec(open('/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work/edl.py').read())
W=json.load(open('/tmp/claude-0/-home-user-video-ads-KIT-VIDEO-AI-BEGINNER-Atok--Facebook/37d72c8a-7ab4-520d-b964-1ae28a17451d/scratchpad/work/words.json'))
# caption text following the transcript (index-aligned with whisper words); "" merges into previous word
TXT={1:"KORANG NAK BUAT VIDEO AI? TAPI TAK TAHU CARA NAK BUAT? DAPATKAN PAKEJ PANDUAN BELAJAR NI. DALAM NI LENGKAP UNTUK BEGINNER. BASIC SAMPAI ADVANCE KORANG BELAJAR!",
     2:"KORANG AKAN BELAJAR DALAM BENTUK E-BOOK DAN VIDEO PANDUAN. SO KORANG BOLEH BELAJAR SAMPAI FAHAM. MASIH TAK FAHAM? JANGAN RISAU, GROUP SUPPORT DISEDIAKAN!",
     3:"LEPASTU, _ YANG MENARIKNYA, PAKEJ NI BAYAR SEKALI DAN BOLEH GUNA SAMPAI BILA-BILA! _ SIAP DAPAT UPDATE PERCUMA KALAU ADA PERUBAHAN CARA ATAU TUTORIAL BARU. BOLEH JANA DUIT SEMULA DENGAN JOIN JADI AFFILIATE SAYA!",
     4:"TENGOK NI HASIL STUDENT YANG BELAJAR DENGAN PAKEJ NI. PADU KAN? KALAU KORANG PUN NAK, TEKAN BUTTON BAHAGIAN BAWAH NI!"}
CH={1:[3,2,3,3,1,4,3,2,3,2],2:[3,3,3,3,3,3,2,3],3:[2,2,4,3,3,4,4,3,4,3,2],4:[2,2,2,3,2,4,2,3]}
KEY={"AI","AI?","BEGINNER.","BASIC","ADVANCE","ATOK","PAKEJ","BEGINNER!","E-BOOK","VIDEO","PANDUAN.","FAHAM.","GROUP","SUPPORT","SEKALI","BILA-BILA!","PERCUMA","JANA","DUIT","AFFILIATE","PADU","BUTTON","FAHAM?","STUDENT"}
CAPS=[]  # list of chunks: dict(start,end,words=[(text,s,e,key)])
for sc in (1,2,3,4):
    toks=TXT[sc].split(); ws=W[str(sc)]; assert len(toks)==len(ws),(sc,len(toks),len(ws))
    items=[]
    for tk,(a,b,_) in zip(toks,ws):
        a=max(a,b-0.45)  # whisper stretches word onsets after silence
        items.append([tk,m(sc,a),m(sc,b)])
    i=0
    for n in CH[sc]:
        grp=items[i:i+n]; i+=n
        words=[(t,a,b,t.strip("?!.,") in {k.strip("?!.,") for k in KEY}) for t,a,b in grp if t!="_"]
        # extend "_" timing into previous
        CAPS.append(dict(start=grp[0][1],end=grp[-1][2],words=words))
# make chunks contiguous (each chunk shows until next starts if gap small)
for c,n in zip(CAPS,CAPS[1:]):
    if n['start']-c['end']<0.6: c['end']=n['start']
CAPS[-1]['end']=TOTAL
def w(sc,word,nth=0):
    """output time of the nth occurrence of word in scene sc (start)"""
    toks=TXT[sc].split(); k=-1
    for idx,t in enumerate(toks):
        if t.strip("?!.,")==word:
            k+=1
            if k==nth:
                a,b,_=W[str(sc)][idx]; return m(sc,max(a,b-0.45))
    raise KeyError(word)
def send(sc): return [s['o']+s['b']-s['a'] for s in SEGS if s['scene']==sc][-1]
def sstart(sc): return [s['o'] for s in SEGS if s['scene']==sc][0]
# ---- overlay events (output seconds) ----
EV=dict(
 hook=(0.0,2.75),
 box=(w(1,'PAKEJ')-0.05, w(1,'BASIC')),
 beginner=(w(1,'LENGKAP'), w(1,'BASIC')),
 basic=(w(1,'BASIC'), send(1)),
 ebook=(w(2,'BENTUK'), w(2,'VIDEO')),
 panduan=(w(2,'VIDEO'), w(2,'MASIH')-0.05),
 support=(w(2,'JANGAN'), send(2)),
 list=(w(3,'PAKEJ'), send(3)),
 items=[("BAYAR SEKALI SAHAJA",w(3,'BAYAR')),("GUNA SAMPAI BILA-BILA",w(3,'SAMPAI')),("UPDATE PERCUMA",w(3,'UPDATE')),("JANA DUIT: JADI AFFILIATE",w(3,'JANA'))],
 feedback=(w(4,'TENGOK'), w(4,'KALAU')),
 padu=w(4,'PADU'),
 cta=(w(4,'KALAU'), TOTAL),
 click=w(4,'TEKAN'),
 cuts=[s['o'] for s in SEGS[1:]],
 scenes=[sstart(k) for k in (2,3,4)],
)
if __name__=="__main__":
    for c in CAPS: print(f"{c['start']:6.2f}-{c['end']:6.2f}", " ".join(("*" if k else "")+t for t,a,b,k in c['words']))
    for k,v in EV.items(): print(k,v)
