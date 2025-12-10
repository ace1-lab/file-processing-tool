from flask import Blueprint, render_template, request, redirect, url_for, send_file, flash
from werkzeug.datastructures import FileStorage
import io


bp = Blueprint('main', __name__)


# We will inject `file_service` into this module after app creation.
file_service = None


@bp.route('/')
def index():
    return render_template('index.html')


@bp.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        f: FileStorage = request.files.get('file')
        if not f:
            flash('No file provided', 'danger')
            return redirect(url_for('main.upload'))
        try:
            rec = file_service.save_file(f)
            flash(f'Uploaded {rec.filename}', 'success')
            return redirect(url_for('main.files'))
        except Exception as e:
            flash(str(e), 'danger')
            return redirect(url_for('main.upload'))
    return render_template('index.html')


@bp.route('/files')
def files():
    records = file_service.list_files()
    return render_template('files.html', files=records)


@bp.route('/download/<int:file_id>')
def download(file_id):
    path = file_service.get_file_path(file_id)
    rec = file_service.repo.get(file_id)
    if not path or not rec:
        flash('File not found', 'danger')
        return redirect(url_for('main.files'))
    return send_file(path, as_attachment=True, download_name=rec.filename)


@bp.route('/delete/<int:file_id>', methods=['POST'])
def delete(file_id):
    ok = file_service.delete_file(file_id)
    if ok:
        flash('Deleted', 'success')
    else:
        flash('Not found', 'danger')
    return redirect(url_for('main.files'))


@bp.route('/process/<int:file_id>')
def process(file_id):
    try:
        wc = file_service.word_count(file_id)
        flash(f'Word count: {wc}', 'info')
    except Exception as e:
        flash(str(e), 'danger')
    return redirect(url_for('main.files'))
