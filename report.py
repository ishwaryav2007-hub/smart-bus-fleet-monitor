import sqlite3

conn = sqlite3.connect("buses.db")
cur = conn.cursor()

cur.execute("""
SELECT buses.bus_no,
       buses.route,
       MAX(date_time)
FROM buses
LEFT JOIN attendance
ON buses.bus_no = attendance.bus_no
GROUP BY buses.bus_no
ORDER BY buses.route
""")

rows = cur.fetchall()

print("\n===== BUS ATTENDANCE DASHBOARD =====\n")
print("{:<15} {:<10} {:<20}".format("BUS NO", "ROUTE", "LAST ENTRY"))
print("-"*55)

for row in rows:
    print("{:<15} {:<10} {:<20}".format(row[0], row[1], row[2] if row[2] else "Not Arrived"))

conn.close()