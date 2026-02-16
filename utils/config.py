import json
import os
from datetime import datetime

class Config:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        try:
            with open('config.json', 'r') as f:
                self.data = json.load(f)
            self.debug = self.data.get("debug", False)
            print(f"[{datetime.now():%H:%M:%S}] Configuración cargada correctamente.")
        except FileNotFoundError:
            print("[ERROR] No se encontró 'config.json'.")
            self.data = {}
            self.debug = False
        except json.JSONDecodeError:
            print("[ERROR] 'config.json' mal formado.")
            self.data = {}
            self.debug = False

    def get(self, key, default=None):
        return self.data.get(key, default)

    def __getitem__(self, key):
        return self.data[key]
    
    @property
    def folder_images(self):
        return self.data.get("folder_images", "Images\\")
    
    @property
    def folder_images_debug(self):
        return self.data.get("folder_images_debug", "Debug\\")

    def reload(self):
        self._load_config()
