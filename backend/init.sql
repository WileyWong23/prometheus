-- Prometheus 数据库初始化脚本

-- 创建扩展（如果需要）
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 设置时区
SET timezone = 'UTC';

-- 创建默认管理员用户（如果不存在）
INSERT INTO users (id, username, email, password_hash, role, created_at, updated_at)
SELECT 
    uuid_generate_v4(),
    'admin',
    'admin@prometheus.com',
    '$2b$12$LQv3c1yqBWVHADV0F7YfOe6u6z0Z5Q5J5Z5Z5Z5Z5Z5Z5Z5Z5Z5Z', -- 默认密码: admin123
    'admin',
    NOW(),
    NOW()
WHERE NOT EXISTS (
    SELECT 1 FROM users WHERE username = 'admin'
);

-- 插入示例影集数据
INSERT INTO albums (id, name, description, cover_image_url, theme, is_public, created_by, created_at, updated_at)
SELECT 
    uuid_generate_v4(),
    '星空摄影',
    '银河与星轨的壮丽景象，记录宇宙的无限魅力',
    '/api/placeholder/400/300',
    'space',
    true,
    (SELECT id FROM users WHERE username = 'admin'),
    NOW(),
    NOW()
WHERE NOT EXISTS (
    SELECT 1 FROM albums WHERE name = '星空摄影'
);

INSERT INTO albums (id, name, description, cover_image_url, theme, is_public, created_by, created_at, updated_at)
SELECT 
    uuid_generate_v4(),
    '城市夜景',
    '都市繁华的灯光秀，展现现代城市的魅力',
    '/api/placeholder/400/300',
    'urban',
    true,
    (SELECT id FROM users WHERE username = 'admin'),
    NOW(),
    NOW()
WHERE NOT EXISTS (
    SELECT 1 FROM albums WHERE name = '城市夜景'
);

-- 插入示例文章数据
INSERT INTO articles (id, title, content, content_type, summary, author_id, status, is_featured, created_at, updated_at, published_at)
SELECT 
    uuid_generate_v4(),
    '欢迎来到 Prometheus',
    '# 欢迎来到 Prometheus\n\n这是一个基于太空主题的个人网站，用于展示摄影作品和技术文章。',
    'markdown',
    '欢迎来到我的个人空间，这里将记录我的创作和思考',
    (SELECT id FROM users WHERE username = 'admin'),
    'published',
    true,
    NOW(),
    NOW(),
    NOW()
WHERE NOT EXISTS (
    SELECT 1 FROM articles WHERE title = '欢迎来到 Prometheus'
);

-- 插入系统设置
INSERT INTO settings (id, key, value, description, created_at, updated_at)
VALUES 
    (uuid_generate_v4(), 'site_name', 'Prometheus', '网站名称', NOW(), NOW()),
    (uuid_generate_v4(), 'site_description', '太空主题个人网站', '网站描述', NOW(), NOW()),
    (uuid_generate_v4(), 'theme', 'dark', '默认主题', NOW(), NOW()),
    (uuid_generate_v4(), 'allow_registration', 'false', '是否允许用户注册', NOW(), NOW()),
    (uuid_generate_v4(), 'comment_approval', 'true', '评论是否需要审核', NOW(), NOW())
ON CONFLICT (key) DO NOTHING;