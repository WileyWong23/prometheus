from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from config import Config
import os

db = SQLAlchemy()

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # 初始化扩展
    db.init_app(app)
    
    # 启用CORS
    CORS(app)
    
    # 注册蓝图
    try:
        from app.routes import main, auth, albums, articles, comments, upload
        app.register_blueprint(main.bp)
        app.register_blueprint(auth.bp)
        app.register_blueprint(albums.bp)
        app.register_blueprint(articles.bp)
        app.register_blueprint(comments.bp)
        app.register_blueprint(upload.bp)
    except ImportError as e:
        print(f"Warning: Some routes not available: {e}")
    
    # 创建数据库表
    with app.app_context():
        db.create_all()
    
    return app

from app import models