# Image Resizer Tool

A comprehensive image resizing and conversion tool with both GUI and command-line interfaces.
An interactive GUI-based Image Resizer Tool that allows users to batch resize and convert images while maintaining quality. It supports customizable dimensions, output formats, quality settings, and provides a preview of images before processing.

## Features

### GUI Version (enhanced_resizer.py)
- **User-friendly interface** with tkinter
- **Preview functionality** to see first image before processing
- **Maintain aspect ratio** option
- **Multiple output formats** (JPEG, PNG, BMP, GIF, TIFF)
- **Quality settings** for JPEG output
- **Progress bar** for batch processing
- **Error handling** with informative messages

### Command Line Version (batch_resizer.py)
- **Batch processing** from command line
- **Flexible options** for width, height, format, and quality
- **Aspect ratio maintenance** (optional)
- **Multiple format support**
- **Quality control** for JPEG output



## Installation

1. Install Python 3.6 or higher
2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### GUI Version
```bash
python enhanced_resizer.py
```

### Command Line Version
```bash
# Basic usage
python batch_resizer.py --input ./input_folder --output ./output_folder --width 800 --height 600

# Advanced usage
python batch_resizer.py --input ./input_folder --output ./output_folder --width 1200 --height 800 --format PNG --quality 95 --no-aspect
```

### Simple GUI Version
```bash
python resizer_app.py
```

## Supported Formats

- **Input**: PNG, JPG, JPEG, BMP, GIF, TIFF, TIF
- **Output**: JPEG, PNG, BMP, GIF, TIFF

## Folder Structure

```
task-7/
├── resizer_app.py          # Simple GUI version
├── enhanced_resizer.py     # Advanced GUI version
├── batch_resizer.py        # Command line version
├── requirements.txt        # Dependencies
├── README.md              # This file
├── input_folder/          # Place input images here
└── output_folder/         # Resized images will be saved here
└── resizer_app.gif        # Output gif
```

## Examples

![Demo](resizer_app.gif)

### GUI Usage
1. Run `python enhanced_resizer.py`
2. Select input folder containing images
3. Select output folder for resized images
4. Set desired width and height
5. Choose output format and quality
6. Click "Resize All Images"

### Command Line Usage
```bash
# Resize all images to 800x600 maintaining aspect ratio
python batch_resizer.py --input ./input_folder --output ./output_folder --width 800 --height 600

# Resize to exact dimensions with PNG format
python batch_resizer.py --input ./input_folder --output ./output_folder --width 1024 --height 768 --format PNG --no-aspect

# High quality JPEG output
python batch_resizer.py --input ./input_folder --output ./output_folder --width 1920 --height 1080 --format JPEG --quality 95
```

## Tips

- **Maintain aspect ratio** to avoid image distortion
- **Preview** the first image before processing all
- **Quality 85-95** is good for JPEG without significant file size increase
- **PNG** format is best for graphics with transparency
- **JPEG** format is best for photographs

## Troubleshooting

- Ensure input folder exists and contains valid image files
- Check that output folder has write permissions
- For large images, consider reducing quality to manage file size
- If processing fails, check image file integrity
