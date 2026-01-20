import os
from PIL import Image

def convert_image(input_path: str, output_format: str) -> str:
    """
    Converts an image to the specified format.
    
    Args:
        input_path (str): Path to the source image.
        output_format (str): Target format (without dot, e.g., 'png').
        
    Returns:
        str: Path to the converted file.
    """
    try:
        img = Image.open(input_path)
        
        # Handle transparency for formats that don't support it (like JPEG)
        if output_format.lower() in ['jpg', 'jpeg'] and img.mode in ('RGBA', 'LA'):
            background = Image.new(img.mode[:-1], img.size, (255, 255, 255))
            background.paste(img, img.split()[-1])
            img = background
        elif output_format.lower() in ['jpg', 'jpeg'] and img.mode != 'RGB':
            img = img.convert('RGB')
            
        # Construct output path
        directory = os.path.dirname(input_path)
        filename = os.path.splitext(os.path.basename(input_path))[0]
        output_filename = f"{filename}_converted.{output_format.lower()}"
        output_path = os.path.join(directory, output_filename)
        
        # Save
        # Pillow format mapping if needed, usually extension is enough but let's be safe
        img.save(output_path)
        return output_path
        
    except Exception as e:
        raise Exception(f"Error converting image: {str(e)}")
