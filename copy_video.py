#!/usr/bin/env python3
"""
复制背景视频文件到前端静态资源目录
"""

import shutil
import os

def copy_video():
    source = "e:/workspace/prometheus/docs/background.mp4"
    destination = "e:/workspace/prometheus/frontend/public/background.mp4"
    
    # 确保目标目录存在
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    
    try:
        shutil.copy2(source, destination)
        print(f"✅ 视频文件已复制: {source} -> {destination}")
        return True
    except Exception as e:
        print(f"❌ 复制失败: {e}")
        return False

if __name__ == "__main__":
    copy_video()