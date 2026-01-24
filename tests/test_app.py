import unittest
import json
from app import app

class FlaskTest(unittest.TestCase):

    def setUp(self):

        self.client = app.test_client()
        self.client.testing = True

    def test_predict_endpoint(self):
        payload = {"features": [5.1, 3.5, 1.4, 0.2]}

        response = self.client.post(
                '/predict',
                data=json.dumps(payload),
                content_type='application/json'
            )

        self.assertEqual(response.status_code, 200)
    def test_invalid_input(self):
        payload = {"data" : [5.1, 3.5, 1.4, 0.2]}

        with self.assertLogs('app', level='WARNING') as cm:
            response = self.client.post('/predict', 
                                        data=json.dumps(payload),
                                        content_type='application/json')
            self.assertEqual(response.status_code, 400)
            
            data = json.loads(response.data)
            self.assertIn(data["error"], "Missing 'features' key in JSON")
            self.assertIn("WARNING:app:Invalid input: 'features' key missing", cm.output)


    if __name__ == '__main__':
        unittest.main()
