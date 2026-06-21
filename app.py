#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from flask import Flask, request, render_template

app = Flask(__name__)

tasks = {}      #タスクデータを保存する場所

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':    
        date = request.form.get("date")
        task = request.form.get("task")
        if date and task:
            tasks.setdefault(date, []).append(task)

    sorted_tasks = dict(sorted(tasks.items()))  #日付順に入れ替える
    return render_template('index.html', tasks=sorted_tasks)

if __name__ == "__main__":
    app.run()
