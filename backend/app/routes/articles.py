from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Article, ArticleTag, Tag, db
from datetime import datetime
import markdown

bp = Blueprint('articles', __name__, url_prefix='/api/articles')

# 获取所有文章
@bp.route('/', methods=['GET'])
def get_articles():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        category = request.args.get('category', '')
        
        query = Article.query.filter_by(is_published=True)
        
        if category:
            query = query.filter_by(category=category)
        
        articles = query.order_by(Article.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        article_list = []
        for article in articles.items:
            article_data = {
                'id': article.id,
                'title': article.title,
                'summary': article.summary,
                'cover_image': article.cover_image,
                'category': article.category,
                'tags': [tag.name for tag in article.tags],
                'read_count': article.read_count,
                'created_at': article.created_at.isoformat(),
                'updated_at': article.updated_at.isoformat()
            }
            article_list.append(article_data)
        
        return jsonify({
            'code': 200,
            'message': '获取文章列表成功',
            'data': {
                'articles': article_list,
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': articles.total,
                    'pages': articles.pages
                }
            }
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取文章列表失败: {str(e)}',
            'data': None
        }), 500

# 获取单个文章详情
@bp.route('/<int:article_id>', methods=['GET'])
def get_article(article_id):
    try:
        article = Article.query.get_or_404(article_id)
        
        if not article.is_published:
            return jsonify({
                'code': 404,
                'message': '文章不存在',
                'data': None
            }), 404
        
        # 增加阅读计数
        article.read_count += 1
        db.session.commit()
        
        # 转换Markdown为HTML
        content_html = markdown.markdown(article.content)
        
        article_data = {
            'id': article.id,
            'title': article.title,
            'content': article.content,
            'content_html': content_html,
            'summary': article.summary,
            'cover_image': article.cover_image,
            'category': article.category,
            'tags': [tag.name for tag in article.tags],
            'read_count': article.read_count,
            'created_at': article.created_at.isoformat(),
            'updated_at': article.updated_at.isoformat()
        }
        
        return jsonify({
            'code': 200,
            'message': '获取文章详情成功',
            'data': article_data
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取文章详情失败: {str(e)}',
            'data': None
        }), 500

# 创建文章（需要登录）
@bp.route('/', methods=['POST'])
@jwt_required()
def create_article():
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        title = data.get('title')
        content = data.get('content')
        summary = data.get('summary', '')
        category = data.get('category', '技术')
        cover_image = data.get('cover_image', '')
        tags = data.get('tags', [])
        
        if not title or not content:
            return jsonify({
                'code': 400,
                'message': '标题和内容不能为空',
                'data': None
            }), 400
        
        article = Article(
            title=title,
            content=content,
            summary=summary,
            category=category,
            cover_image=cover_image,
            is_published=True
        )
        
        # 处理标签
        for tag_name in tags:
            tag = Tag.query.filter_by(name=tag_name).first()
            if not tag:
                tag = Tag(name=tag_name)
                db.session.add(tag)
            article.tags.append(tag)
        
        db.session.add(article)
        db.session.commit()
        
        return jsonify({
            'code': 201,
            'message': '创建文章成功',
            'data': {
                'id': article.id,
                'title': article.title,
                'category': article.category,
                'tags': [tag.name for tag in article.tags]
            }
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'创建文章失败: {str(e)}',
            'data': None
        }), 500

# 更新文章（需要登录）
@bp.route('/<int:article_id>', methods=['PUT'])
@jwt_required()
def update_article(article_id):
    try:
        article = Article.query.get_or_404(article_id)
        data = request.get_json()
        
        if not data:
            return jsonify({
                'code': 400,
                'message': '请求数据不能为空',
                'data': None
            }), 400
        
        article.title = data.get('title', article.title)
        article.content = data.get('content', article.content)
        article.summary = data.get('summary', article.summary)
        article.category = data.get('category', article.category)
        article.cover_image = data.get('cover_image', article.cover_image)
        article.updated_at = datetime.utcnow()
        
        # 处理标签更新
        tags = data.get('tags', [])
        if tags:
            article.tags.clear()
            for tag_name in tags:
                tag = Tag.query.filter_by(name=tag_name).first()
                if not tag:
                    tag = Tag(name=tag_name)
                    db.session.add(tag)
                article.tags.append(tag)
        
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '更新文章成功',
            'data': {
                'id': article.id,
                'title': article.title,
                'category': article.category,
                'tags': [tag.name for tag in article.tags]
            }
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'更新文章失败: {str(e)}',
            'data': None
        }), 500

# 删除文章（需要登录）
@bp.route('/<int:article_id>', methods=['DELETE'])
@jwt_required()
def delete_article(article_id):
    try:
        article = Article.query.get_or_404(article_id)
        
        db.session.delete(article)
        db.session.commit()
        
        return jsonify({
            'code': 200,
            'message': '删除文章成功',
            'data': None
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'code': 500,
            'message': f'删除文章失败: {str(e)}',
            'data': None
        }), 500

# 获取文章分类
@bp.route('/categories', methods=['GET'])
def get_categories():
    try:
        categories = db.session.query(
            Article.category,
            db.func.count(Article.id).label('count')
        ).filter_by(is_published=True).group_by(Article.category).all()
        
        category_list = [{'name': cat[0], 'count': cat[1]} for cat in categories]
        
        return jsonify({
            'code': 200,
            'message': '获取分类列表成功',
            'data': category_list
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取分类列表失败: {str(e)}',
            'data': None
        }), 500

# 获取热门文章
@bp.route('/hot', methods=['GET'])
def get_hot_articles():
    try:
        articles = Article.query.filter_by(is_published=True).order_by(
            Article.read_count.desc()
        ).limit(5).all()
        
        article_list = []
        for article in articles:
            article_data = {
                'id': article.id,
                'title': article.title,
                'read_count': article.read_count,
                'created_at': article.created_at.isoformat()
            }
            article_list.append(article_data)
        
        return jsonify({
            'code': 200,
            'message': '获取热门文章成功',
            'data': article_list
        })
    except Exception as e:
        return jsonify({
            'code': 500,
            'message': f'获取热门文章失败: {str(e)}',
            'data': None
        }), 500