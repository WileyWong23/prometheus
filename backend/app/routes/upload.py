from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from werkzeug.utils import secure_filename
import os
from datetime import datetime
from config import Config

bp = Blueprint('upload', __name__, url_prefix='/api/upload')

# 检查文件扩展名是否允许
allowed_extensions = Config.ALLOWED_EXTENSIONS

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

# 上传单个文件
@bp.route('/file', methods=['POST'])
@jwt_required()
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({
                'code': 400,
                'message': '没有选择文件',
                'data': None
            }), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({
                'code': 400,
                'message': '没有选择文件',
                'data': None
            }), 400
        
        if file and allowed_file(file.filename):
            # 生成安全的文件名
            filename = secure_filename(file.filename)
            
            # 添加时间戳防止重名
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"{timestamp}_{filename}"
            
            # 确保上传目录存在
            upload_folder = Config.UPLOAD_FOLDER
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)
            
            # 保存文件
            file_path = os.path.join(upload_folder, filename)
            file.save(file_path)
            
            # 构建文件URL
            file_url = f"/static/uploads/{filename}"
            
            return jsonify({
                'code': 200,
                'message': '文件上传成功',
                'data': {
                    'filename': filename,
                    'original_name': file.filename,
                    'url': file_url,
                    'size': os.path.getsize(file_path),
                    'uploaded_at': datetime.now().isoformat()
                }
            })
        else:
            return jsonify({
                'code': 400,
                'message': f'文件类型不允许，允许的类型: {allowed_extensions}',
                'data': None
            }), 400
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'文件上传失败: {str(e)}',
            'data': None
        }), 500

# 上传多个文件
@bp.route('/files', methods=['POST'])
@jwt_required()
def upload_files():
    try:
        if 'files' not in request.files:
            return jsonify({
                'code': 400,
                'message': '没有选择文件',
                'data': None
            }), 400
        
        files = request.files.getlist('files')
        
        if not files or files[0].filename == '':
            return jsonify({
                'code': 400,
                'message': '没有选择文件',
                'data': None
            }), 400
        
        uploaded_files = []
        
        for file in files:
            if file and allowed_file(file.filename):
                # 生成安全的文件名
                filename = secure_filename(file.filename)
                
                # 添加时间戳防止重名
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                
                # 确保上传目录存在
                upload_folder = Config.UPLOAD_FOLDER
                if not os.path.exists(upload_folder):
                    os.makedirs(upload_folder)
                
                # 保存文件
                file_path = os.path.join(upload_folder, filename)
                file.save(file_path)
                
                # 构建文件URL
                file_url = f"/static/uploads/{filename}"
                
                uploaded_files.append({
                    'filename': filename,
                    'original_name': file.filename,
                    'url': file_url,
                    'size': os.path.getsize(file_path)
                })
        
        return jsonify({
            'code': 200,
            'message': f'成功上传 {len(uploaded_files)} 个文件',
            'data': {
                'files': uploaded_files,
                'uploaded_at': datetime.now().isoformat()
            }
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'文件上传失败: {str(e)}',
            'data': None
        }), 500

# 删除文件
@bp.route('/file/<filename>', methods=['DELETE'])
@jwt_required()
def delete_file(filename):
    try:
        # 安全检查：防止路径遍历攻击
        filename = secure_filename(filename)
        
        file_path = os.path.join(Config.UPLOAD_FOLDER, filename)
        
        if os.path.exists(file_path):
            os.remove(file_path)
            return jsonify({
                'code': 200,
                'message': '文件删除成功',
                'data': None
            })
        else:
            return jsonify({
                'code': 404,
                'message': '文件不存在',
                'data': None
            }), 404
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'文件删除失败: {str(e)}',
            'data': None
        }), 500

# 获取文件列表
@bp.route('/files', methods=['GET'])
@jwt_required()
def list_files():
    try:
        upload_folder = Config.UPLOAD_FOLDER
        
        if not os.path.exists(upload_folder):
            return jsonify({
                'code': 200,
                'message': '上传目录为空',
                'data': []
            })
        
        files = []
        for filename in os.listdir(upload_folder):
            file_path = os.path.join(upload_folder, filename)
            if os.path.isfile(file_path):
                stat = os.stat(file_path)
                files.append({
                    'filename': filename,
                    'url': f"/static/uploads/{filename}",
                    'size': stat.st_size,
                    'created_at': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                    'modified_at': datetime.fromtimestamp(stat.st_mtime).isoformat()
                })
        
        # 按修改时间排序
        files.sort(key=lambda x: x['modified_at'], reverse=True)
        
        return jsonify({
            'code': 200,
            'message': '获取文件列表成功',
            'data': files
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取文件列表失败: {str(e)}',
            'data': None
        }), 500