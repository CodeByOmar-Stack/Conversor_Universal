import os
import shutil
import tempfile

def convert_archive(input_path: str, output_format: str) -> str:
    """
    Converts archive format (e.g. zip -> tar).
    
    Args:
        input_path (str): Path to source archive.
        output_format (str): Target format (without dot, e.g. 'zip', 'tar', 'gztar', 'bztar').
        
    Returns:
        str: Path to the converted archive.
    """
    # map output_format to shutil format
    # shutil formats: zip, tar, gztar, bztar, xztar
    format_map = {
        'zip': 'zip',
        'tar': 'tar',
        'gz': 'gztar',
        'tgz': 'gztar',
        'bz2': 'bztar',
        'xz': 'xztar'
    }
    
    shutil_format = format_map.get(output_format.lower())
    if not shutil_format:
        raise ValueError(f"Unsupported archive format: {output_format}")

    try:
        directory = os.path.dirname(input_path)
        filename = os.path.splitext(os.path.basename(input_path))[0]
        output_path_base = os.path.join(directory, f"{filename}_converted")
        
        # Create a temp dir to extract
        with tempfile.TemporaryDirectory() as temp_dir:
            shutil.unpack_archive(input_path, temp_dir)
            
            # Create new archive
            # make_archive adds the extension automatically
            output_file = shutil.make_archive(output_path_base, shutil_format, temp_dir)
            
        return output_file

    except Exception as e:
        raise Exception(f"Error converting archive: {str(e)}")
