import aiosqlite

DB_NAME = "home_os.db"

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        ''')
        await db.execute('''
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        await db.execute('''
            CREATE TABLE IF NOT EXISTS health_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                value TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        await db.commit()

async def add_todo(task: str):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("INSERT INTO todos (task) VALUES (?)", (task,))
        await db.commit()

async def get_todos():
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute("SELECT id, task, completed FROM todos") as cursor:
            return [{"id": row[0], "task": row[1], "completed": row[2]} for row in await cursor.fetchall()]

async def toggle_todo(todo_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("UPDATE todos SET completed = NOT completed WHERE id = ?", (todo_id,))
        await db.commit()

async def add_chat(role: str, content: str):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("INSERT INTO chat_history (role, content) VALUES (?, ?)", (role, content))
        await db.commit()

async def get_chat_history(limit=20):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute("SELECT role, content FROM chat_history ORDER BY id DESC LIMIT ?", (limit,)) as cursor:
            rows = await cursor.fetchall()
            return [{"role": row[0], "content": row[1]} for row in reversed(rows)]
