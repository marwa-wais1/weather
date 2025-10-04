import unittest
from unittest.mock import patch, mock_open
from pathlib import Path
from resourceManager import ResourceManager
import json

class TestResourceManager(unittest.TestCase):
    def setUp(self):
        self.config_data = {
            "images": {
                "example": "example.jpg"
            }
        }
        self.config_json = json.dumps(self.config_data)
        
    @patch('builtins.open', new_callable=mock_open, read_data='{"images": {"example": "example.jpg"}}')
    @patch('src.resourceManager.Path.open', new_callable=mock_open, read_data='{"images": {"example": "example.jpg"}}')
    def test_load_config(self, mock_file, mock_path_open):
        resource_manager = ResourceManager()
        
        # Verify config is loaded correctly
        self.assertEqual(resource_manager.config, self.config_data)
        
    @patch('src.resourceManager.Path.open', new_callable=mock_open, read_data='{"images": {"example": "example.jpg"}}')
    def test_get_image_path(self, mock_path_open):
        resource_manager = ResourceManager()
        
        category = "images"
        name = "example"
        expected_path = resource_manager.data_path / "example.jpg"
        
        # Verify image path is returned correctly
        self.assertEqual(resource_manager.get_image_path(category, name), expected_path)
        
    @patch('src.resourceManager.Path.open', new_callable=mock_open, read_data='{"images": {"example": "example.jpg"}}')
    def test_get_image_path_with_nonexistent_category(self, mock_path_open):
        resource_manager = ResourceManager()
        
        category = "nonexistent"
        name = "example"
        
        # Verify KeyError is raised for non-existent category
        with self.assertRaises(KeyError):
            resource_manager.get_image_path(category, name)
            
    @patch('src.resourceManager.Path.open', new_callable=mock_open, read_data='{"images": {"example": "example.jpg"}}')
    def test_get_image_path_with_nonexistent_name(self, mock_path_open):
        resource_manager = ResourceManager()
        
        category = "images"
        name = "nonexistent"
        
        # Verify KeyError is raised for non-existent name
        with self.assertRaises(KeyError):
            resource_manager.get_image_path(category, name)

if __name__ == '__main__':
    unittest.main()
