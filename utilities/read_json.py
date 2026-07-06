import json
import os
project_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
class ReadJson:
    @staticmethod
    def get_test_data():
        json_path = os.path.join(project_dir, "test_data", "web_ui_data.json")
        with open(json_path, "r") as file:
            return json.load(file)
