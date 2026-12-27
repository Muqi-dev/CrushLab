"""CrushLab weekly batch generation on Kaggle free GPU.
Model: Wan 2.2 TI2V-5B (open source, Apache 2.0, no watermark).
Run in a Kaggle notebook with GPU T4 + Internet ON.
First run: set TEST_ONLY=True to make 1 test video and check quality/time.
"""
import json, os, time

TEST_ONLY = True  # pehle 1 test, quality pass ho to False
OBJECTS_FILE = "objects.json"  # upload config/objects.json as Kaggle dataset/input

def main():
    import torch
    from diffusers import WanPipeline
    from diffusers.utils import export_to_video

    cfg = json.load(open(OBJECTS_FILE))
    objects = cfg["objects_week_1"][:1] if TEST_ONLY else cfg["objects_week_1"]
    pipe = WanPipeline.from_pretrained(
        "Wan-AI/Wan2.2-TI2V-5B-Diffusers", torch_dtype=torch.bfloat16
    )
    pipe.to("cuda")
    pipe.enable_model_cpu_offload()
    os.makedirs("output", exist_ok=True)
    for i, obj in enumerate(objects, 1):
        t0 = time.time()
        prompt = cfg["master_prompt"].format(object=obj)
        frames = pipe(prompt=prompt, height=1280, width=720,
                      num_frames=121, guidance_scale=5.0).frames[0]
        out = f"output/{i:02d}-{obj.replace(' ', '-')}.mp4"
        export_to_video(frames, out, fps=24)
        print(out, "seconds:", round(time.time() - t0))

if __name__ == "__main__":
    main()
