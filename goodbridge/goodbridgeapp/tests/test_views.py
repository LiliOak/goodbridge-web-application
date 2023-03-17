from goodbridgeapp.models import *
from rest_framework.test import APITestCase
from populate_goodbridge import populate
import json

def create_sign_up_form_data(email):
    return {'email': email,
            'password': 'scotland123!',
            'password2': 'scotland123!'}

def create_user_info_form_data(email):
    return {'firstname': 'John',
            'surname': 'Doe',
            'location': 'EUROPE',
            'timezone': 'Europe/Amsterdam',
            'email': email,
            'work_type': "Animation",
            'values': ["Sexual Health", "Mental Health", "Disability Right"]}

def create_freelancer_form_data(email):
    return {'email': email,
                        'time_difference': '04:00',
                        'pay_range': '£40-50',
                        'freelanceTypes': ['Education'],
                        'skills': ['Ample creativity and imagination', 'Patience with students and audiences']}

def create_outsourcer_form_data(email):
    return {'email': email,
            'title': 'Test Job Title',
            'time_difference': '04:00',
            'pay_range': '£40-50',
            'job': 'Education',
            'must_have_skills': ['Ample creativity and imagination'],
            'nice_have_skills': ['Patience with students and audiences'],
            'location': 'Europe',
            'description': 'test description',
            'values': ["Sexual Health", "Mental Health", "Disability Right"],
            'company': 'test company',
            'id': ''}

def create_goodfriends_form_data(email):
    return {'email': email,
            'location': 'Europe',
            'work_type': "Animation",
            'values': ["Sexual Health", "Climate Justice"]}


class RegisterViewTests(APITestCase):
    def test_register_valid(self):

        form_data_valid = create_sign_up_form_data('email@example.com')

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
        custom_user_form_data = create_sign_up_form_data('email@example.com')
        self.client.post('/api/register/', custom_user_form_data, format='json')

        self.form_data_valid = create_user_info_form_data('email@example.com')
        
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
        form_data_valid = create_sign_up_form_data('email@example.com')
        self.client.post('/api/register/', form_data_valid, format='json')

    def test_returns_false(self):
        response = self.client.post("/api/check_info/", {'email': 'email@example.com'})
        self.assertEqual(200, response.status_code)
        self.assertFalse(response.data['isUserInfoFilled'])

    def test_returns_true(self):

        # now fill in user_info data
        form_data = create_user_info_form_data('email@example.com')
        self.client.post('/api/userinfo/', form_data, format='json')
        response = self.client.post("/api/check_info/", {'email': 'email@example.com'})
        self.assertEqual(200, response.status_code)
        self.assertTrue(response.data['isUserInfoFilled'])


class RetrieveUserViewTests(APITestCase):

    def setUp(self):
        populate()
        sign_up_data = create_sign_up_form_data('email@example.com')
        user_info_data = create_user_info_form_data('email@example.com')
        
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
        populate()
        sign_up_data = create_sign_up_form_data('email@example.com')
        user_info_data = create_user_info_form_data('email@example.com')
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
        
class GoodworksViewTests(APITestCase):

    def setUp(self):
        populate()
        sign_up_freelancer_form = create_sign_up_form_data('freelancer@example.com')
        freelancer_info_data = create_user_info_form_data('freelancer@example.com')
        sign_up_outsourcer_form = create_sign_up_form_data('outsourcer@example.com')
        outsourcer_info_data = create_user_info_form_data('outsourcer@example.com')
        
        self.client.post('/api/register/', sign_up_freelancer_form, format='json')        
        self.client.post('/api/userinfo/', freelancer_info_data, format='json')

        self.client.post('/api/register/', sign_up_outsourcer_form, format='json')        
        self.client.post('/api/userinfo/', outsourcer_info_data, format='json')

        # sign up as outsourcer
        self.outsourcer_form = create_outsourcer_form_data('outsourcer@example.com')
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')
        
        # sign up as freelancer
        self.freelancer_form = create_freelancer_form_data('freelancer@example.com')
        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')

    def test_returns_match_valid(self):
        response = self.client.post('/api/goodworks/retrieve_works/?role=freelancer', {'email': 'freelancer@example.com'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], self.outsourcer_form['title'])

    def test_does_not_return_match(self):
        
        sign_up_freelancer_form = create_sign_up_form_data('test@example.com')
        freelancer_info_data = create_user_info_form_data('test@example.com')

        self.client.post('/api/register/', sign_up_freelancer_form, format='json')        
        self.client.post('/api/userinfo/', freelancer_info_data, format='json')

        self.freelancer_form = {'email': 'test@example.com',
                            'time_difference': '07:00',
                            'pay_range': '£40-50',
                            'freelanceTypes': ['Animation'],
                            'skills': ['Ample creativity and imagination', 'Patience with students and audiences']}

        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')

        response = self.client.post('/api/goodworks/retrieve_works/?role=freelancer', {'email': 'test@example.com'}, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, '')
    

