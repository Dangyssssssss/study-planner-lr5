from flask import Flask, render_template, request

app = Flask(__name__)

TASKS = [
    {
        "id": 1,
        "title": "Завершить отчёт по лабораторной работе",
        "subject": "Инструменты разработки",
        "deadline": "20.12.2026",
        "done": True,
        "priority": "Высокий",
    },
    {
        "id": 2,
        "title": "Подготовить ответы к защите",
        "subject": "Платёжные системы",
        "deadline": "22.12.2026",
        "done": False,
        "priority": "Средний",
    },
    {
        "id": 3,
        "title": "Проверить автоматические тесты",
        "subject": "Инструменты разработки",
        "deadline": "23.12.2026",
        "done": True,
        "priority": "Низкий",
    },
    {
        "id": 4,
        "title": "Оформить презентацию проекта",
        "subject": "Платёжные системы",
        "deadline": "25.12.2026",
        "done": False,
        "priority": "Высокий",
    },
]


def filter_tasks(tasks, status):
    # Возвращает задачи, соответствующие выбранному статусу.
    if status == "done":
        return [task for task in tasks if task["done"]]

    if status == "pending":
        return [task for task in tasks if not task["done"]]

    return list(tasks)


def calculate_stats(tasks):
    # Рассчитывает количество задач и общий процент выполнения.
    total = len(tasks)
    completed = sum(1 for task in tasks if task["done"])
    pending = total - completed
    progress = round(completed / total * 100) if total else 0

    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "progress": progress,
    }


@app.route("/")
def index():
    status = request.args.get("status", "all")

    if status not in {"all", "done", "pending"}:
        status = "all"

    visible_tasks = filter_tasks(TASKS, status)
    stats = calculate_stats(TASKS)

    return render_template(
        "index.html",
        tasks=visible_tasks,
        stats=stats,
        status=status,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=False)