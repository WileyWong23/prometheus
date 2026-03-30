#!/usr/bin/env python3
"""
创建数据库和默认管理员用户
"""

import sys
import os
sys.path.append('.')
from app import create_app, db
from app.models import User
from config import config

def main():
    app = create_app(config['development'])
    
    with app.app_context():
        # 创建数据库表
        try:
            db.create_all()
            print('✅ 数据库表创建成功')
        except Exception as e:
            print(f'❌ 数据库表创建失败: {e}')
            return
        
        # 检查管理员用户
        admin_user = User.query.filter_by(username='admin').first()
        if admin_user:
            print(f'✅ 管理员用户已存在: {admin_user.username}')
            print(f'📧 邮箱: {admin_user.email}')
            
            # 测试密码
            if admin_user.check_password('admin123'):
                print('✅ 密码验证成功')
            else:
                print('❌ 密码验证失败，重新设置密码...')
                admin_user.set_password('admin123')
                db.session.commit()
                print('✅ 密码已重置')
        else:
            print('📝 创建默认管理员用户...')
            
            # 创建默认管理员
            new_admin = User(
                username='admin',
                email='admin@prometheus.com',
                role='admin'
            )
            new_admin.set_password('admin123')
            db.session.add(new_admin)
            db.session.commit()
            print('✅ 默认管理员用户已创建成功')
            
            # 验证密码
            test_user = User.query.filter_by(username='admin').first()
            if test_user and test_user.check_password('admin123'):
                print('✅ 密码验证成功')
            else:
                print('❌ 密码验证失败')

if __name__ == '__main__':
    main()