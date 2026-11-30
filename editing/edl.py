U="/root/.claude/uploads/37d72c8a-7ab4-520d-b964-1ae28a17451d/"
FILES={1:U+"531a36e5-Grandfather_speaking_about_AI_video_10f01395_1080p_1.1.mp4",2:U+"c9181f9d-Older_man_explaining_learning_ma__916dd49c_1080p_2.mp4",3:U+"91bdf620-Man_promoting_video_package_c9c3b985_1080p_3.mp4",4:U+"8022c7e0-Elderly_man_gesturing_at_desk_49a53da3_4.mp4"}
REC=U+"25640101-ScreenRecording_11-30-2026_15-14-45_1.mp4"
IMG_BOX=U+"dae58f2e-image.png"; IMG_EBOOK=U+"1134b43d-image.jpg"; IMG_FB=U+"19cf3a90-image.jpg"
# keep segments (scene, src_in, src_out) -> silences cut
KEEP=[(1,0.50,1.80),(1,2.08,3.33),(1,3.62,5.54),(1,5.86,9.34),
      (2,0.62,3.84),(2,4.20,6.08),(2,6.48,9.66),
      (3,0.00,4.14),(3,4.40,9.66),
      (4,0.55,3.46),(4,4.12,4.82),(4,5.45,8.04)]
SEGS=[]; t=0
for sc,a,b in KEEP:
    SEGS.append(dict(scene=sc,a=a,b=b,o=t)); t+=b-a
TOTAL=t
def m(scene,ts):
    """map source time in scene -> output time (snaps into next kept segment)"""
    for s in SEGS:
        if s['scene']!=scene: continue
        if ts<s['a']: return s['o']
        if ts<=s['b']: return s['o']+ts-s['a']
    last=[s for s in SEGS if s['scene']==scene][-1]
    return last['o']+last['b']-last['a']
