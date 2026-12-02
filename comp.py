from PIL import Image
from io import BytesIO
import os
import glob

DEFAULT_TARGET_KB = 100


def get_size_kb(img, quality):
    buffer = BytesIO()

    img.save(
        buffer,
        format="JPEG",
        quality=quality,
        optimize=True
    )

    return len(buffer.getvalue()) / 1024


def compress_image(input_path, output_path, target_kb):
    img = Image.open(input_path)

    if img.mode in ("RGBA", "P"):
        img = img.convert("RGB")

    current_img = img.copy()

    while True:

        low = 1
        high = 95
        best_quality = 1

        while low <= high:
            quality = (low + high) // 2

            size_kb = get_size_kb(
                current_img,
                quality
            )

            if size_kb <= target_kb:
                best_quality = quality
                low = quality + 1
            else:
                high = quality - 1

        final_size = get_size_kb(
            current_img,
            best_quality
        )

        if final_size <= target_kb:
            current_img.save(
                output_path,
                format="JPEG",
                quality=best_quality,
                optimize=True
            )

            return round(final_size, 2)

        width, height = current_img.size

        new_width = int(width * 0.9)
        new_height = int(height * 0.9)

        if new_width < 100 or new_height < 100:
            current_img.save(
                output_path,
                format="JPEG",
                quality=1,
                optimize=True
            )

            final_size = os.path.getsize(output_path) / 1024
            return round(final_size, 2)

        current_img = current_img.resize(
            (new_width, new_height),
            Image.LANCZOS
        )


def get_target_kb():
    while True:
        raw = input(f"Target in KB [{DEFAULT_TARGET_KB}]: ").strip()
        if not raw:
            return DEFAULT_TARGET_KB
        try:
            target = float(raw)
            if target > 0:
                return target
        except ValueError:
            pass
        print("Please enter a positive number.")


def main():
    input_folder = "input"
    output_folder = "compressed_images"

    target_kb = get_target_kb()

    os.makedirs(output_folder, exist_ok=True)

    image_extensions = [
        "*.jpg",
        "*.jpeg",
        "*.png",
        "*.webp",
        "*.JPG",
        "*.JPEG",
        "*.PNG",
        "*.WEBP"
    ]

    image_files = []

    for ext in image_extensions:
        image_files.extend(
            glob.glob(
                os.path.join(
                    input_folder,
                    ext
                )
            )
        )

    if not image_files:
        print("No images found in input folder.")
        return

    print(f"Found {len(image_files)} image(s)\n")

    for image_path in image_files:

        filename = os.path.basename(image_path)
        name = os.path.splitext(filename)[0]

        output_path = os.path.join(
            output_folder,
            f"{name}_compressed.jpg"
        )

        size = compress_image(
            image_path,
            output_path,
            target_kb
        )

        print(
            f"✓ {filename} -> {size} KB"
        )

    print("\nDone!")
    print(
        f"Compressed images saved in '{output_folder}'"
    )


if __name__ == "__main__":
    main()
