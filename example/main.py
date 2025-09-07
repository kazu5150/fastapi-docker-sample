from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import datetime

app = FastAPI(title="面白いTo-DoリストAPI", description="FastAPIで作った楽しいTo-Doリスト管理API", version="1.0.0")

# データモデル
class TodoItem(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: Optional[str] = "medium"  # low, medium, high
    created_at: Optional[datetime.datetime] = None
    due_date: Optional[datetime.date] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    due_date: Optional[datetime.date] = None

# インメモリのデータストア
todos_db = []
next_id = 1

@app.get("/", tags=["基本"])
def read_root():
    return {
        "message": "FastAPIを使った面白いTo-Doリスト管理API！🚀",
        "endpoints": {
            "docs": "/docs",
            "todos": "/todos",
            "create": "POST /todos",
            "stats": "/todos/stats"
        }
    }

@app.get("/todos", response_model=List[TodoItem], tags=["To-Do管理"])
def get_todos(completed: Optional[bool] = None, priority: Optional[str] = None):
    """全てのTo-Doアイテムを取得（フィルタリング可能）"""
    filtered_todos = todos_db.copy()
    
    if completed is not None:
        filtered_todos = [todo for todo in filtered_todos if todo["completed"] == completed]
    
    if priority:
        filtered_todos = [todo for todo in filtered_todos if todo["priority"] == priority]
    
    return filtered_todos

@app.post("/todos", response_model=TodoItem, tags=["To-Do管理"])
def create_todo(todo: TodoItem):
    """新しいTo-Doアイテムを作成"""
    global next_id
    
    new_todo = todo.dict()
    new_todo["id"] = next_id
    new_todo["created_at"] = datetime.datetime.now()
    next_id += 1
    
    todos_db.append(new_todo)
    return new_todo

@app.get("/todos/{todo_id}", response_model=TodoItem, tags=["To-Do管理"])
def get_todo(todo_id: int):
    """特定のTo-Doアイテムを取得"""
    todo = next((todo for todo in todos_db if todo["id"] == todo_id), None)
    if not todo:
        raise HTTPException(status_code=404, detail="To-Doアイテムが見つかりません")
    return todo

@app.put("/todos/{todo_id}", response_model=TodoItem, tags=["To-Do管理"])
def update_todo(todo_id: int, todo_update: TodoUpdate):
    """To-Doアイテムを更新"""
    todo_index = next((i for i, todo in enumerate(todos_db) if todo["id"] == todo_id), None)
    if todo_index is None:
        raise HTTPException(status_code=404, detail="To-Doアイテムが見つかりません")
    
    # 更新データをマージ
    for field, value in todo_update.dict(exclude_unset=True).items():
        todos_db[todo_index][field] = value
    
    return todos_db[todo_index]

@app.delete("/todos/{todo_id}", tags=["To-Do管理"])
def delete_todo(todo_id: int):
    """To-Doアイテムを削除"""
    todo_index = next((i for i, todo in enumerate(todos_db) if todo["id"] == todo_id), None)
    if todo_index is None:
        raise HTTPException(status_code=404, detail="To-Doアイテムが見つかりません")
    
    deleted_todo = todos_db.pop(todo_index)
    return {"message": "To-Doアイテムを削除しました", "deleted_item": deleted_todo}

@app.get("/todos/stats/summary", tags=["統計情報"])
def get_todo_stats():
    """To-Doリストの統計情報を取得"""
    total = len(todos_db)
    completed = len([todo for todo in todos_db if todo["completed"]])
    pending = total - completed
    
    priority_stats = {}
    for priority in ["low", "medium", "high"]:
        priority_stats[priority] = len([todo for todo in todos_db if todo["priority"] == priority])
    
    overdue = 0
    today = datetime.date.today()
    for todo in todos_db:
        if todo["due_date"] and datetime.datetime.strptime(todo["due_date"], "%Y-%m-%d").date() < today and not todo["completed"]:
            overdue += 1
    
    return {
        "total_todos": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": f"{(completed/total*100):.1f}%" if total > 0 else "0%",
        "priority_breakdown": priority_stats,
        "overdue_tasks": overdue,
        "emoji_status": "🎉" if completed == total and total > 0 else "📝" if pending > 0 else "✨"
    }

@app.post("/todos/sample-data", tags=["デモ"])
def create_sample_data():
    """サンプルデータを作成（デモ用）"""
    sample_todos = [
        {
            "title": "FastAPIの勉強",
            "description": "FastAPIの基本的な使い方を学ぶ",
            "priority": "high",
            "due_date": (datetime.date.today() + datetime.timedelta(days=3)).isoformat()
        },
        {
            "title": "買い物に行く",
            "description": "牛乳、パン、卵を買う",
            "priority": "medium",
            "due_date": datetime.date.today().isoformat()
        },
        {
            "title": "運動する",
            "description": "30分のジョギング",
            "priority": "low",
            "completed": True
        }
    ]
    
    created_todos = []
    for sample_todo in sample_todos:
        todo_item = TodoItem(**sample_todo)
        result = create_todo(todo_item)
        created_todos.append(result)
    
    return {"message": "サンプルデータを作成しました！", "created_todos": created_todos}