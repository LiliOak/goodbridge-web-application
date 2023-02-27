import datetime

from django.test import TestCase
from goodbridgeapp.models import *

class SocialValueTests(TestCase):

    def setUp(self):
        social_value = SocialValue.objects.create(social_value_name="value 1")

    def testPrint(self):
        social_value = SocialValue.objects.get(social_value_name="value 1")
        self.assertEqual(str(social_value), "value 1")


class UserTests(TestCase):

    def setUp(self):
        location = Location()
        location.save()

        john_custom_user = CustomUser.objects.get_or_create(email="this@that.com")[0]
        adam_custom_user = CustomUser.objects.get_or_create(email="that@this.com")[0]

        john_custom_user.save()
        adam_custom_user.save()

        User.objects.create(user=john_custom_user, firstname="John", surname="Doe", location=location, time_diff_tolerance="01:00")

        User.objects.create(user=adam_custom_user, firstname="Adam", surname="Adamson",location=location, time_diff_tolerance="01:00")

        SocialValue.objects.create(social_value_name="value 1")
        SocialValue.objects.create(social_value_name="value 2")

        user_john = User.objects.get(firstname="John")
        user_john.values.set([SocialValue.objects.get(social_value_name="value 1"),
                            SocialValue.objects.get(social_value_name="value 2")])

        user_adam = User.objects.get(firstname="Adam")
        user_adam.values.set([SocialValue.objects.get(social_value_name="value 1"),
                            SocialValue.objects.get(social_value_name="value 2")])

        Freelancer.objects.create(user=user_john)
        freelancer_john = Freelancer.objects.get(user=user_john)

        Outsourcer.objects.create(user=user_adam, company="JP Morgan")
        outsourcer_adam = Outsourcer.objects.get(user=user_adam)

    def testUserCreation(self):
        user = User.objects.get(firstname="John")

        self.assertEqual(user.firstname, "John")
        self.assertEqual(user.values.values()[1]["social_value_name"], "value 2")

    def testFreelancerCreation(self):
        user = User.objects.get(firstname="John")
        freelancer = Freelancer.objects.get(user=user)

        self.assertEqual(freelancer.user.firstname, "John")
        self.assertEqual(freelancer.user.values.values()[1]["social_value_name"], "value 2")

    def testOutsourcerCreation(self):
        user_adam = User.objects.get(firstname="Adam")
        outsourcer_adam = Outsourcer.objects.get(user=user_adam)

        self.assertEqual(outsourcer_adam.user.firstname, "Adam")
        self.assertEqual(outsourcer_adam.user.values.values()[0]["social_value_name"], "value 1")


class JobTests(TestCase):

    def setUp(self):
        location = Location()
        location.save()

        adam_custom_user = CustomUser.objects.get_or_create(email="this@that.com")[0]
        adam_custom_user.save()

        User.objects.create(user=adam_custom_user, firstname="Adam", surname="Adamson",
                            location=location, time_diff_tolerance="01:00")

        user_adam = User.objects.get(firstname="Adam")
        Outsourcer.objects.create(user=user_adam, company="JP Morgan")

        UserJob.objects.create(user_job_name="test name")
        user_job = UserJob.objects.get(user_job_name="test name")

        d = datetime.datetime.now()

        job_post = JobPost(id=1, outsourcer=Outsourcer.objects.get(user=user_adam),
                                location=location,
                                hourly_rate="5.89",
                                description="this is a description",
                                created_at=d)
        job_post.save()
        job_post.job_types.add(user_job)
        job_post.social_values.add(SocialValue.objects.create(social_value_name="value_1"))


    def testJobPostCreation(self):
        test_job_post = JobPost.objects.get(id=1)

        self.assertEqual(test_job_post.outsourcer.user, User.objects.get(firstname="Adam"))

    def testUserJob(self):
        user_job = UserJob.objects.get(user_job_name="test name")
        post = JobPost.objects.get(id=1)
        post_user_job = post.job_types.values()[0]["user_job_name"]

        self.assertEqual(str(user_job), "test name")
        self.assertIsNotNone(user_job)
        self.assertEqual(user_job.user_job_name, "test name")
        self.assertEqual(float(post.hourly_rate), 5.89)
        self.assertEqual(post_user_job, "test name")
        self.assertEqual(post_user_job, str(user_job))
        
    def testSkill(self):
        user_job = UserJob.objects.get(user_job_name="test name")
        Skill.objects.create(skill_name="this is a skill",user_job=user_job)
        skill = Skill.objects.get(skill_name="this is a skill")
        skill_job = skill.user_job

        self.assertIsNotNone(skill)
        self.assertIsNotNone(skill_job)

        self.assertEqual(skill_job.user_job_name, "test name")

        
class FriendMatchTests(TestCase):

    def setUp(self):
        location = Location()
        location.save()

        john_custom_user = CustomUser.objects.get_or_create(email="this@that.com")[0]
        adam_custom_user = CustomUser.objects.get_or_create(email="that@this.com")[0]


        john_custom_user.save()
        adam_custom_user.save()

        User.objects.create(user=john_custom_user ,firstname="John", surname="Doe",
                            location=location, time_diff_tolerance="01:00")

        User.objects.create(user=adam_custom_user, firstname="Adam", surname="Adamson",
                            location=location, time_diff_tolerance="01:00")
        
        user_john = User.objects.get(firstname="John")
        user_adam = User.objects.get(firstname="Adam")

        FriendMatch.objects.create(user1=user_john, user2=user_adam)

    def testFriendMatch(self):
        user_john = User.objects.get(firstname="John")
        friend_match = FriendMatch.objects.get(user1=user_john)
        self.assertEqual(friend_match.user1.firstname, "John")
        self.assertEqual(friend_match.user2.firstname, "Adam")