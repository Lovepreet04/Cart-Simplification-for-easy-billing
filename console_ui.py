import cv2
from playsound import playsound

class ConsoleUI:
    def __init__(self, scanner, app):
        self.scanner = scanner
        self.app = app
        self.running = False
        self.cart_total = 0.0

    def main_menu(self):
        self.running = True
        print("\n🚀 Barcode Scanner Application")
        print("Press 'q' to quit scanning")
        print("Press 'c' to clear cart")

        while self.running:
            frame, objects = self.scanner.scan_frame()

            if frame is not None:
                cv2.imshow('Barcode Scanner', frame)
                self._process_scanned_objects(objects)

            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.running = False
            elif key == ord('c'):
                self._clear_cart()

        self.scanner.release()
        print("\n🛑 Scanning stopped")
        print(f"🛒 Final Cart Total: ₹{self.cart_total:.2f}")

    def _process_scanned_objects(self, objects):
        for obj in objects:
            if obj['product']:
                if not self._product_already_in_cart(obj['product']):
                    self._show_product_details(obj['product'])
                    self._add_to_cart(obj['product'])
                    self._beep_()
                else:
                    print(f"\nℹ️ Product '{obj['product']['Name']}' is already in your cart")
            else:
                print(f"\n❌ Not in database: {obj['data']}")

    def _beep_(self):
        playsound('Asserts/Sound.wav')
    def _product_already_in_cart(self, product):
        return any(item['Barcode'] == product['Barcode'] for item in self.app.cart)

    def _show_product_details(self, product):
        discount = (1 - (product['DiscountedPrice'] / product['Price'])) * 100
        print(f"\n✅ Found product:")
        print(f"   ID: {product['Product ID']}")
        print(f"   Name: {product['Name']}")
        print(f"   Price: ₹{product['Price']:.2f}")
        print(f"   Discount: {discount:.1f}%")
        print(f"   Final Price: ₹{product['DiscountedPrice']:.2f}")

    def _add_to_cart(self, product):
        self.app.cart.append(product)
        self._update_cart_total()
        print(f"🛒 Added '{product['Name']}' to cart. Current Total: ₹{self.cart_total:.2f}")

    def _update_cart_total(self):
        self.cart_total = sum(item['DiscountedPrice'] for item in self.app.cart)

    def _clear_cart(self):
        self.app.cart = []
        self._update_cart_total()
        print("\n🛒 Cart cleared. Current Total: ₹0.00")
