from goodbridgeapp.models import *
from rest_framework.test import APITestCase
from populate_goodbridge import populate

def create_test_user_data():

    populate()
    sign_up_data = {'email': 'email@example.com',
                        'password': 'scotland123!',
                        'password2': 'scotland123!'}
    
    user_info_data = {'firstname': 'John',
                        'surname': 'Doe',
                        'location': 'EUROPE',
                        'timezone': 'Europe/Amsterdam',
                        'email': 'email@example.com',
                        'values': ["Sexual Health", "Mental Health", "Disability Right"]}

    return sign_up_data, user_info_data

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

class CheckUserInfoFilledViewTests(APITestCase):
    def setUp(self):
        populate()

        # create user that hasn't filled in user_info yet
        form_data_valid = {'email': 'email@example.com',
                        'password': 'scotland123!',
                        'password2': 'scotland123!'}

        self.client.post('/api/register/', form_data_valid, format='json')

    def test_returns_false(self):
        response = self.client.post("/api/check_info/", {'email': 'email@example.com'})
        self.assertEqual(200, response.status_code)
        self.assertFalse(response.data['isUserInfoFilled'])

    def test_returns_true(self):

        # now fill in user_info data
        form_data = {'firstname': 'John',
                                'surname': 'Doe',
                                'location': 'EUROPE',
                                'timezone': 'Europe/Amsterdam',
                                'email': 'email@example.com',
                                'values': ["Sexual Health", "Mental Health", "Disability Right"]}
        
        self.client.post('/api/userinfo/', form_data, format='json')
        response = self.client.post("/api/check_info/", {'email': 'email@example.com'})
        self.assertEqual(200, response.status_code)
        self.assertTrue(response.data['isUserInfoFilled'])


class RetrieveUserViewTests(APITestCase):

    def setUp(self):
        sign_up_data, user_info_data = create_test_user_data()
        self.client.post('/api/register/', sign_up_data, format='json')        
        self.client.post('/api/userinfo/', user_info_data, format='json')

    def test_retrieve_user(self):
        response = self.client.post('/api/retrieve_user/', {'email': 'email@example.com'})
        custom_user = CustomUser.objects.get(email='email@example.com')
        user = User.objects.get(user=custom_user)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['firstname'], user.firstname)
        self.assertEqual(response.data['timezone'], str(user.timezone))

class UpdateUserViewTests(APITestCase):

    def setUp(self):
        sign_up_data, user_info_data = create_test_user_data()
        self.client.post('/api/register/', sign_up_data, format='json')        
        self.client.post('/api/userinfo/', user_info_data, format='json')

    def test_update_user(self):
        form_data = {
              'firstname': 'Barry',
              'surname': 'Allen',
              'location': 'North America',
              'timezone': 'Europe/Riga',
              'email': 'email@example.com',
              'values': ["Sexual Health", "Climate Justice"]
            }
        custom_user = CustomUser.objects.get(email='email@example.com')
        user = User.objects.get(user=custom_user)
        response = self.client.post("/api/update_user/", form_data, format='json')
        custom_user = CustomUser.objects.get(email='email@example.com')
        user = User.objects.get(user=custom_user)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(user.firstname, 'Barry')
        self.assertEqual(str(user.timezone), 'Europe/Riga')
        

