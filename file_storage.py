"""File storage service following SRP"""
import os
import uuid
from werkzeug.utils import secure_filename
from models import FileRecord


class FileStorageService:
    """Single responsibility: Handle file storage operations"""
    
    def __init__(self, upload_folder: str):
        self.upload_folder = upload_folder
        os.makedirs(upload_folder, exist_ok=True)
    
    def save_uploaded_file(self, uploaded_file, filename: str) -> tuple[str, str]:
        """
        Save uploaded file to disk
        Returns: (stored_name, file_path)
        """
        stored_name = f"{uuid.uuid4().hex}_{filename}"
        path = os.path.join(self.upload_folder, stored_name)
        uploaded_file.save(path)
        return stored_name, path
    
    def get_file_path(self, stored_name: str) -> str:
        """Get full path for stored file"""
        return os.path.join(self.upload_folder, stored_name)
    
    def delete_file(self, stored_name: str) -> bool:
        """Delete file from disk"""
        path = self.get_file_path(stored_name)
        try:
            if os.path.exists(path):
                os.remove(path)
                return True
            return False
        except Exception as e:
            print(f"Error deleting file: {e}")
            return False

