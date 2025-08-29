# db.py：专门管数据库连接、初始化表
import sqlite3
from flask import g
from app import app  # 注意：这里要从app.py导入app

# 连接数据库
def get_db():
    if "db" not in g:
        # 数据库文件叫todos.db，存在项目文件夹里
        g.db = sqlite3.connect("todos.db", check_same_thread=False)
        g.db.row_factory = sqlite3.Row  # 让查询结果能像字典一样用
    return g.db

# 关闭数据库连接
def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()

# 初始化数据库表（创建todo表）
def init_db():
    with app.app_context():  # 告诉Flask当前上下文
        db = get_db()
        with db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS todo(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    done INTEGER NOT NULL DEFAULT 0
                )
            """)

# 注册关闭数据库的函数（Flask会自动调用）
app.teardown_appcontext(close_db)

# 启动时自动初始化表
init_db()