class DecideWorkMatchViewTests(APITestCase):

    def setUp(self):
        populate()
        
        sign_up_freelancer_form = create_sign_up_form_data('freelancer@example.com')
        freelancer_info_data = create_user_info_form_data('freelancer@example.com')
        sign_up_outsourcer_form = create_sign_up_form_data('outsourcer@example.com')
        outsourcer_info_data = create_user_info_form_data('outsourcer@example.com')
        
        self.client.post('/api/register/', sign_up_freelancer_form, format='json')        
        self.client.post('/api/userinfo/', freelancer_info_data, format='json')

        self.client.post('/api/register/', sign_up_outsourcer_form, format='json')        
        self.client.post('/api/userinfo/', outsourcer_info_data, format='json')

        # sign up as outsourcer
        self.outsourcer_form = create_outsourcer_form_data('outsourcer@example.com')
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')
        
        # sign up as freelancer
        self.freelancer_form = create_freelancer_form_data('freelancer@example.com')
        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')
        
        response = self.client.post('/api/goodworks/retrieve_works/?role=freelancer', {'email': 'freelancer@example.com'}, format='json')
        self.job_context_dict = response.data

    def test_freelancer_accept_work_match(self):
            user_id = self.job_context_dict['user_id']
            response = self.client.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id, 'job_id': self.job_context_dict['job_id'], 'status': 'yes', 'action_taker': 'freelancer'}, format='json')

            job_post_id = self.job_context_dict['job_id']
            user = User.objects.filter(id=user_id)[0]
            freelancer = Freelancer.objects.filter(user=user)[0]
            job_post = JobPost.objects.filter(id=job_post_id)[0]
            work_match = WorkMatch.objects.filter(freelancer=freelancer, job_post=job_post)[0]

            self.assertEqual(response.status_code, 200)
            self.assertEquals(work_match.freelancer_confirmed, 'yes')

    def test_freelancer_decline_work_match(self):
            user_id = self.job_context_dict['user_id']
            response =  self.client.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': self.job_context_dict['job_id'], 'status': 'no', 'action_taker': 'freelancer'}, format='json')

            job_post_id = self.job_context_dict['job_id']
            user = User.objects.filter(id=user_id)[0]
            freelancer = Freelancer.objects.filter(user=user)[0]
            job_post = JobPost.objects.filter(id=job_post_id)[0]
            work_match = WorkMatch.objects.filter(freelancer=freelancer, job_post=job_post)[0]

            self.assertEqual(response.status_code, 200)
            self.assertEquals(work_match.freelancer_confirmed, 'no')

    def test_freelancer_maybe_work_match(self):
            user_id = self.job_context_dict['user_id']
            response =  self.client.post("/api/goodworks/change_workmatch_status/", {'user_id': user_id,'job_id': self.job_context_dict['job_id'], 'status': 'maybe', 'action_taker': 'freelancer'}, format='json')

            job_post_id = self.job_context_dict['job_id']
            user = User.objects.filter(id=user_id)[0]
            freelancer = Freelancer.objects.filter(user=user)[0]
            job_post = JobPost.objects.filter(id=job_post_id)[0]
            work_match = WorkMatch.objects.filter(freelancer=freelancer, job_post=job_post)[0]

            self.assertEqual(response.status_code, 200)
            self.assertEqual(work_match.freelancer_confirmed, 'maybe')

