'''

Create a function named calculate_discount(price, discount_percent) that calculates the final price after applying a discount. The function should take the original price (price) and the discount percentage (discount_percent) as parameters. If the discount is 20% or higher, apply the discount; otherwise, return the original price.
Using the calculate_discount function, prompt the user to enter the original price of an item and the discount percentage. Print the final price after applying the discount, or if no discount was applied, print the original price.
'''

def calculate_discount(price, discount_percent):
    """Calculate final price after applying discount if 20% or more."""
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price

# Prompt user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount = float(input("Enter the discount percentage: "))

    final_price = calculate_discount(original_price, discount)

    if final_price < original_price:
        print(f"✅ Discount applied. Final price: ${final_price:.2f}")
    else:
        print(f"⚠️ Discount too low. No discount applied. Price remains: ${final_price:.2f}")
except ValueError:
    print("❌ Invalid input. Please enter numeric values.")
