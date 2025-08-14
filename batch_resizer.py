#!/usr/bin/env python3
"""
Batch Image Resizer - Command Line Version
Usage: python batch_resizer.py --input ./input_folder --output ./output_folder --width 800 --height 600 --format JPEG --quality 85
"""

import argparse
import os
from PIL import Image

def resize_images(input_folder, output_folder, width, height, maintain_aspect=True, 
                 output_format='JPEG', quality=85):
    """Resize all images in input folder and save to output folder."""
    
    if not os.path.exists(input_folder):
        raise FileNotFoundError(f"Input folder '{input_folder}' does not exist")
    
    os.makedirs(output_folder, exist_ok=True)
    
    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.tif')
    image_files = [f for f in os.listdir(input_folder) 
                   if f.lower().endswith(valid_extensions)]
    
    if not image_files:
        print("No image files found in input folder")
        return
    
    print(f"Found {len(image_files)} images to process...")
    
    processed = 0
    for filename in image_files:
        try:
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)
            
            if maintain_aspect:
                img.thumbnail((width, height), Image.Resampling.LANCZOS)
                new_size = img.size
            else:
                new_size = (width, height)
                img = img.resize(new_size, Image.Resampling.LANCZOS)
            
            # Generate output filename
            base_name = os.path.splitext(filename)[0]
            output_ext = output_format.lower()
            if output_ext == 'jpeg':
                output_ext = 'jpg'
            output_filename = f"{base_name}_resized.{output_ext}"
            output_path = os.path.join(output_folder, output_filename)
            
            # Save with appropriate settings
            save_kwargs = {}
            if output_format == 'JPEG':
                save_kwargs['quality'] = quality
                save_kwargs['optimize'] = True
            
            img.save(output_path, format=output_format, **save_kwargs)
            processed += 1
            print(f"Processed: {filename} -> {output_filename}")
            
        except Exception as e:
            print(f"Error processing {filename}: {str(e)}")
    
    print(f"\nSuccessfully processed {processed} images")
    print(f"Output saved to: {output_folder}")

def main():
    parser = argparse.ArgumentParser(description='Batch resize images')
    parser.add_argument('--input', required=True, help='Input folder path')
    parser.add_argument('--output', required=True, help='Output folder path')
    parser.add_argument('--width', type=int, default=800, help='Output width (default: 800)')
    parser.add_argument('--height', type=int, default=600, help='Output height (default: 600)')
    parser.add_argument('--no-aspect', action='store_true', help='Do not maintain aspect ratio')
    parser.add_argument('--format', default='JPEG', choices=['JPEG', 'PNG', 'BMP', 'GIF', 'TIFF'], 
                       help='Output format (default: JPEG)')
    parser.add_argument('--quality', type=int, default=85, help='JPEG quality 1-100 (default: 85)')
    
    args = parser.parse_args()
    
    try:
        resize_images(
            input_folder=args.input,
            output_folder=args.output,
            width=args.width,
            height=args.height,
            maintain_aspect=not args.no_aspect,
            output_format=args.format,
            quality=args.quality
        )
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
