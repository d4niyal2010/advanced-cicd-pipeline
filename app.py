def calculate_total(quantity, price):
  if quantity <= 0 or price < 0:
       raise ValueError("Invalid order data")
  return round (quantity * price, 2)

if __name__ == "__main__":
  print(calculate_total(5, 20))
