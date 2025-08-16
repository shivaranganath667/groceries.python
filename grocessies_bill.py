import os

class Product:
    def __init__(self, name, category, price):
        self.name = name.lower()
        self.category = category.lower()
        self.price = price

class GroceryPricePredictor:
    FILE_NAME = "products.txt"
    product_map = {}
    category_prices = {}

    @classmethod
    def main(cls):
        cls.load_products()

        print("--- Available Products ---")
        for p in cls.product_map.values():
            print(f"{p.name} ({p.category}) - ₹{p.price}")

        try:
            budget = float(input("\nEnter your budget (or 0 if none): "))
        except ValueError:
            budget = 0.0

        shopping_list = {}
        while True:
            name = input("Enter product name from above list (or 'done' to finish): ").strip().lower()
            if name == "done":
                break

            if name not in cls.product_map:
                print("Product not in list! Try again.")
                continue

            try:
                qty = int(input("Enter quantity: "))
            except ValueError:
                print("Invalid quantity, try again.")
                continue

            shopping_list[name] = shopping_list.get(name, 0) + qty

        total = 0
        print("\n--- Shopping List ---")
        for name, qty in shopping_list.items():
            price = cls.get_price(name)
            print(f"{name} x{qty} = ₹{price * qty}")
            total += price * qty

        print(f"\nPredicted total: ₹{total}")
        if budget > 0 and total > budget:
            print("Warning: You are over your budget!")

    @classmethod
    def get_price(cls, name):
        if name in cls.product_map:
            return cls.product_map[name].price
        else:
            if cls.product_map:
                avg = sum(p.price for p in cls.product_map.values()) / len(cls.product_map)
                return avg
            return 5.0  # default

    @classmethod
    def load_products(cls):
        if not os.path.exists(cls.FILE_NAME):
            default_products = [
                Product("apple", "fruit", 10),
                Product("banana", "fruit", 5),
                Product("milk", "dairy", 20),
                Product("bread", "bakery", 15),
                Product("eggs", "dairy", 12),
                Product("cheese", "dairy", 25),
                Product("rice", "grain", 40),
                Product("chicken", "meat", 50),
                Product("orange", "fruit", 8),
                Product("tomato", "vegetable", 6),
            ]
            for p in default_products:
                cls.product_map[p.name] = p
                cls.category_prices.setdefault(p.category, []).append(p.price)
            cls.save_products()
            return

        try:
            with open(cls.FILE_NAME, "r") as f:
                for line in f:
                    parts = line.strip().split(",")
                    if len(parts) >= 3:
                        name, category, price = parts[0].lower(), parts[1].lower(), float(parts[2])
                        p = Product(name, category, price)
                        cls.product_map[name] = p
                        cls.category_prices.setdefault(category, []).append(price)
        except Exception as e:
            print("Error loading products:", e)

    @classmethod
    def save_products(cls):
        try:
            with open(cls.FILE_NAME, "w") as f:
                for p in cls.product_map.values():
                    f.write(f"{p.name},{p.category},{p.price}\n")
        except Exception as e:
            print("Error saving products:", e)


if __name__ == "__main__":
    GroceryPricePredictor.main()
