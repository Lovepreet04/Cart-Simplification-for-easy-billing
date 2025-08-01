from data_handler import DataHandler
from scanner_handler import ScannerHandler
from console_ui import ConsoleUI
from config import Config
import sys


class BarcodeScannerApp:
    def __init__(self):
        self.config = Config()
        self.data_handler = DataHandler(self.config)
        self.scanner = None
        self.cart = []
        self.ui = None

    def run(self):
        try:
            # Try to load data first
            self.data_handler.load_data()

            # Only initialize scanner if data loaded successfully
            self.scanner = ScannerHandler(
                data_handler=self.data_handler,
                config=self.config
            )
            self.ui = ConsoleUI(scanner=self.scanner, app=self)

            self.scanner.initialize()
            self.ui.main_menu()
        except Exception as e:
            print(f"\n❌ Failed to start application: {e}")
            sys.exit(1)
        finally:
            self.shutdown()

    def shutdown(self):
        print("\n🔌 Shutting down resources...")
        if self.scanner:
            self.scanner.release()
        print("✅ Clean shutdown complete")


if __name__ == "__main__":
    app = BarcodeScannerApp()
    app.run()
