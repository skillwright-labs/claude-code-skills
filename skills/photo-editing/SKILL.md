---
name: photo-editing
description: Edit and batch-process photos with code and editing apps, covering exposure, white balance, color grading, cropping and aspect ratios, resizing for web and print, background removal, retouching guidance, watermarks, metadata, and format conversion, with Python (Pillow, OpenCV), ImageMagick, and step-by-step help for Lightroom, Photoshop, GIMP, Photopea or Snapseed. Use when someone wants to fix, enhance, resize, convert or batch-edit photos, or learn how to edit a photo in a specific app.
---

# Photo Editing

## Principles

- **Never overwrite originals.** Write edits to a new folder or filename; keep RAW/originals untouched.
- Edit in order: crop/straighten → exposure → white balance → contrast/tone curve → color → local adjustments → sharpening/noise → export.
- Small adjustments look natural; check on a second screen or phone.
- Ethics: don't help create deceptive edits of real people (fake evidence, misleading news images, explicit edits of real people). Disclose substantial manipulation where context requires (journalism, contests, product listings).

## 1. Ask

What's wrong or wanted (too dark, wrong colors, crooked, background), destination (Instagram, website, print, marketplace listing), the app or tools they have, and how many photos (one, or a batch).

## 2. Common fixes (app-agnostic)

- **Too dark/bright**: exposure first, then recover highlights / lift shadows.
- **Wrong colors**: white balance (temperature/tint) or click a neutral gray/white with the eyedropper.
- **Flat**: add contrast or an S-curve; clarity/texture sparingly.
- **Crooked**: straighten the horizon or verticals; crop to the destination ratio.
- **Noisy (low light)**: denoise before sharpening; AI denoise in Lightroom / similar tools if available.
- **Portrait retouch**: remove temporary blemishes, keep skin texture; avoid changing body shape.

## 3. Sizes and formats

- Web: long edge ~1600–2560 px, sRGB, JPEG quality ~80–85 or WebP/AVIF for smaller files.
- Instagram: 1080 px wide; 4:5 (1080×1350) or 3:4 (1080×1440) portrait, 1:1 square, 1.91:1 (1080×566) landscape; check current specs since platforms change.
- Print: 300 ppi at the print size (8×10 in → 2400×3000 px); export in the lab's requested color profile.
- PNG for graphics/transparency; JPEG/WebP for photos; keep a lossless master (TIFF/PSD) for heavy edits.
- Strip location (GPS) metadata before posting publicly if privacy matters.

## 4. Batch with Python (Pillow)

```python
from pathlib import Path
from PIL import Image, ImageOps, ImageEnhance

src, out = Path("photos"), Path("edited"); out.mkdir(exist_ok=True)
for p in [f for f in src.iterdir() if f.suffix.lower() in {".jpg", ".jpeg"}]:  # also matches .JPG
    src_im = Image.open(p)
    icc = src_im.info.get("icc_profile")                # keep color profile (iPhone photos are Display P3)
    im = ImageOps.exif_transpose(src_im)                 # respect camera rotation
    im = ImageEnhance.Brightness(im).enhance(1.08)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im.thumbnail((2048, 2048))                           # long edge max 2048, keeps ratio
    im.convert("RGB").save(out / p.name, quality=85, optimize=True, icc_profile=icc)  # drops EXIF/GPS; ICC kept explicitly
```

## 5. ImageMagick one-liners

```bash
magick input.jpg -resize "1600x1600>" -quality 85 output.jpg      # shrink only if larger
mkdir -p out && magick mogrify -path out -resize "1080x1080^" -gravity center -extent 1080x1080 *.jpg  # square crop, batch
magick input.png -fuzz 10% -transparent white output.png         # simple white-background removal
magick input.jpg -auto-orient -strip output.jpg                  # remove metadata (rotate first; -strip also drops the ICC profile, so wide-gamut colors may shift)
```
Keep the quotes around geometry like `"1600x1600>"` and `"1080x1080^"`: unquoted, `>` is a redirect in PowerShell and `^` is an escape character in cmd. (ImageMagick 6 uses `convert`/`mogrify` without the `magick` prefix.)

Background removal for complex subjects: use a segmentation tool (e.g. the `rembg` Python package, or the remove-background feature in the user's app) rather than color keying.

## 6. App walkthroughs

Give numbered click-paths for the user's app and version (e.g. Lightroom: Develop → Basic panel → White Balance eyedropper; GIMP: Colors → Curves). If unsure of a menu location in their version, say so and describe what to look for.
