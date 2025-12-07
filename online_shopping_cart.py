# Mazen Abdalelah
# 12/07/2025
# CSC500
# Module 4: Portfolio Milestone
#######################################################
# Online Shopping Cart - ItemToPurchase class and main program
# This program asks the user for two items and prints the total cost.


# Step 1: Define the ItemToPurchase class
class ItemToPurchase:
    # Constructor (default constructor)
    def __init__(self):
        """
        Initialize the item with default values:
        name = "none", price = 0.0 (float), quantity = 0 (int)
        """
        self.item_name = "none"      # String: name of the item
        self.item_price = 0.0        # Float: price of one unit of the item
        self.item_quantity = 0       # Int: how many units of the item

    # Method to print the cost of this item
    def print_item_cost(self):
        """
        Prints the cost in the required format:
        Example: Bottled Water 10 @ $1 = $10
        """
        # Calculate total cost for this item
        item_total = self.item_price * self.item_quantity

        # For this assignment, the examples use whole dollar amounts.
        # We cast to int so that 3.0 becomes 3 when printed.
        print(f"{self.item_name} {self.item_quantity} @ "
              f"${int(self.item_price)} = ${int(item_total)}")


# Step 2: Main section of the code
# Prompt the user for two items and create two ItemToPurchase objects.

# ----- Item 1 -----
print("Item 1")
item1_name = input("Enter the item name:\n")
item1_price = float(input("Enter the item price:\n"))
item1_quantity = int(input("Enter the item quantity:\n"))

# Create first ItemToPurchase object and assign values
item1 = ItemToPurchase()
item1.item_name = item1_name
item1.item_price = item1_price
item1.item_quantity = item1_quantity

# ----- Item 2 -----
print()  # Blank line
print("Item 2")
item2_name = input("Enter the item name:\n")
item2_price = float(input("Enter the item price:\n"))
item2_quantity = int(input("Enter the item quantity:\n"))

# Create second ItemToPurchase object and assign values
item2 = ItemToPurchase()
item2.item_name = item2_name
item2.item_price = item2_price
item2.item_quantity = item2_quantity

# Step 3: Add the costs of the two items and output the total
item1_cost = item1.item_price * item1.item_quantity
item2_cost = item2.item_price * item2.item_quantity
total_cost = item1_cost + item2_cost

print()  # Blank line before total cost section
print("TOTAL COST")
item1.print_item_cost()
item2.print_item_cost()
print(f"Total: ${int(total_cost)}")
