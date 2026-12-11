# Award statuette

Source for `public/media/awards/statuette-turntable.webp` (the turntable shown on award-winning posters in the Filmography).

- `statuette.py` builds the stylised statuette, its lights and camera, and renders a 48-frame transparent turntable (Cycles, GPU):
  `blender -b --factory-startup -P statuette.py -- 48` (writes `frames/f00.png`…; add `still` for one test frame `still.png`).
- `statuette.blend` is the scene the script saved.
- Pack the frames into the sprite sheet (48 frames of 144×240, side by side) with Pillow:
  ```python
  from PIL import Image
  W, H = 144, 240
  s = Image.new("RGBA", (W * 48, H))
  for i in range(48):
      s.paste(Image.open(f"frames/f{i:02d}.png").convert("RGBA").resize((W, H), Image.LANCZOS), (i * W, 0))
  s.save("../../public/media/awards/statuette-turntable.webp", quality=88, method=6)
  ```
