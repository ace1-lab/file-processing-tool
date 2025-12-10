import os
from werkzeug.utils import secure_filename
from models import FileRecord
from interfaces import IFileService
from repositories import IFileRepository
from file_validator import FileValidator
from file_storage import FileStorageService
from processors import FileProcessorFactory


class FileProcessingService(IFileService):
    """
    Refactored service following SOLID principles:
    - SRP: Orchestrates operations, delegates to specialized services
    - DIP: Depends on IFileRepository abstraction
    - OCP: Uses strategy pattern for file processors
    """
    
    def __init__(self, repo: IFileRepository, upload_folder: str):
        self.repo = repo
        self.validator = FileValidator()
        self.storage = FileStorageService(upload_folder)
        self.processor_factory = FileProcessorFactory()
    
    def save_file(self, uploaded_file):
        """Save uploaded file with validation"""
        filename = secure_filename(uploaded_file.filename)
        
        if not filename or not self.validator.is_allowed(filename):
            raise ValueError('Invalid or unsupported file type')
        
        # Store file
        stored_name, path = self.storage.save_uploaded_file(uploaded_file, filename)
        
        # Create database record
        rec = FileRecord(
            filename=filename,
            stored_name=stored_name,
            content_type=uploaded_file.mimetype,
            size=os.path.getsize(path)
        )
        return self.repo.add(rec)
    
    def list_files(self):
        """List all files"""
        return self.repo.list_all()
    
    def get_file_path(self, file_id: int) -> str:
        """Get file path by ID"""
        rec = self.repo.get(file_id)
        if not rec:
            return None
        return self.storage.get_file_path(rec.stored_name)
    
    def delete_file(self, file_id: int) -> bool:
        """Delete file by ID"""
        rec = self.repo.get(file_id)
        if not rec:
            return False
        
        # Delete from storage
        self.storage.delete_file(rec.stored_name)
        
        # Delete from database
        return self.repo.delete(file_id)
    
    def word_count(self, file_id: int) -> int:
        """Count words in file using appropriate processor"""
        rec = self.repo.get(file_id)
        if not rec:
            raise ValueError('File not found')
        
        path = self.get_file_path(file_id)
        if not path or not os.path.exists(path):
            raise ValueError('File path not found')
        
        # Get file extension
        extension = self.validator.get_extension(rec.filename)
        
        # Get appropriate processor (Strategy Pattern)
        processor = self.processor_factory.get_processor(extension)
        
        # Extract text and count words
        text = processor.extract_text(path)
        words = text.split()
        return len(words)
