from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Comment, Article, Album, User, db
from datetime import datetime

bp = Blueprint('comments', __name__, url_prefix='/api/comments')

# 获取评论列表
@bp.route('/', methods=['GET'])
def get_comments():
    try:
        article_id = request.args.get('article_id', type=int)
        album_id = request.args.get('album_id', type=int)
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        if not article_id and not album_id:
            return jsonify({
                'code': 400,
                'message': '需要提供文章ID或影集ID',
                'data': None
            }), 400
        
        query = Comment.query.filter_by(is_approved=True)
        
        if article_id:
            query = query.filter_by(article_id=article_id)
        elif album_id:
            query = query.filter_by(album_id=album_id)
        
        comments = query.order_by(Comment.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        comment_list = []
        for comment in comments.items:
            comment_data = {
                'id': comment.id,
                'content': comment.content,
                'author_name': comment.author_name,
                'author_email': comment.author_email,
                'author_avatar': comment.author_avatar,
                'parent_id': comment.parent_id,
                'created_at': comment.created_at.isoformat(),
                'replies': []
            }
            
            # 获取回复评论
            if comment.replies:
                for reply in comment.replies:
                    if reply.is_approved:
                        reply_data = {
                            'id': reply.id,
                            'content': reply.content,
                            'author_name': reply.author_name,
                            'author_email': reply.author_email,
                            'author_avatar': reply.author_avatar,
                            'created_at': reply.created_at.isoformat()
                        }
                        comment_data['replies'].append(reply_data)
            
            comment_list.append(comment_data)
        
        return jsonify({
            'code': 200,
            'message': '获取评论列表成功',
            'data': {
                'comments': comment_list,
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': comments.total,
                    'pages': comments.pages
                }
            }
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取评论列表失败: {str(e)}',
            'data': None
        }), 500

# 提交评论
@bp.route('/', methods=['POST'])
def create_comment():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        content = data.get('content')
        author_name = data.get('author_name')
        author_email = data.get('author_email')
        article_id = data.get('article_id', type=int)
        album_id = data.get('album_id', type=int)
        parent_id = data.get('parent_id', type=int)
        
        if not content or not author_name:
            return jsonify({
                'code': 400,
                'message': '评论内容和作者名称不能为空',
                'data': None
            }), 400
        
        if not article_id and not album_id:
            return jsonify({
                'code': 400,
                'message': '需要提供文章ID或影集ID',
                'data': None
            }), 400
        
        # 验证文章或影集是否存在
        if article_id:
            article = Article.query.get(article_id)
            if not article or not article.is_published:
                return jsonify({
                    'code': 404,
                    'message': '文章不存在',
                    'data': None
                }), 404
        
        if album_id:
            album = Album.query.get(album_id)
            if not album or not album.is_published:
                return jsonify({
                    'code': 404,
                    'message': '影集不存在',
                    'data': None
                }), 404
        
        # 验证父评论是否存在
        if parent_id:
            parent_comment = Comment.query.get(parent_id)
            if not parent_comment:
                return jsonify({
                    'code': 404,
                    'message': '父评论不存在',
                    'data': None
                }), 404
        
        comment = Comment(
            content=content,
            author_name=author_name,
            author_email=author_email,
            article_id=article_id,
            album_id=album_id,
            parent_id=parent_id,
            is_approved=True  # 开发环境默认通过审核
        )
        
        db.session.add(comment)
        db.session.commit()
        
        return jsonify({
            'code': 201,
            'message': '评论提交成功，等待审核',
            'data': {
                'id': comment.id,
                'content': comment.content,
                'author_name': comment.author_name
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'提交评论失败: {str(e)}',
            'data': None
        }), 500

# 删除评论（需要登录）
@bp.route('/<int:comment_id>', methods=['DELETE'])
@jwt_required()
def delete_comment(comment_id):
    try:
        comment = Comment.query.get_or_404(comment_id)
        
        # 删除所有回复评论
        Comment.query.filter_by(parent_id=comment_id).delete()
        
        db.session.delete(comment)
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '删除评论成功',
            'data': None
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'删除评论失败: {str(e)}',
            'data': None
        }), 500

# 审核评论（需要登录）
@bp.route('/<int:comment_id>/approve', methods=['PUT'])
@jwt_required()
def approve_comment(comment_id):
    try:
        comment = Comment.query.get_or_404(comment_id)
        
        comment.is_approved = True
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '审核评论成功',
            'data': {
                'id': comment.id,
                'is_approved': comment.is_approved
            }
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'审核评论失败: {str(e)}',
            'data': None
        }), 500

# 获取待审核评论（需要登录）
@bp.route('/pending', methods=['GET'])
@jwt_required()
def get_pending_comments():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        comments = Comment.query.filter_by(is_approved=False).order_by(
            Comment.created_at.desc()
        ).paginate(page=page, per_page=per_page, error_out=False)
        
        comment_list = []
        for comment in comments.items:
            comment_data = {
                'id': comment.id,
                'content': comment.content,
                'author_name': comment.author_name,
                'author_email': comment.author_email,
                'article_id': comment.article_id,
                'album_id': comment.album_id,
                'created_at': comment.created_at.isoformat()
            }
            
            if comment.article:
                comment_data['article_title'] = comment.article.title
            if comment.album:
                comment_data['album_title'] = comment.album.title
            
            comment_list.append(comment_data)
        
        return jsonify({
            'code': 200,
            'message': '获取待审核评论成功',
            'data': {
                'comments': comment_list,
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': comments.total,
                    'pages': comments.pages
                }
            }
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取待审核评论失败: {str(e)}',
            'data': None
        }), 500