class Shops:
    def __init__(self):
        self.items = []
        self.sellers = []
        self.shop_level = None
    
    def price(self, name, price, qr):
        product = {"name": name, "price": price, "qr": qr}   
        self.items.append(product)

    def add_seller(self, name, age, location):
        info = {"name": name, "age": age, "location": location}
        self.sellers.append(info)

    def set_level(self, past_level, current_level, future_level):
        self.shop_level = {
            "past_level": past_level,
            "current_level": current_level,
            "future_level": future_level,
        }

class korzinka(Shops):
    def __init__(self):
        super().__init__()
        self.cart = []

    def add_product(self, product_name):
        for i in self.items:
            if i["name"] == product_name:
                self.cart.append(i)
                return f"{product_name} qo'shildi"
        return f"{product_name} topilmadi"
        
    def show_cart(self):
        if not self.cart:
            return 'korzinka bo\'sh'
        return self.cart
    
class makro(Shops):
    def __init__(self):
        super().__init__()   
        self.cart = []
    
    def add_product(self, product_name):
        for item in self.items:
            if item["name"] == product_name:
                self.cart.append(item)
                return f"{product_name} qo'shildi!"
        return f"{product_name} topilmadi"

    def total(self):
        return sum(item["price"] for item in self.cart)

    def show_cart(self):
        if not self.cart:
            return 'korzinka bo\'sh'
        return [f"{p['name']} ({p['price']})" for p in self.cart]


# # Test qismi
# if __name__ == "__main__":
#     shop = makro()

#     shop.price("Non", 5000, "QR001")
#     shop.price("Sut", 8000, "QR002")

#     shop.add_seller("Ali", 25, "Toshkent")
#     shop.add_seller("Vali", 30, "Samarqand")

#     shop.add_product("Non")
#     shop.add_product("Sut")

#     print(shop.show_cart())  # ['Non (5000)', 'Sut (8000)']
#     print("Jami:", shop.total())  # Jami: 13000
#     print(shop.sellers)
#     # [{'name': 'Ali', 'age': 25, 'location': 'Toshkent'}, 
#     #  {'name': 'Vali', 'age': 30, 'location': 'Samarqand'}]