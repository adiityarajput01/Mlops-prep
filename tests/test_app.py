import unittest
import json
import app import app

class FlaskTest(unittest.TestCase):

    def setup(self):

        self.client = app.test_client()
        self.client.testing = True

    def test_predict_endpoint(self):
        payload = {"features": [5.1, 3.5, 1.4, 0.2]}

        response = self.client.post(
                '/predict',
                data=json.dump(payload),
                content_type='application/json'
            )

        self.assertEqual(response.status_code, 200)

        data = json.loads(response.data)
        self.assertIn("prediction", data)

    if __name__ == '__main__':
        unittest.main()
