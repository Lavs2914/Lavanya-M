import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="online_order_db"
)

cursor = conn.cursor()
print("Connected to database successfully")
sql = "INSERT INTO orders (items, total, payment_status) VALUES (%s, %s, %s)"
values = ("Burger, Pizza", 14.48, "Pending")

cursor.execute(sql, values)
conn.commit()

print("Order saved to database")
cursor.execute("SELECT * FROM orders")
rows = cursor.fetchall()

for row in rows:
    print(row)


    def place_order(self, items):
        total = sum(self.menu[item] for item in items if item in self.menu)

        sql = "INSERT INTO orders (items, total, payment_status) VALUES (%s, %s, %s)"
        values = (", ".join(items), total, "Pending")

        cursor.execute(sql, values)
        conn.commit()

        print("Order placed and stored in database")

        def update_payment_status(self, order_id, status):
            sql = "UPDATE orders SET payment_status=%s WHERE order_id=%s"
            cursor.execute(sql, (status, order_id))
            conn.commit()

            print("Payment status updated")


