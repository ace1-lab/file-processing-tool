"""Service interfaces following Dependency Inversion Principle"""
from abc import ABC, abstractmethod
from werkzeug.datastructures import FileStorage


class IFileService(ABC):
    """Interface for file service operations"""
    
    @abstractmethod
    def save_file(self, uploaded_file: FileStorage):
        """Save uploaded file"""
        pass
    
    @abstractmethod
    def list_files(self):
        """List all files"""
        pass
    
    @abstractmethod
    def get_file_path(self, file_id: int) -> str:
        """Get file path by ID"""
        pass
    
    @abstractmethod
    def delete_file(self, file_id: int) -> bool:
        """Delete file by ID"""
        pass
    
    @abstractmethod
    def word_count(self, file_id: int) -> int:
        """Count words in file"""
        pass

