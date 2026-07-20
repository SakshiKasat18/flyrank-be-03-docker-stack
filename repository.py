import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)


class TaskRepository:
    def list_tasks(self) -> list[dict]:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
                return [dict(row) for row in cur.fetchall()]

    def get_task(self, task_id: int) -> dict | None:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT id, title, done FROM tasks WHERE id = %s", (task_id,)
                )
                row = cur.fetchone()
                return dict(row) if row else None

    def create_task(self, title: str) -> dict:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO tasks (title, done) VALUES (%s, %s) RETURNING id, title, done",
                    (title, False),
                )
                row = cur.fetchone()
                conn.commit()
                return dict(row)

    def update_task(
        self, task_id: int, title: str | None = None, done: bool | None = None
    ) -> dict | None:
        existing = self.get_task(task_id)
        if existing is None:
            return None

        new_title = title if title is not None else existing["title"]
        new_done = done if done is not None else existing["done"]

        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "UPDATE tasks SET title = %s, done = %s WHERE id = %s RETURNING id, title, done",
                    (new_title, new_done, task_id),
                )
                row = cur.fetchone()
                conn.commit()
                return dict(row)

    def delete_task(self, task_id: int) -> bool:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
                deleted = cur.rowcount > 0
                conn.commit()
                return deleted
