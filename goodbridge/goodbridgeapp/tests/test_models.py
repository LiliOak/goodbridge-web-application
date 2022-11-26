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
        outsourcer_adam.freelancers.add(freelancer_john.id) # expects freelancer.id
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

    def testOutsourcerCreation(self):
        user_john = User.objects.get(firstname="John")
        user_adam = User.objects.get(firstname="Adam")
        outsourcer_adam = Outsourcer.objects.get(user=user_adam)
        freelancer_john = Freelancer.objects.get(user=user_john)

        self.assertEqual(outsourcer_adam.user.firstname, "Adam")
        adams_freelancers = outsourcer_adam.freelancers.all() # this returns an empty query set??

        self.assertEqual(adams_freelancers.count(), 1)
        user = adams_freelancers[0]
        self.assertEqual(user, freelancer_john)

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

        UserJob.objects.create(userJobName="test name")
        user_job = UserJob.objects.get(userJobName="test name")
        user_job.jobPosts.set([JobPost.objects.get(hourlyRate="5.89")])
        user_job.users.set([user_adam])


    def testJobPostCreation(self):
        test_job_post = JobPost.objects.get(work="this is work")

        self.assertEqual(test_job_post.outsourcer.user.firstname, "Adam")
        self.assertEqual(test_job_post.location, "test location")

    def testUserJob(self):
        user_job = UserJob.objects.get(userJobName="test name")
        job_post_id = user_job.jobPosts.values()[0]["id"]
        post = JobPost.objects.get(id=job_post_id)
        user_id = user_job.users.values()[0]["id"]
        user = User.objects.get(id=user_id)

        self.assertEqual(str(user_job), "test name")
        self.assertIsNotNone(user_job)
        self.assertEqual(user_job.userJobName, "test name")
        self.assertEqual(float(post.hourlyRate), 5.89)
        self.assertEqual(user.firstname, "Adam")
        
    def testSkill(self):
        user_job = UserJob.objects.get(userJobName="test name")
        Skill.objects.create(skillName="this is a skill",userJob=user_job)
        skill = Skill.objects.get(skillName="this is a skill")
        skill_job = skill.userJob

        self.assertIsNotNone(skill)
        self.assertIsNotNone(skill_job)

        self.assertEqual(skill_job.userJobName, "test name")

        
class FriendMatchTests(TestCase):

    def setUp(self):
        User.objects.create(firstname="John", surname="Doe",
                            location="UK", email="this@this.com", timeDiff="01:00")

        User.objects.create(firstname="Adam", surname="Adamson",
                            location="US", email="that@that.com", timeDiff="01:00")
        
        user_john = User.objects.get(firstname="John")
        user_adam = User.objects.get(firstname="Adam")

        FriendMatch.objects.create(user1=user_john, user2=user_adam)

    def testFriendMatch(self):
        user_john = User.objects.get(firstname="John")
        friend_match = FriendMatch.objects.get(user1=user_john)
        self.assertEqual(friend_match.user1.firstname, "John")
        self.assertEqual(friend_match.user2.firstname, "Adam")