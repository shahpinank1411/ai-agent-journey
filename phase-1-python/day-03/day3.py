customer_master = [
    {"name": "ABC Ltd", "Cust_No": "C0001","balance": 8790, "blocked": False},
    {"name": "XYZ Ltd", "Cust_No": "C0002","balance": 9000, "blocked": False},
    {"name": "PQR Ltd", "Cust_No": "C0003","balance": 5000, "blocked": True}
]
for customer in customer_master:
    if customer["blocked"] == False:
        print(customer["name"], "-", customer["Cust_No"])