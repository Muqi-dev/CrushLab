"""Add crush ASMR sound + join two crushes. Pure ffmpeg, no Muse, no cost."""
import subprocess, sys, os
def run(cmd): subprocess.run(cmd, check=True)
def add_sound(src, dst):
    # procedural crush: filtered noise burst timed to press descent
    run(["ffmpeg","-y","-i",src,"-f","lavfi","-i",
         "anoisesrc=d=5:c=brown:a=0.9,lowpass=f=900,afade=t=in:st=0.8:d=1.2,afade=t=out:st=3.4:d=1.4,volume=1.6",
         "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-shortest",dst])
def join(a,b,dst):
    run(["ffmpeg","-y","-i",a,"-i",b,"-filter_complex",
         "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]","-map","[v]","-map","[a]",dst])
if __name__=="__main__":
    os.makedirs("edited",exist_ok=True)
    for f in sys.argv[1:]:
        add_sound(f, "edited/"+os.path.basename(f)); print("edited",f)
