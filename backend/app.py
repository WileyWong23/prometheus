#!/usr/bin/env python3
"""
Prometheus 个人网站后端入口文件
"""

import os
from app import create_app
from config import config

# 创建Flask应用
app = create_app(config['development'])

if __name__ == '__main__':
    # 开发环境运行
    app.run(
        host='0.0.0.0',
        port=8000,
        debug=True
    )