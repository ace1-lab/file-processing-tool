from abc import ABC, abstractmethod
from typing import List


class IFileProcessor(ABC):
    """Interface for file processors following Strategy Pattern"""
    
    @abstractmethod
    def can_process(self, extension: str) -> bool:
        """Check if this processor can handle the file type"""
        pass
    
    @abstractmethod
    def extract_text(self, file_path: str) -> str:
        """Extract text from file"""
        pass


class TextFileProcessor(IFileProcessor):
    """Processor for plain text files"""
    
    def can_process(self, extension: str) -> bool:
        return extension.lower() in ['txt', 'md', 'csv']
    
    def extract_text(self, file_path: str) -> str:
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except Exception as e:
            raise ValueError(f'Error reading text file: {str(e)}')


class PDFFileProcessor(IFileProcessor):
    """Processor for PDF files"""
    
    def can_process(self, extension: str) -> bool:
        return extension.lower() == 'pdf'
    
    def extract_text(self, file_path: str) -> str:
        try:
            from PyPDF2 import PdfReader
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + " "
            return text
        except Exception as e:
            raise ValueError(f'Error reading PDF: {str(e)}')


class FileProcessorFactory:
    """Factory to get appropriate processor for file type"""
    
    def __init__(self):
        self._processors: List[IFileProcessor] = [
            PDFFileProcessor(),
            TextFileProcessor()
        ]
    
    def get_processor(self, extension: str) -> IFileProcessor:
        """Get processor for given file extension"""
        for processor in self._processors:
            if processor.can_process(extension):
                return processor
        raise ValueError(f'No processor available for extension: {extension}')

