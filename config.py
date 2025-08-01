class Config:
    def __init__(self):
        self.DATA_FILE = "data.csv"
        self.CAMERA_WIDTH = 640
        self.CAMERA_HEIGHT = 480
        self.COLORS = {
            'success': (0, 255, 0),  # Green
            'error': (0, 0, 255)     # Red
        }

    def update(self, new_config):
        for key, value in new_config.items():
            if hasattr(self, key):
                setattr(self, key, value)