class GetSkillsViewTests(APITestCase):

    def setUp(self):
        populate()

    def test_returns_skills(self):
        animator = UserJob.objects.filter(user_job_name='Animation')[0]
        animator_skills = Skill.objects.filter(user_job=animator)
        response = self.client.post("/api/get_skills/", {'selectedFreelanceTypes': 'Animation'})
        animator_skills = [str(skill) for skill in animator_skills]
        returned_skills = json.loads(response.json())
        for skill in returned_skills:
            self.assertTrue(skill['fields']['skill_name'] in animator_skills)


class GetUserJobViewTests(APITestCase):

    def setUp(self):
        populate()

    def test_gets_user_jobs(self):
        returned_jobs = self.client.get('/api/get_user_jobs/').data
        all_user_jobs = UserJob.objects.all()
        all_user_jobs = [str(job) for job in all_user_jobs]
        for job in returned_jobs:
            self.assertTrue(job in all_user_jobs)

class GetFreelancerAndOutsourcerIfExistsTests(APITestCase):

    def setUp(self):
        populate()
        sign_up_data = create_sign_up_form_data('email@example.com')
        user_info_data = create_user_info_form_data('email@example.com')
        self.client.post('/api/register/', sign_up_data, format='json')        
        self.client.post('/api/userinfo/', user_info_data, format='json')

    def test_returns_no_freelancer_or_outsourcer(self):
        response = self.client.post('/api/get_freelancer_and_outsourcer_if_exists', {'email': 'email@example.com'}).data
        self.assertEquals(response['isFreelancer'], 0)
        self.assertEquals(response['isOutsourcer'], 0)

    def test_returns_freelancer(self):
        self.freelancer_form = create_freelancer_form_data('email@example.com')

        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')
        response = self.client.post('/api/get_freelancer_and_outsourcer_if_exists', {'email': 'email@example.com'}).data
        
        self.assertEquals(response['isFreelancer'], 1)
        self.assertEquals(str(response['freelancer']['hourly_rate']), self.freelancer_form['pay_range'])
        self.assertEquals(response['freelancer']['work_types'].split('~'), self.freelancer_form['freelanceTypes'])
        self.assertEquals(response['freelancer']['skills'].split('~'), self.freelancer_form['skills'])
        self.assertEquals(response['isOutsourcer'], 0)

    def test_returns_outsourcer(self):
        self.outsourcer_form = create_outsourcer_form_data('email@example.com')
        
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')
        response = self.client.post('/api/get_freelancer_and_outsourcer_if_exists', {'email': 'email@example.com'}).data
        
        self.assertEquals(response['isFreelancer'], 0)
        self.assertEquals(response['isOutsourcer'], 1)
        self.assertTrue('outsourcer' in response.keys())
    
    def test_returns_both(self):
        self.freelancer_form = create_freelancer_form_data('email@example.com')

        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')
        self.outsourcer_form = create_outsourcer_form_data('email@example.com')
        
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')
        response = self.client.post('/api/get_freelancer_and_outsourcer_if_exists', {'email': 'email@example.com'}).data
        self.assertEquals(response['isFreelancer'], 1)
        self.assertEquals(response['isOutsourcer'], 1)


