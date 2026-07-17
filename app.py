"""
AI Instagram Video System - Web Dashboard
Flask web interface for video processing
"""
import os
import sys
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from video_processor import VideoProcessor, HookGenerator, VideoAnalytics, ContentCreator

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max

# Ensure folders exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Initialize components
processor = VideoProcessor()
hook_gen = HookGenerator()
analytics = VideoAnalytics()
creator = ContentCreator(output_dir=app.config['OUTPUT_FOLDER'])

ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ============ ROUTES ============

@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('dashboard.html')

@app.route('/api/hooks/generate', methods=['POST'])
def generate_hooks():
    """Generate viral hooks."""
    data = request.json or {}
    count = data.get('count', 10)
    category = data.get('category')
    
    hooks = hook_gen.generate_multiple(count)
    
    if category:
        hooks = [h for h in hooks if h['category'] == category]
    
    return jsonify({
        'success': True,
        'hooks': hooks
    })

@app.route('/api/video/analyze', methods=['POST'])
def analyze_video():
    """Analyze uploaded video."""
    if 'video' not in request.files:
        return jsonify({'success': False, 'error': 'No video file'}), 400
    
    file = request.files['video']
    if file.filename == '':
        return jsonify({'success': False, 'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Analyze
        info = processor.get_video_info(filepath)
        analysis = analytics.analyze_video_content(filepath)
        
        return jsonify({
            'success': True,
            'info': info,
            'analysis': analysis,
            'filename': filename
        })
    
    return jsonify({'success': False, 'error': 'Invalid file type'}), 400

@app.route('/api/video/info', methods=['POST'])
def video_info():
    """Get video info from path."""
    data = request.json
    video_path = data.get('path')
    
    if not video_path or not os.path.exists(video_path):
        return jsonify({'success': False, 'error': 'File not found'}), 400
    
    info = processor.get_video_info(video_path)
    return jsonify({'success': True, 'info': info})

@app.route('/api/viral/predict', methods=['POST'])
def predict_viral():
    """Predict viral potential."""
    data = request.json
    
    hook = data.get('hook', '')
    description = data.get('description', '')
    hashtags = data.get('hashtags', [])
    duration = float(data.get('duration', 15))
    views = int(data.get('views', 1000))
    
    result = analytics.predict_viral_potential(
        hook=hook,
        description=description,
        hashtags=hashtags,
        duration=duration,
        views=views
    )
    
    return jsonify({
        'success': True,
        'result': result
    })

@app.route('/api/content/report', methods=['GET'])
def content_report():
    """Get full content report."""
    report = creator.generate_content_report()
    return jsonify({
        'success': True,
        'report': report
    })

@app.route('/api/video/trim', methods=['POST'])
def trim_video():
    """Trim video."""
    if 'video' not in request.files:
        return jsonify({'success': False, 'error': 'No video file'}), 400
    
    file = request.files['video']
    start = float(request.form.get('start', 0))
    duration = float(request.form.get('duration', 10))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"input_{timestamp}_{filename}")
        output_filename = f"trimmed_{timestamp}_{filename}"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        file.save(input_path)
        
        processor.trim_video(input_path, output_path, start, duration)
        
        # Cleanup input
        os.remove(input_path)
        
        return jsonify({
            'success': True,
            'output': output_filename,
            'path': output_path
        })
    
    return jsonify({'success': False, 'error': 'Invalid file'}), 400

@app.route('/api/video/thumbnail', methods=['POST'])
def create_thumbnail():
    """Create thumbnail from video."""
    if 'video' not in request.files:
        return jsonify({'success': False, 'error': 'No video file'}), 400
    
    file = request.files['video']
    timestamp_pos = float(request.form.get('timestamp', 0))
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], f"input_{timestamp}_{filename}")
        output_filename = f"thumb_{timestamp}.jpg"
        output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
        file.save(input_path)
        
        processor.create_thumbnail(input_path, output_path, timestamp_pos)
        
        # Cleanup input
        os.remove(input_path)
        
        return jsonify({
            'success': True,
            'output': output_filename,
            'path': output_path
        })
    
    return jsonify({'success': False, 'error': 'Invalid file'}), 400

@app.route('/api/downloads/<path:filename>')
def download_file(filename):
    """Download processed file."""
    return send_file(os.path.join(app.config['OUTPUT_FOLDER'], filename))

# ============ MAIN ============

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
