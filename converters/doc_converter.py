import os
import pypdf

def convert_document(input_path: str, output_format: str) -> str:
    """
    Converts documents using multiple methods depending on availability.
    
    Args:
        input_path (str): Path to source document.
        output_format (str): Target format (e.g., 'docx', 'pdf', 'html', 'txt').
        
    Returns:
        str: Path to the converted file.
    """
    try:
        directory = os.path.dirname(input_path)
        filename = os.path.splitext(os.path.basename(input_path))[0]
        output_filename = f"{filename}_converted.{output_format.lower()}"
        output_path = os.path.join(directory, output_filename)
        
        input_ext = os.path.splitext(input_path)[1].lower()
        
        # Special handling for PDF to TXT conversion
        if input_ext == '.pdf' and output_format.lower() == 'txt':
            return convert_pdf_to_txt(input_path, output_path)
        
        # Try pypandoc for other conversions
        try:
            import pypandoc
            
            extra_args = []
            if output_format.lower() == 'pdf':
                # PDF conversion often requires a pdf engine
                pass 
            
            pypandoc.convert_file(
                input_path, 
                output_format.lower(), 
                outputfile=output_path,
                extra_args=extra_args
            )
            
            return output_path
            
        except OSError:
            raise Exception("Pandoc not found. Please install Pandoc on your system for document conversions.")
        
    except Exception as e:
        raise Exception(f"Error converting document: {str(e)}")


def convert_pdf_to_txt(input_path: str, output_path: str) -> str:
    """
    Converts PDF to TXT using PyPDF2.
    
    Args:
        input_path (str): Path to source PDF.
        output_path (str): Path to output TXT file.
        
    Returns:
        str: Path to the converted file.
    """
    try:
        reader = pypdf.PdfReader(input_path)
        text_content = []
        
        for page in reader.pages:
            text_content.append(page.extract_text())
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n\n'.join(text_content))
        
        return output_path
        
    except Exception as e:
        raise Exception(f"Error converting PDF to TXT: {str(e)}")
