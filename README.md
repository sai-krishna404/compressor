# Image Compressor

A small Python utility that compresses images down to a target file size (default **100 KB**) while keeping the highest possible quality.

## How it works

For each image, the script:

1. Binary-searches the best JPEG quality level that fits under the target size.
2. If even the lowest quality is too large, progressively resizes the image (down to 90% each pass) and retries.
3. Saves the result as an optimized JPEG.

All logic lives in [`comp.py`](comp.py).

## Requirements

- Python 3.10+
- [Pillow](https://pypi.org/project/Pillow/)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Drop your images into the `input/` folder (`.jpg`, `.jpeg`, `.png`, `.webp`).
2. Run:

```bash
python comp.py
```

3. Enter a target size in KB when prompted (press Enter to accept the default of `100`).
4. Compressed images appear in `compressed_images/` as `<name>_compressed.jpg`.

## Example output

```
Found 4 image(s)

✓ photo1.png -> 98.42 KB
✓ photo2.jpeg -> 99.87 KB

Done!
Compressed images saved in 'compressed_images'
```

## Notes

- Transparent images (RGBA/P) are flattened to RGB, since the output is JPEG.
- Very small images are capped at quality `1` rather than being resized further.

## License

Released under the [MIT License](LICENSE).
