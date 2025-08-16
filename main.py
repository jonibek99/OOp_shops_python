from OOp import Shops, korzinka, makro

def test_shops_class():
    print("\nShops klassini test qilish:")
    shop = Shops()
    shop.price("Olma", 10000, "QR101")
    shop.add_seller("Hasan", 28, "Andijon")
    print("Mahsulotlar:", shop.items)
    print("Sotuvchilar:", shop.sellers)

def test_korzinka_class():
    print("\nKorzinka klassini test qilish:")
    market = korzinka()
    market.price("Banan", 15000, "QR102")
    market.price("Anor", 20000, "QR103")
    print(market.add_product("Banan"))
    print(market.add_product("Nok"))  
    print("Korzinkadagi mahsulotlar:", market.show_cart())

def test_makro_class():
    print("\nMakro klassini test qilish:")
    supermarket = makro()
    supermarket.price("Guruch", 25000, "QR104")
    supermarket.price("Yog'", 18000, "QR105")
    supermarket.add_seller("Olim", 35, "Farg'ona")
    print(supermarket.add_product("Guruch"))
    print(supermarket.add_product("Yog'"))
    print("Korzinkadagi mahsulotlar:", supermarket.show_cart())
    print("Jami summa:", supermarket.total())
    print("Sotuvchilar:", supermarket.sellers)

if __name__ == "__main__":
    test_shops_class()
    test_korzinka_class()
    test_makro_class()