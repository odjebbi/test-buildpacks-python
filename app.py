from flask import Flask, render_template, jsonify
import os
import platform
import sys

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'test-buildpacks-python'
    }), 200

@app.route('/api/info')
def info():
    return jsonify({
        'app': 'Test Buildpacks Python App',
        'version': '1.0.0',
        'buildTool': 'Cloud Native Buildpacks',
        'python_version': sys.version,
        'platform': platform.platform(),
        'architecture': platform.machine()
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)