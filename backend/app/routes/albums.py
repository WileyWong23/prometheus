from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Album, AlbumImage, db
import os
from datetime import datetime

bp = Blueprint('albums', __name__, url_prefix='/api/albums')

# 获取所有影集
@bp.route('/', methods=['GET'])
def get_albums():
    try:
        albums = Album.query.filter_by(is_published=True).order_by(Album.created_at.desc()).all()
        
        album_list = []
        for album in albums:
            album_data = {
                'id': album.id,
                'title': album.title,
                'description': album.description,
                'cover_image': album.cover_image,
                'image_count': len(album.images),
                'created_at': album.created_at.isoformat(),
                'updated_at': album.updated_at.isoformat()
            }
            album_list.append(album_data)
        
        return jsonify({
            'code': 200,
            'message': '获取影集列表成功',
            'data': album_list
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取影集列表失败: {str(e)}',
            'data': None
        }), 500

# 获取单个影集详情
@bp.route('/<int:album_id>', methods=['GET'])
def get_album(album_id):
    try:
        album = Album.query.get_or_404(album_id)
        
        if not album.is_published:
            return jsonify({
                'code': 404,
                'message': '影集不存在',
                'data': None
            }), 404
        
        images = []
        for image in album.images:
            image_data = {
                'id': image.id,
                'filename': image.filename,
                'title': image.title,
                'description': image.description,
                'url': image.url,
                'width': image.width,
                'height': image.height,
                'created_at': image.created_at.isoformat()
            }
            images.append(image_data)
        
        album_data = {
            'id': album.id,
            'title': album.title,
            'description': album.description,
            'cover_image': album.cover_image,
            'images': images,
            'created_at': album.created_at.isoformat(),
            'updated_at': album.updated_at.isoformat()
        }
        
        return jsonify({
            'code': 200,
            'message': '获取影集详情成功',
            'data': album_data
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取影集详情失败: {str(e)}',
            'data': None
        }), 500

# 创建影集（需要登录）
@bp.route('/', methods=['POST'])
@jwt_required()
def create_album():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        title = data.get('title')
        description = data.get('description', '')
        cover_image = data.get('cover_image', '')
        
        if not title:
            return jsonify({
                'code': 400,
                'message': '影集标题不能为空',
                'data': None
            }), 400
        
        album = Album(
            title=title,
            description=description,
            cover_image=cover_image,
            is_published=True
        )
        
        db.session.add(album)
        db.session.commit()
        
        return jsonify({
            'code': 201,
            'message': '创建影集成功',
            'data': {
                'id': album.id,
                'title': album.title,
                'description': album.description,
                'cover_image': album.cover_image
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'创建影集失败: {str(e)}',
            'data': None
        }), 500

# 更新影集（需要登录）
@bp.route('/<int:album_id>', methods=['PUT'])
@jwt_required()
def update_album(album_id):
    try:
        album = Album.query.get_or_404(album_id)
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        album.title = data.get('title', album.title)
        album.description = data.get('description', album.description)
        album.cover_image = data.get('cover_image', album.cover_image)
        album.updated_at = datetime.utcnow()
        
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '更新影集成功',
            'data': {
                'id': album.id,
                'title': album.title,
                'description': album.description,
                'cover_image': album.cover_image
            }
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'更新影集失败: {str(e)}',
            'data': None
        }), 500

# 删除影集（需要登录）
@bp.route('/<int:album_id>', methods=['DELETE'])
@jwt_required()
def delete_album(album_id):
    try:
        album = Album.query.get_or_404(album_id)
        
        # 删除关联的图片记录
        AlbumImage.query.filter_by(album_id=album_id).delete()
        
        db.session.delete(album)
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '删除影集成功',
            'data': None
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'删除影集失败: {str(e)}',
            'data': None
        }), 500

# 添加图片到影集（需要登录）
@bp.route('/<int:album_id>/images', methods=['POST'])
@jwt_required()
def add_image(album_id):
    try:
        album = Album.query.get_or_404(album_id)
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        filename = data.get('filename')
        title = data.get('title', '')
        description = data.get('description', '')
        url = data.get('url')
        width = data.get('width', 0)
        height = data.get('height', 0)
        
        if not filename or not url:
            return jsonify({
                'code': 400,
                'message': '文件名和URL不能为空',
                'data': None
            }), 400
        
        image = AlbumImage(
            album_id=album_id,
            filename=filename,
            title=title,
            description=description,
            url=url,
            width=width,
            height=height
        )
        
        db.session.add(image)
        db.session.commit()
        
        return jsonify({
            'code': 201,
            'message': '添加图片成功',
            'data': {
                'id': image.id,
                'filename': image.filename,
                'title': image.title,
                'url': image.url
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'添加图片失败: {str(e)}',
            'data': None
        }), 500