from flask import Flask, render_template, jsonify
import psutil
import jdatetime
import random
import json
import os
import re
import time
from datetime import datetime
from threading import Lock

app = Flask(__name__)

COLORS_FILE = "/app/config/colors.json"
RAM_LIMIT_MB = 256

process = psutil.Process(os.getpid())
process.cpu_percent(interval=None)

START_TIME = time.monotonic()

last_color = None
color_lock = Lock()


def get_colors():
    try:
        with open(COLORS_FILE, "r") as file:
            data = json.load(file)

        colors = [
            color for color in data["colors"]
            if re.fullmatch(r"#[0-9a-fA-F]{6}", color["value"])
        ]

        if colors:
            return colors

    except (OSError, ValueError, KeyError, TypeError):
        pass

    return [
        {"name": "Blue", "value": "#3498db"},
        {"name": "Green", "value": "#2ecc71"},
        {"name": "Purple", "value": "#9b59b6"}
    ]


def select_color(colors):
    global last_color

    with color_lock:
        available = [
            color for color in colors
            if color["value"] != last_color
        ]

        if not available:
            available = colors

        selected = random.choice(available)
        last_color = selected["value"]

        return selected


def get_metrics():
    cpu = process.cpu_percent(interval=None)

    memory = process.memory_info().rss / (1024 * 1024)
    memory_percent = (memory / RAM_LIMIT_MB) * 100

    uptime_seconds = int(time.monotonic() - START_TIME)

    days, remainder = divmod(uptime_seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)

    uptime = f"{days}d {hours:02}:{minutes:02}:{seconds:02}"

    now = datetime.now().astimezone()

    jalali = jdatetime.datetime.fromgregorian(datetime=now)

    current_time = jalali.strftime("%Y/%m/%d - %H:%M:%S")

    return {
        "cpu": round(cpu, 3),
        "memory": round(memory, 2),
        "memory_percent": round(memory_percent, 2),
        "uptime": uptime,
        "timestamp": current_time
    }


def get_bar_color(value):
    if value >= 80:
        return "#ef4444"
    elif value >= 50:
        return "#f59e0b"
    return "#22c55e"


@app.route("/")
def home():
    colors = get_colors()
    background = select_color(colors)

    metrics = get_metrics()

    return render_template(
        "index.html",
        background=background["value"],
        color_name=background["name"],
        metrics=metrics,
        cpu_bar_color=get_bar_color(metrics["cpu"]),
        ram_bar_color=get_bar_color(metrics["memory_percent"])
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Python WebApp"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
