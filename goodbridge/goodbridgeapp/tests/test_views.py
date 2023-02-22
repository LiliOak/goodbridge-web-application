from goodbridgeapp.models import *
from rest_framework.test import APITestCase

class RegisterViewTests(APITestCase):


    def test_register_valid(self):

        form_data_valid = {'email': 'email@example.com',
                'password': 'scotland123!',
                'password2': 'scotland123!'}

        response = self.client.post('/api/register/', form_data_valid)
        self.assertEqual(200, response.status_code)

    def test_register_bad_email(self):

        form_data = {'email': 'email',
                    'password': 'scotland123!',
                    'password2': 'scotland123!'}
        
        response = self.client.post('/api/register/', form_data)
        self.assertEqual(400, response.status_code)

    def test_register_bad_password(self):

        form_data = {'email': 'email@example.com',
                    'password': 'pass',
                    'password2': 'pass'}
        
        response = self.client.post('/api/register/', form_data)
        self.assertEqual(400, response.status_code)

    def test_register_different_password(self):

        form_data = {'email': 'email@example.com',
                    'password': 'scotland123!',
                    'password2': 'scotland1234!'}
        
        response = self.client.post('/api/register/', form_data)
        self.assertEqual(400, response.status_code)


