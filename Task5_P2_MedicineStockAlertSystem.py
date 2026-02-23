def MedicineStockAlertSystem(stock):
    if stock < 10:
        status = "Low Stock Alert"
    else:
        status = "Stock Sufficient"

    print(f"Medicine Stock: {stock}")
    print(f"Status: {status}")


# Example usage
MedicineStockAlertSystem(6)