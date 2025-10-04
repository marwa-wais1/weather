from pathlib import Path
import json


class ResourceManager:
    """
    ResourceManager is responsible for managing paths to resources based on a configuration file.

    Attributes:
    -----------
    data_path : Path
        The path to the data directory.
    config_path : Path
        The path to the configuration JSON file.
    config : dict
        The loaded configuration data from the JSON file.

    Methods:
    --------
    load_config():
        Loads the configuration data from the JSON file into the config attribute.

    get_image_path(category: str, name: str) -> Path:
        Retrieves the path to a specific image resource based on the given category and name.
        Parameters:
        - category (str): The category of the resource.
        - name (str): The name of the resource.
        Returns:
        - Path: The path to the requested image resource.
    """

    def __init__(self):
        current_script_path = Path(__file__)
        parent_directory = current_script_path.parent.parent
        config_json_path = parent_directory / 'data' / 'config.json'
        self.data_path = parent_directory / 'data'
        self.config_path = Path(config_json_path)
        self.load_config()

    def load_config(self):
        with self.config_path.open('r') as file:
            self.config = json.load(file)

    def get_image_path(self, category, name):
        return self.data_path / Path(self.config[category][name])
