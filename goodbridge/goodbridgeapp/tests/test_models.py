from django.test import TestCase
from goodbridgeapp.models import *

# Create your tests here.
class SocialValueTests(TestCase):

    def test_social_value_prints_correctly(self):
        social_value = SocialValue.objects.create(socialValueName="value 1")

        self.assertEqual(str(social_value), "value 1")

class UserTests(TestCase):

    def setUp(self):
        
        User.objects.create(firstname="John", surname="Doe",
                            location="UK", email="this@this.com", timeDiff="01:00")

        User.objects.create(firstname="Adam", surname="Adamson",
                            location="US", email="that@that.com", timeDiff="01:00")

        SocialValue.objects.create(socialValueName="value 1")
        SocialValue.objects.create(socialValueName="value 2")

        user_john = User.objects.get(firstname="John")
        user_john.values.set([SocialValue.objects.get(socialValueName="value 1"),
                            SocialValue.objects.get(socialValueName="value 2")])

        user_adam = User.objects.get(firstname="Adam")
        user_adam.values.set([SocialValue.objects.get(socialValueName="value 1"),
                            SocialValue.objects.get(socialValueName="value 2")])

        Freelancer.objects.create(user=user_john)
        freelancer_john = Freelancer.objects.get(user=user_john)

        Outsourcer.objects.create(user=user_adam)
        outsourcer_adam = Outsourcer.objects.get(user=user_adam)
        outsourcer_adam.freelancers.add(user_john.id) # doesn't seem to work
        outsourcer_adam.socialValues.set([SocialValue.objects.get(socialValueName="value 1"),
                                        SocialValue.objects.get(socialValueName="value 2")])

    def testUserCreation(self):

        user = User.objects.get(firstname="John")

        self.assertEqual(user.email, "this@this.com")
        self.assertEqual(user.location, "UK")
        self.assertEqual(user.firstname, "John")
        self.assertEqual(user.values.values()[1]["socialValueName"], "value 2")

    def testFreelancerCreation(self):
        user = User.objects.get(firstname="John")
        freelancer = Freelancer.objects.get(user=user)

        self.assertEqual(freelancer.user.firstname, "John")
        self.assertEqual(freelancer.user.values.values()[1]["socialValueName"], "value 2")

    # def testOutsourcerCreation(self):
    #     user_john = User.objects.get(firstname="John")
    #     user_adam = User.objects.get(firstname="Adam")
    #     outsourcer_adam = Outsourcer.objects.get(user=user_adam)

    #     self.assertEqual(outsourcer_adam.user.firstname, "Adam")
    #     adams_freelancers = outsourcer_adam.freelancers.all() # this returns an empty query set??
    #     #print(values_list)

    #     self.assertEqual(adams_freelancers[0]["firstname"], "John")

class JobTests(TestCase):

    def setUp(self):

        User.objects.create(firstname="Adam", surname="Adamson",
                            location="US", email="that@that.com", timeDiff="01:00")

        user_adam = User.objects.get(firstname="Adam")
        Outsourcer.objects.create(user=user_adam)
        
        JobPost.objects.create(outsourcer=Outsourcer.objects.get(user=user_adam),
                                work="this is work",
                                location="test location",
                                hourlyRate="5.89",
                                description="this is a description",
                                createdAt="23/11/2022")

    def testJobPostCreation(self):
        test_job_post = JobPost.objects.get(work="this is work")

        self.assertEqual(test_job_post.outsourcer.user.firstname, "Adam")
        self.assertEqual(test_job_post.location, "test location")

    

    