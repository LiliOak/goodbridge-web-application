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
        custom_user_form_data = {'email': 'email@example.com',
                'password': 'scotland123!',
                'password2': 'scotland123!'}
        self.client.post('/api/register/', custom_user_form_data, format='json')

        self.form_data_valid = {'firstname': 'John',
                                'surname': 'Doe',
                                'location': 'EUROPE',
                                'timezone': 'Europe/Amsterdam',
                                'email': 'email@example.com',
                                'values': ["Sexual Health", "Mental Health", "Disability Right"]}
        
        self.form_data_empty = {'firstname': ''}

        self.form_data_invalid_email = {'firstname': 'John',
                                'surname': 'Doe',
                                'location': 'EUROPE',
                                'timezone': 'Europe/Amsterdam',
                                'email': 'email@example',
                                'values': ["Sexual Health", "Mental Health", "Disability Right"]}

    def test_user_info_valid(self):
        response = self.client.post('/api/userinfo/', self.form_data_valid, format='json')
        self.assertEqual(200, response.status_code)

    def test_user_info_empty(self):
        response = self.client.post('/api/userinfo/', self.form_data_empty, format='json')
        self.assertEqual(400, response.status_code)

    def test_user_info_invalid_email(self):
        response = self.client.post('/api/userinfo/', self.form_data_invalid_email, format='json')
        self.assertEqual(400, response.status_code)

# class InfoDataViewTests(APITestCase):

#     def setUp(self):
#         populate()

#     def test_returns_correctly(self):
#         response = self.client.get('/api/infodata/')
#         print(response)
#         print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")
