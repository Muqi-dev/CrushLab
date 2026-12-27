"""Join the week's crush clips into one compilation (ffmpeg concat).
Usage: python make_compilation.py clip1.mp4 clip2.mp4 ... -o compilation.mp4
"""
import subprocess, sys, tempfile, os

def main():
    args = sys.argv[1:]
    out = "compilation.mp4"
    if "-o" in args:
        i = args.index("-o"); out = args[i + 1]; args = args[:i]
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
        for clip in args:
            f.write(f"file '{os.path.abspath(clip)}'\n")
        lst = f.name
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", out], check=True)
    print("wrote", out)

if __name__ == "__main__":
    main()
