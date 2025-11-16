import unittest
from src.api.routes import get_route_safety, check_infrastructure_quality
from src.api.google_maps import GoogleMapsAPI

class TestAPI(unittest.TestCase):

    def setUp(self):
        self.google_maps_api = GoogleMapsAPI(api_key='test_api_key')

    def test_get_route_safety(self):
        route_data = get_route_safety('start_location', 'end_location')
        self.assertIn('safety_score', route_data)
        self.assertIn('alerts', route_data)

    def test_check_infrastructure_quality(self):
        infrastructure_data = check_infrastructure_quality('location')
        self.assertIn('quality_score', infrastructure_data)
        self.assertIn('issues', infrastructure_data)

if __name__ == '__main__':
    unittest.main()