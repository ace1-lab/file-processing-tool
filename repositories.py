from abc import ABC, abstractmethod
from typing import Optional
from models import FileRecord, db


class IFileRepository(ABC):
    @abstractmethod
    def add(self, record: FileRecord):
        pass

    @abstractmethod
    def get(self, file_id: int) -> Optional[FileRecord]:
        pass

    @abstractmethod
    def list_all(self):
        pass

    @abstractmethod
    def delete(self, file_id: int):
        pass


class SqlAlchemyFileRepository(IFileRepository):
    def add(self, record: FileRecord):
        db.session.add(record)
        db.session.commit()
        return record

    def get(self, file_id: int) -> Optional[FileRecord]:
        return FileRecord.query.get(file_id)

    def list_all(self):
        return FileRecord.query.order_by(FileRecord.uploaded_at.desc()).all()

    def delete(self, file_id: int):
        rec = self.get(file_id)
        if rec:
            db.session.delete(rec)
            db.session.commit()
            return True
        return False
