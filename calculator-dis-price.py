def calculate_discount(price, discount_percent):
    """Calculate the final price after applying discount if discount is >= 20%."""
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price

try:
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    
    final_price = calculate_discount(price, discount_percent)

    
    if discount_percent >= 20:
        print(f"Final price after discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${final_price:.2f}")
except ValueError:
    print("Please enter valid numeric values for price and discount percentage.")
