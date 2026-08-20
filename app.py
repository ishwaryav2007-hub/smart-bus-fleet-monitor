from flask import Flask, render_template
import sqlite3

app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True


@app.route("/")
def dashboard():

    conn = sqlite3.connect("buses.db")
    cur = conn.cursor()

    cur.execute("""
    SELECT buses.bus_no,
           buses.route,
           MAX(attendance.date_time)
    FROM buses
    LEFT JOIN attendance
    ON buses.bus_no = attendance.bus_no
    GROUP BY buses.bus_no
    ORDER BY buses.route
    """)

    rows = cur.fetchall()

    conn.close()
    
    return render_template(
        "dashboard.html",
        buses=list(rows)
    )

if __name__ == "__main__":
    app.run(debug=True)