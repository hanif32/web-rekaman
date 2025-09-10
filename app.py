from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import os
import speech_recognition as sr

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['UPLOAD_FOLDER'] = 'recordings'

# Ensure the recordings directory exists
if not os.path.exists(app.config['UPLOAD_FOLDER']):
    os.makedirs(app.config['UPLOAD_FOLDER'])

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Speech recognition endpoint
@app.route('/recognize', methods=['POST'])
def recognize():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()
    recognizer.pause_threshold = 3

    hasil = ""
    status = ""

    with mic as source:
        try:
            rekaman = recognizer.listen(source, timeout=5)
            hasil = recognizer.recognize_google(rekaman, language="id-ID")
            status = "success"
        except sr.UnknownValueError:
            status = "error"
            hasil = "Tidak bisa mengerti apa yang kamu katakan."
        except sr.WaitTimeoutError:
            status = "error"
            hasil = "Tidak ada suara yang terdeteksi."
        except Exception as e:
            status = "error"
            hasil = f"Terjadi kesalahan: {e}"

    return {'status': status, 'result': hasil}

# Save text to a file
@app.route('/save', methods=['POST'])
def save():
    text = request.form.get('text')
    if text:
        filename = request.form.get('filename', 'output.txt')
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, 'w') as file:
            file.write(text)
        return {'status': 'success', 'message': 'File berhasil disimpan.'}
    else:
        return {'status': 'error', 'message': 'Tidak ada teks untuk disimpan.'}

# List recordings
@app.route('/recordings')
def list_recordings():
    files = os.listdir(app.config['UPLOAD_FOLDER'])
    return render_template('recordings.html', files=files)

# Download a recording
@app.route('/recordings/<filename>')
def download_recording(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# Delete a recording
@app.route('/delete/<filename>', methods=['POST'])
def delete_recording(filename):
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        flash(f'File {filename} berhasil dihapus', 'success')
    else:
        flash(f'File {filename} tidak ditemukan', 'error')
    return redirect(url_for('list_recordings'))

if __name__ == '__main__':
    app.run(debug=True)