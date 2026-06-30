from flask import Flask, request, jsonify
import sqlite3
import socket
import threading
import requests

app = Flask(__name__)

#taken from mr horan's chat demo
def get_my_ip_addresses():
    """Return useful local IP addresses to share with other people."""
    addresses = set()

    try:
        hostname = socket.gethostname()
        for info in socket.getaddrinfo(hostname, None, socket.AF_INET):
            ip = info[4][0]
            if not ip.startswith("127."):
                addresses.add(ip)
    except socket.gaierror:
        pass

    try:
        # This does not send data. It just asks the OS which local IP it would use.
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        test_socket.connect(("8.8.8.8", 80))
        addresses.add(test_socket.getsockname()[0])
        test_socket.close()
    except OSError:
        pass

    return sorted(addresses)

print(get_my_ip_addresses())

conn = sqlite3.connect("leaderboard.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS leaderboard(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    player TEXT,
    level TEXT,
    score INTEGER,
    deaths INTEGER,
    time REAL,
    final_score REAL
)
""")
conn.commit()

@app.route("/submit", methods=["POST"])
def submit():

    data = request.json

    cursor.execute("""
    INSERT INTO leaderboard
    (player, level, score, deaths, time, final_score)
    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (
        data["player"],
        data["level"],
        data["score"],
        data["deaths"],
        data["time"],
        data["final_score"]
    ))

    conn.commit()

    return jsonify({"status":"success"})

@app.route("/leaderboard")
def leaderboard():

    cursor.execute("""
        SELECT player, final_score
        FROM leaderboard
        WHERE level = 'easy'
        ORDER BY final_score DESC
        LIMIT 10
    """)
    easy = cursor.fetchall()

    cursor.execute("""
        SELECT player, final_score
        FROM leaderboard
        WHERE level = 'hard'
        ORDER BY final_score DESC
        LIMIT 10
    """)
    hard = cursor.fetchall()

    return jsonify({
        "easy": easy,
        "hard": hard
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)