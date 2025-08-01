import cv2
from pyzbar.pyzbar import decode
import warnings


class ScannerHandler:
    def __init__(self, data_handler, config):
        self.data_handler = data_handler
        self.config = config
        self.cap = None

    def initialize(self):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open video device")

    def scan_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return None, []

        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                decoded_objects = decode(frame)

            objects = []
            for obj in decoded_objects:
                try:
                    barcode_data = obj.data.decode('utf-8')
                    product = self.data_handler.get_product_by_barcode(barcode_data)
                    objects.append({'data': barcode_data, 'product': product})
                except Exception:
                    continue

            return frame, objects
        except Exception:
            return frame, []

    def release(self):
        if self.cap is not None:
            self.cap.release()
        cv2.destroyAllWindows()
