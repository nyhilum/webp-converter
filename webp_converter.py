#!/usr/bin/env python
"""
webp image converter script

downloads a webp image from a URL and converts it to either:
- gif if the webp image is animated
- png if the webp image is static

Usage:
    python webp_converter.py <url>

Requirements:
    - Pillow (PIL)
    - requests
"""

import argparse
import os
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlparse

import requests
from PIL import Image


def download_image(url: str, output_path: str) -> bool:
    try:
        print(f"Downloading image from: {url}")
        response = requests.get(url, stream=True)
        response.raise_for_status()
        
        with open(output_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        print(f"Downloaded to: {output_path}")
        return True
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
        return False


def is_animated_webp(image_path: str) -> bool:
    try:
        with Image.open(image_path) as img:
            if hasattr(img, 'n_frames'):
                return img.n_frames > 1
            else:
                # fallback method for older pillow versions
                try:
                    img.seek(1)
                    return True
                except EOFError:
                    return False
    except Exception as e:
        print(f"Error checking if image is animated: {e}")
        return False


def convert_webp_to_gif(input_path: str, output_path: str) -> bool:
    try:
        print(f"converting animated webp to gif: {output_path}")

        with Image.open(input_path) as img:
            frames = []
            durations = []
            
            # extract all frames
            for frame_num in range(img.n_frames):
                img.seek(frame_num)
                frame = img.copy()
                frames.append(frame)
                
                # get frame duration (in milliseconds)
                duration = img.info.get('duration', 100)
                durations.append(duration)
            
            frames[0].save(
                output_path,
                format='GIF',
                save_all=True,
                append_images=frames[1:],
                duration=durations,
                loop=0
            )
        
        print(f"Successfully converted to gif: {output_path}")
        return True
    except Exception as e:
        print(f"Error converting to gif: {e}")
        return False


def convert_webp_to_png(input_path: str, output_path: str) -> bool:
    try:
        print(f"Converting static webp to png: {output_path}")
        
        with Image.open(input_path) as img:
            # convert to RGB if necessary (png doesn't support some webp modes)
            if img.mode in ('RGBA', 'LA'):
                png_img = img
            else:
                png_img = img.convert('RGB')

            png_img.save(output_path, format='PNG')

        print(f"Successfully converted to png: {output_path}")
        return True
    except Exception as e:
        print(f"Error converting to png: {e}")
        return False


def get_output_filename(url: str, extension: str) -> str:
    parsed_url = urlparse(url)
    original_filename = os.path.basename(parsed_url.path)
    
    name_without_ext = os.path.splitext(original_filename)[0]
    if not name_without_ext:
        name_without_ext = "downloaded_image"
    
    return f"{name_without_ext}.{extension}"


def main():
    parser = argparse.ArgumentParser(
        description="Download and convert webp images to gif (if animated) or png (if static)"
    )
    parser.add_argument("url", help="URL of the webp image to download and convert")
    parser.add_argument(
        "-o", "--output-dir", 
        default=".", 
        help="Output directory for converted images (default: current directory)"
    )
    
    args = parser.parse_args()
    
    if not args.url.startswith(('http://', 'https://')):
        print("Error: Please provide a valid HTTP/HTTPS URL")
        sys.exit(1)
    
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    with tempfile.NamedTemporaryFile(suffix='.webp', delete=False) as temp_file:
        temp_webp_path = temp_file.name
    
    try:
        if not download_image(args.url, temp_webp_path):
            sys.exit(1)
        
        try:
            with Image.open(temp_webp_path) as img:
                if img.format != 'WEBP':
                    print(f"Error: Downloaded file is not a webp image (format: {img.format})")
                    sys.exit(1)
        except Exception as e:
            print(f"Error: Cannot open downloaded file as an image: {e}")
            sys.exit(1)
        
        is_animated = is_animated_webp(temp_webp_path)
        
        if is_animated:
            output_filename = get_output_filename(args.url, "gif")
            output_path = output_dir / output_filename
            success = convert_webp_to_gif(temp_webp_path, str(output_path))
        else:
            output_filename = get_output_filename(args.url, "png")
            output_path = output_dir / output_filename
            success = convert_webp_to_png(temp_webp_path, str(output_path))
        
        if success:
            print(f"\n✅ Conversion completed successfully!")
            print(f"Output file: {output_path}")
        else:
            print("\n❌ Conversion failed!")
            sys.exit(1)
    
    finally:
        try:
            os.unlink(temp_webp_path)
        except OSError:
            pass


if __name__ == "__main__":
    main()
