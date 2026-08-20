import sqlite3

conn = sqlite3.connect("buses.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS buses(
    bus_no TEXT PRIMARY KEY,
    route TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS attendance(
    bus_no TEXT,
    date_time TEXT
)
""")

buses = [
    ("TN01AB1234", "A1"),
    ("TN02CD2345", "A2"),
    ("TN03EF3456", "A3"),
    ("TN04GH4567", "A4"),
    ("TN05IJ5678", "A5"),
    ("TN06KL6789", "B1"),
    ("TN07MN7890", "B2"),
    ("TN08OP8901", "B3"),
    ("TN09QR9012", "B4"),
    ("TN10ST0123", "B5")
]

for bus in buses:
    cur.execute(
        "INSERT OR IGNORE INTO buses VALUES (?,?)",
        bus
    )

conn.commit()
conn.close()

print("Database created successfully!")