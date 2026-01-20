import os
from moviepy import VideoFileClip, AudioFileClip

def convert_media(input_path: str, output_format: str, is_video: bool = True) -> str:
    """
    Converts video or audio to the specified format.
    
    Args:
        input_path (str): Path to source file.
        output_format (str): Target extension (e.g. 'mp4', 'mp3').
        is_video (bool): True if video, False if audio.
        
    Returns:
        str: Path to the converted file.
    """
    try:
        directory = os.path.dirname(input_path)
        filename = os.path.splitext(os.path.basename(input_path))[0]
        # Ensure format has dot ? No, usage usually is just extension string
        output_filename = f"{filename}_converted.{output_format.lower()}"
        output_path = os.path.join(directory, output_filename)
        
        if is_video:
            clip = VideoFileClip(input_path)
            # Basic write, presets can be added later
            # For mp3 from video, we extract audio
            if output_format.lower() == 'mp3':
                clip.audio.write_audiofile(output_path)
            elif output_format.lower() == 'gif':
                clip.write_gif(output_path)
            else:
                clip.write_videofile(output_path, codec="libx264" if output_format.lower() == "mp4" else None)
            clip.close()
        else:
            # Audio conversion
            clip = AudioFileClip(input_path)
            clip.write_audiofile(output_path)
            clip.close()
            
        return output_path
        
    except Exception as e:
        raise Exception(f"Error converting media: {str(e)}")
