# app.py：专门管API接口和Flask配置
from flask import Flask, request, jsonify
import db  # 导入刚才写的数据库工具

# 初始化Flask应用
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False  # 让中文正常显示

# 根路由：告诉别人这个API能干嘛
@app.get("/")
def index():
    return jsonify({
        "ok": True,
        "message": "待办事项API",
        "用法": {
            "GET /todos": "看所有待办",
            "POST /todos": "新增待办（要传title）",
            "PUT /todos/ID": "改状态（要传done）",
            "DELETE /todos/ID": "删除待办"
        }
    })

# 获取所有待办（带ID）
@app.get("/todos")
def list_todos():
    todos = db.get_db().execute("SELECT id, title, done FROM todo ORDER BY id DESC").fetchall()
    return jsonify([{
        "id": t["id"], "title": t["title"], "done": bool(t["done"])
    } for t in todos])

# 新增待办
@app.post("/todos")
def add_todo():
    data = request.get_json() or {}
    if not data.get("title"):
        return {"error": "title必填"}, 400
    with db.get_db():
        cursor = db.get_db().execute("INSERT INTO todo (title) VALUES (?)", (data["title"],))
    return jsonify({
        "id": cursor.lastrowid, "title": data["title"], "done": False
    }), 201

# 更新待办状态
@app.put("/todos/<int:todo_id>")
def update_todo(todo_id):
    data = request.get_json() or {}
    if "done" not in data:
        return {"error": "done必填（true/false）"}, 400
    with db.get_db():
        cursor = db.get_db().execute(
            "UPDATE todo SET done = ? WHERE id = ?",
            (1 if data["done"] else 0, todo_id)
        )
    if cursor.rowcount == 0:
        return {"error": f"ID={todo_id}不存在"}, 404
    return {"ok": True}

# 删除待办
@app.delete("/todos/<int:todo_id>")
def delete_todo(todo_id):
    with db.get_db():
        cursor = db.get_db().execute("DELETE FROM todo WHERE id = ?", (todo_id,))
    if cursor.rowcount == 0:
        return {"error": f"ID={todo_id}不存在"}, 404
    return {"ok": True}

# 启动服务器的入口
if __name__ == "__main__":
    app.run(debug=True)
