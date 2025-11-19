from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Acheter du pain", "done": False},
    {"id": 2, "title": "Réviser Flask", "done": True},
]

@app.get("/")
def index():
    return render_template("index.html", tasks=tasks)

@app.post("/add")
def add_task():
    title = request.form.get("title")

    if not title or title.strip() == "":
        return redirect(url_for("index"))

    new_id = max(task["id"] for task in tasks) + 1 if tasks else 1

    new_task = {
        "id": new_id,
        "title": title,
        "done": False
    }
    tasks.append(new_task)

    return redirect(url_for("index"))

@app.get("/done/<int:task_id>")
def mark_done(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            break
    return redirect(url_for("index"))

@app.post("/delete/<int:task_id>")
def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task.append("id")
            break
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
