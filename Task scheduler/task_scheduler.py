import time
from datetime import datetime
from database import get_connection

# ---------------- ADD TASK ---------------- #

def add_task(task_name, priority):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (task_name, priority, status) VALUES (%s, %s, %s)",
        (task_name, priority, "Pending")
    )

    conn.commit()
    cursor.close()
    conn.close()

# ---------------- FETCH PENDING TASKS ---------------- #

def fetch_pending_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, task_name, priority
        FROM tasks
        WHERE status = 'Pending'
        ORDER BY priority DESC, created_at ASC
        """
    )

    tasks = cursor.fetchall()
    cursor.close()
    conn.close()
    return tasks

# ---------------- EXECUTE TASK ---------------- #

def execute_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Simulate task execution
    time.sleep(1)

    cursor.execute(
        """
        UPDATE tasks
        SET status = %s, executed_at = %s
        WHERE id = %s
        """,
        ("Completed", datetime.now(), task_id)
    )

    conn.commit()
    cursor.close()
    conn.close()

# ---------------- MAIN SCHEDULER ---------------- #

def run_scheduler():
    tasks = fetch_pending_tasks()

    if not tasks:
        print("No pending tasks to execute.")
        return

    print("\nExecuting Tasks:\n")

    for task_id, task_name, priority in tasks:
        print(f"Executing Task: {task_name} (Priority: {priority})")
        execute_task(task_id)

    print("\nAll tasks executed successfully.")

# ---------------- ENTRY POINT ---------------- #

if __name__ == "__main__":

    # Sample tasks (can be removed in interview)
    add_task("Generate Daily Report", 3)
    add_task("Send Notification Email", 1)
    add_task("Database Backup", 5)

    run_scheduler()
