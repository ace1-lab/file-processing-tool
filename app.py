from flask import Flask
from config import Config
from models import db
from repositories import IFileRepository, SqlAlchemyFileRepository
from services import FileProcessingService
import controllers as controllers_module


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # initialize extensions
    db.init_app(app)

    # create uploads folder
    import os
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    # Dependency Injection - using abstraction (DIP)
    # In production, you might use a DI container
    repo: IFileRepository = SqlAlchemyFileRepository()
    file_service = FileProcessingService(repo, app.config['UPLOAD_FOLDER'])

    # Inject service into controllers using Flask's g or app context
    # Store in app config for access in controllers
    app.config['file_service'] = file_service
    
    # Also keep module-level for backward compatibility
    controllers_module.file_service = file_service

    # register blueprints
    app.register_blueprint(controllers_module.bp)

    # create DB tables
    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