class GetAcceptedMatchesNoMatchesTests(APITestCase):
    def setUp(self):
        populate()

    def test_freelancer_no_matches(self):
        sign_up_freelancer_form = create_sign_up_form_data('freelancer@example.com')
        freelancer_info_data = create_user_info_form_data('freelancer@example.com')
        
        self.client.post('/api/register/', sign_up_freelancer_form, format='json')        
        self.client.post('/api/userinfo/', freelancer_info_data, format='json')

        # sign up as freelancer
        self.freelancer_form = create_freelancer_form_data('freelancer@example.com')
        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')

        response =  self.client.post('/api/get_accepted_matches', {'email': 'freelancer@example.com', 'type': 'freelancer'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, 'no matches')

    def test_outsourcer_no_matches(self):

        sign_up_outsourcer_form = create_sign_up_form_data('outsourcer@example.com')
        outsourcer_info_data = create_user_info_form_data('outsourcer@example.com')
        self.client.post('/api/register/', sign_up_outsourcer_form, format='json')        
        self.client.post('/api/userinfo/', outsourcer_info_data, format='json')
        self.outsourcer_form = create_outsourcer_form_data('outsourcer@example.com')
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')

        response =  self.client.post('/api/get_accepted_matches', {'email': 'outsourcer@example.com', 'type': 'outsourcer'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data, 'no matches')



class GetAcceptedMatchesTests(APITestCase):
    def setUp(self):
        populate()
        sign_up_freelancer_form = create_sign_up_form_data('freelancer@example.com')
        freelancer_info_data = create_user_info_form_data('freelancer@example.com')
        self.client.post('/api/register/', sign_up_freelancer_form, format='json')        
        self.client.post('/api/userinfo/', freelancer_info_data, format='json')
        self.freelancer_form = create_freelancer_form_data('freelancer@example.com')
        self.client.post("/api/goodworks-match/?type=freelancer", self.freelancer_form, format='json')


        sign_up_outsourcer_form = create_sign_up_form_data('outsourcer@example.com')
        outsourcer_info_data = create_user_info_form_data('outsourcer@example.com')
        self.client.post('/api/register/', sign_up_outsourcer_form, format='json')        
        self.client.post('/api/userinfo/', outsourcer_info_data, format='json')
        self.outsourcer_form = create_outsourcer_form_data('outsourcer@example.com')
        self.client.post("/api/goodworks-match/?type=outsourcer", self.outsourcer_form, format='json')

        freelancer_custom_user = CustomUser.objects.filter(email='freelancer@example.com')[0]
        freelancer_user = User.objects.filter(user=freelancer_custom_user)[0]
        freelancer = Freelancer.objects.filter(user=freelancer_user)[0]

        outsourcer_custom_user = CustomUser.objects.filter(email='outsourcer@example.com')[0]
        outsourcer_user = User.objects.filter(user=outsourcer_custom_user)[0]
        outsourcer_user_id = outsourcer_user.pk
        freelancer_user_id = freelancer_user.pk
        workmatch =  WorkMatch.objects.filter(freelancer=freelancer)[0]
        self.job_post = workmatch.job_post
        self.job_id = self.job_post.pk

        self.client.post("/api/goodworks/change_workmatch_status/", {'user_id': freelancer_user_id,'job_id': self.job_id, 'status':'yes', 'action_taker': 'freelancer'})
        self.client.post("/api/goodworks/change_workmatch_status/", {'user_id': outsourcer_user_id,'job_id': self.job_id, 'status':'yes', 'action_taker': 'outsourcer'})

    def test_freelancer_with_matches(self):

        response = self.client.post('/api/get_accepted_matches', {'email': 'freelancer@example.com', 'type': 'freelancer'})
        self.assertEqual(response.data[self.job_id]['title'], self.job_post.title)

    def test_outsourcer_with_matches(self):

        response = self.client.post('/api/get_accepted_matches', {'email': 'outsourcer@example.com', 'type': 'outsourcer'})
        self.assertEqual(list(response.data.keys())[0], self.job_post.title)


class GoodfriendsViewTests(APITestCase):
    def setUp(self):
        populate()
        self.goodfriends_form_data = create_goodfriends_form_data("john.johnson@gmail.com")

    def test_match_created(self):
        response = self.client.post("/api/goodfriends-match/", self.goodfriends_form_data, format='json')
        self.assertEqual(response.data["match"], True)

    def test_returns_match_valid(self):
        self.client.post("/api/goodfriends-match/", self.goodfriends_form_data, format='json')
        response = self.client.post("/api/goodfriends/retrieve_friends/", {'email': "john.johnson@gmail.com"}, format='json')
        self.assertEqual(response.data["work_type"], self.goodfriends_form_data["work_type"])


