from goodbridgeapp.models import *
from rest_framework.test import APITestCase
from populate_goodbridge import populate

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

class RegisterUserInfoViewTests(APITestCase):

    def setUp(self):

        populate()
        # create custom user
        form_data_valid = {'email': 'email@example.com',
                'password': 'scotland123!',
                'password2': 'scotland123!'}
        self.client.post('/api/register/', form_data_valid)

        self.form_data  = {'firstname': 'John',
                     'surname': 'Doe',
                     'location': 'EUROPE',
                     'timezone': 'Europe/Amsterdam',
                     'email': 'email@example.com',
                     'values': ["Sexual Health", "Mental Health", "Disability Right"]}

    def test_user_info_valid(self):

        response = self.client.post('/api/userinfo/', self.form_data)
        self.assertEqual(200, response.status_code)
