# Django5 学习项目

![Django](https://img.shields.io/badge/Django-5.2.8+-green.svg)
![Python](https://img.shields.io/badge/Python-3.14+-blue.svg)
![Poetry](https://img.shields.io/badge/Poetry-管理依赖-orange.svg)

一个基于 Django 5.2.8+ 的学习项目，使用 Poetry 进行依赖管理，包含多个应用模块和详细的开发文档。

## 📝 项目简介

本项目是一个Django学习和实践项目，旨在通过实际的应用开发来掌握Django框架的核心概念和最佳实践。项目采用现代化的开发工具链，使用Poetry进行依赖管理，并包含了详细的学习文档。

## 🏗️ 项目结构

```
django5/
├── README.md                   # 项目说明文档
├── pyproject.toml             # Poetry配置文件
├── manage.py                  # Django管理脚本
├── studyDjango/               # 主项目配置
│   ├── __init__.py
│   ├── settings.py           # 项目设置
│   ├── urls.py              # 主URL配置
│   ├── wsgi.py              # WSGI配置
│   └── asgi.py              # ASGI配置
├── book/                     # 图书应用
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── movie/                    # 电影应用
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
└── docs/                     # 项目文档
    ├── 利用poetry创建Django项目的全流程.md
    └── 理解Project（项目）和App（应用）的区别与关系.md
```

## 🚀 快速开始

### 环境要求

- Python 3.14+
- Poetry（用于依赖管理）

### 安装步骤

1. **克隆项目**
   ```bash
   git clone <项目地址>
   cd Django/django5
   ```

2. **安装依赖**
   ```bash
   poetry install
   ```

3. **激活虚拟环境**
   ```bash
   poetry shell
   ```

4. **运行数据库迁移**
   ```bash
   python manage.py migrate
   ```

5. **创建超级用户（可选）**
   ```bash
   python manage.py createsuperuser
   ```

6. **启动开发服务器**
   ```bash
   python manage.py runserver
   ```

7. **访问应用**
   打开浏览器访问：http://127.0.0.1:8000

## 📦 应用模块

### Book 应用
图书管理应用，用于学习Django模型、视图和模板的基本概念。

**主要功能：**
- 图书信息管理
- 图书分类
- 作者信息

### Movie 应用  
电影管理应用，用于实践Django的高级功能和最佳实践。

**主要功能：**
- 电影信息管理
- 演员和导演信息
- 评分系统

## 🛠️ 技术栈

- **后端框架：** Django 5.2.8+
- **数据库：** SQLite（开发环境）
- **依赖管理：** Poetry
- **Python版本：** 3.14+

## 📚 学习文档

项目包含详细的学习文档，位于 `docs/` 目录：

1. **[利用poetry创建Django项目的全流程.md](docs/利用poetry创建Django项目的全流程.md)**
   - Poetry环境配置
   - Django项目创建
   - 开发服务器启动和关闭
   - 常用开发命令

2. **[理解Project（项目）和App（应用）的区别与关系.md](docs/理解Project（项目）和App（应用）的区别与关系.md)**
   - Django项目架构概念
   - Project与App的关系
   - 最佳实践建议

## 🔧 开发命令

### 常用Poetry命令
```bash
# 查看虚拟环境信息
poetry env info

# 安装新依赖
poetry add <package_name>

# 安装开发依赖
poetry add --group dev <package_name>

# 查看依赖列表
poetry show

# 更新依赖
poetry update
```

### 常用Django命令
```bash
# 启动开发服务器
python manage.py runserver

# 创建新应用
python manage.py startapp <app_name>

# 创建数据库迁移
python manage.py makemigrations

# 执行数据库迁移
python manage.py migrate

# 创建超级用户
python manage.py createsuperuser

# 进入Django Shell
python manage.py shell

# 收集静态文件
python manage.py collectstatic
```

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

## 📄 许可证

本项目仅用于学习目的。


## 📞 支持

如果你在使用过程中遇到问题，可以：

1. 查看项目文档
2. 提交 Issue
3. 联系作者

---

> 💡 **提示：** 这是一个学习项目，适合Django初学者了解框架的核心概念和开发流程。建议结合项目文档一起学习。