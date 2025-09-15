# WebP Image Converter

AI slop to convert `webp` to `gif` or `png`. the `p` in `webp` stands for (p)nnoying.

works for me.

## Requirements

- Python 3.6+
- `requests` library for downloading images
- `Pillow` (PIL) library for image processing

## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Usage

### Option 1: Using the Python script directly

```bash
./webp_converter.py <webp_image_url> [--output-dir <directory>]
```

### Option 2: Using the shell wrapper
installs dependencies and sets default download directory

```bash
./webp_converter.sh <webp_image_url> [output_directory]
```

## Examples

```bash
# download and convert to $HOME/Downloads directory
./webp_converter.sh https://example.com/animated.webp

# download and convert to specific directory
./webp_converter.sh https://example.com/static.webp ./converted_images

# using Python script directly with custom output directory
./webp_converter.py https://example.com/image.webp --output-dir ./converted_images
```

## Features

- ✅ Downloads WebP images from any HTTP/HTTPS URL
- ✅ Automatically detects if WebP is animated or static
- ✅ Converts animated WebP to GIF (preserving animation and timing)
- ✅ Converts static WebP to PNG (preserving transparency)
- ✅ Handles error cases gracefully
- ✅ Generates meaningful output filenames based on original URL
- ✅ Creates output directories if they don't exist
- ✅ Cleans up temporary files automatically

## Error Handling

The script handles various error conditions:
- Invalid URLs
- Network errors during download
- Non-WebP image files
- Corrupted or invalid image data
- File system errors

## Output

The script provides clear feedback about:
- Download progress
- Image type detection (animated vs static)
- Conversion process
- Final output location
- Any errors encountered
