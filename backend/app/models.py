from datetime import datetime
import uuid
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    avatar_url = db.Column(db.Text)
    role = db.Column(db.String(20), default='user')  # admin/user
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    albums = db.relationship('Album', backref='creator', lazy='dynamic', cascade='all, delete-orphan')
    articles = db.relationship('Article', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'avatar_url': self.avatar_url,
            'role': self.role,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }

class Album(db.Model):
    __tablename__ = 'albums'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    cover_image_url = db.Column(db.Text)
    theme = db.Column(db.String(50))
    is_public = db.Column(db.Boolean, default=True)
    sort_order = db.Column(db.Integer, default=0)
    created_by = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    images = db.relationship('Image', backref='album', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'cover_image_url': self.cover_image_url,
            'theme': self.theme,
            'is_public': self.is_public,
            'sort_order': self.sort_order,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'image_count': self.images.count()
        }

class Image(db.Model):
    __tablename__ = 'images'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    image_url = db.Column(db.Text, nullable=False)
    thumbnail_url = db.Column(db.Text)
    album_id = db.Column(db.String(36), db.ForeignKey('albums.id'), nullable=False)
    tags = db.Column(db.JSON)  # 存储标签数组
    exif_data = db.Column(db.JSON)  # EXIF信息
    metadata = db.Column(db.JSON)  # 其他元数据
    uploader_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    uploader = db.relationship('User', backref='uploaded_images')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'image_url': self.image_url,
            'thumbnail_url': self.thumbnail_url,
            'album_id': self.album_id,
            'tags': self.tags or [],
            'exif_data': self.exif_data or {},
            'metadata': self.metadata or {},
            'uploader_id': self.uploader_id,
            'sort_order': self.sort_order,
            'created_at': self.created_at.isoformat()
        }

class Article(db.Model):
    __tablename__ = 'articles'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    content_type = db.Column(db.String(20), default='markdown')  # markdown/rich_text
    cover_image_url = db.Column(db.Text)
    summary = db.Column(db.Text)
    tags = db.Column(db.JSON)  # 存储标签数组
    author_id = db.Column(db.String(36), db.ForeignKey('users.id'), nullable=False)
    status = db.Column(db.String(20), default='draft')  # draft/published/archived
    is_featured = db.Column(db.Boolean, default=False)
    view_count = db.Column(db.Integer, default=0)
    like_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published_at = db.Column(db.DateTime)
    
    # 关系
    comments = db.relationship('Comment', backref='article', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'content_type': self.content_type,
            'cover_image_url': self.cover_image_url,
            'summary': self.summary,
            'tags': self.tags or [],
            'author_id': self.author_id,
            'status': self.status,
            'is_featured': self.is_featured,
            'view_count': self.view_count,
            'like_count': self.like_count,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'published_at': self.published_at.isoformat() if self.published_at else None
        }

class Comment(db.Model):
    __tablename__ = 'comments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    content = db.Column(db.Text, nullable=False)
    author_name = db.Column(db.String(50), nullable=False)  # 访客名称
    author_email = db.Column(db.String(100))
    author_ip = db.Column(db.String(45))  # IPv6支持
    article_id = db.Column(db.String(36), db.ForeignKey('articles.id'))
    album_id = db.Column(db.String(36), db.ForeignKey('albums.id'))
    parent_id = db.Column(db.String(36), db.ForeignKey('comments.id'))  # 回复评论
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'))  # 注册用户评论
    status = db.Column(db.String(20), default='pending')  # pending/approved/rejected
    like_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    replies = db.relationship('Comment', backref=db.backref('parent', remote_side=[id]))
    
    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content,
            'author_name': self.author_name,
            'author_email': self.author_email,
            'article_id': self.article_id,
            'album_id': self.album_id,
            'parent_id': self.parent_id,
            'user_id': self.user_id,
            'status': self.status,
            'like_count': self.like_count,
            'created_at': self.created_at.isoformat(),
            'replies': [reply.to_dict() for reply in self.replies]
        }

class Like(db.Model):
    __tablename__ = 'likes'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String(36), db.ForeignKey('users.id'))
    article_id = db.Column(db.String(36), db.ForeignKey('articles.id'))
    album_id = db.Column(db.String(36), db.ForeignKey('albums.id'))
    comment_id = db.Column(db.String(36), db.ForeignKey('comments.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 唯一约束
    __table_args__ = (
        db.UniqueConstraint('user_id', 'article_id', name='unique_user_article_like'),
        db.UniqueConstraint('user_id', 'album_id', name='unique_user_album_like'),
        db.UniqueConstraint('user_id', 'comment_id', name='unique_user_comment_like'),
    )

class Setting(db.Model):
    __tablename__ = 'settings'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    key = db.Column(db.String(100), unique=True, nullable=False)
    value = db.Column(db.Text)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'key': self.key,
            'value': self.value,
            'description': self.description
        }