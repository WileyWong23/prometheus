from flask import Blueprint, jsonify

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    return jsonify({
        'code': 200,
        'message': 'Prometheus API Server',
        'data': {
            'name': 'Prometheus Personal Website',
            'version': '1.0.0',
            'description': '太空主题个人网站API服务',
            'endpoints': {
                'auth': '/api/auth',
                'albums': '/api/albums',
                'articles': '/api/articles',
                'comments': '/api/comments'
            }
        }
    })

@bp.route('/api/health')
def health_check():
    return jsonify({
        'code': 200,
        'message': '服务运行正常',
        'data': {
            'status': 'healthy',
            'timestamp': '2025-03-30T10:00:00Z'
        }
    })