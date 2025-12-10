"""File validation service following SRP"""

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'md', 'csv'}


class FileValidator:
    """Single responsibility: Validate file types"""
    
    def __init__(self, allowed_extensions=None):
        self.allowed_extensions = allowed_extensions or ALLOWED_EXTENSIONS
    
    def is_allowed(self, filename: str) -> bool:
        """Check if file extension is allowed"""
        if not filename or '.' not in filename:
            return False
        extension = filename.rsplit('.', 1)[1].lower()
        return extension in self.allowed_extensions
    
    def get_extension(self, filename: str) -> str:
        """Extract file extension"""
        if '.' not in filename:
            return ''
        return filename.rsplit('.', 1)[1].lower()

