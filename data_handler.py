import csv

class DataHandler:
    def __init__(self, config):
        self.config = config
        self.products = {}

    def load_data(self):
        try:
            with open(self.config.DATA_FILE, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Set default values for missing Price and DiscountedPrice
                    price = row.get('Price', '0.0')  # Default to 0.0 if missing
                    discounted_price = row.get('DiscountedPrice', '0.0')  # Default to 0.0 if missing

                    try:
                        # Convert to float, if conversion fails, it will use the default value
                        row['Price'] = float(price)
                        row['DiscountedPrice'] = float(discounted_price)
                    except ValueError as e:
                        print(f"⚠️  Skipping product {row.get('Name', 'Unknown')} - invalid price format: {e}")
                        continue  # You can choose to skip or continue based on your needs

                    self.products[row['Barcode']] = row  # Use Barcode as key

            print(f"✅ Successfully loaded {len(self.products)} products")
        except FileNotFoundError:
            print(f"❌ Error: The file {self.config.DATA_FILE} was not found.")
            raise
        except Exception as e:
            print(f"❌ An error occurred while loading data: {e}")
            raise

    def get_product_by_barcode(self, barcode):
        return self.products.get(barcode, None)
