import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE',
                      'goodbridge.settings')

import django
django.setup()
from goodbridgeapp.models import SocialValue, User, Freelancer, Outsourcer, JobPost, UserJob, Skill, FriendMatch, Location, WorkMatch, FreelancerSkillSet, OutsourcerSkillSet, CustomUser
import datetime
import pytz


def populate():

    social_values = [
        "Climate Justice", "COVID19", "Feminism", "Food Insecurity", "Homelessness", "LGBTQIA+ Rights",
        "Mental Health", "Poverty Eradication", "Racial Justice", "Disability Right", "Refugee Crisis",
        "Reproductive Rights", "Sexual Health", "Voting Rights", "Other",
    ]

    locations = [
        "AFRICA", "ANTARCTICA", "ASIA", "EUROPE", "NORTH_AMERICA", "SOUTH_AMERICA", "OCEANIA",
    ]

    user_jobs = [
        {"user_job_name": "Admin Support",
         "skills": [
             "Receive and direct visitors",
             "Create spreadsheets and presentations",
             "Be proficient in Microsoft Word",
             "Be proficient in Microsoft Excel",
             "Be proficient in Microsoft Powerpoint",
             "Field telephone and email enquiries using an email system (e.g. Microsoft Outlook)",
             "Keep diaries and arrange appointments",
             "Organise travel and accommodation for staff and external contacts",
             "Use content management systems (CMS) to maintain and update websites and internal databases"]},

        {"user_job_name": "Animation",
         "skills": [
             "2D/3D animation",
             "Stop motion and computer-generated animation",
             "CGI software (Photoshop, 3ds Max, Maya etc.)",
             "Story-boarding",
             "Storytelling, and character development techniques"]},

        {"user_job_name": "Education",
         "skills": [
             "Ample creativity and imagination",
             "Patience with students and audiences",
             "The ability to build curriculums and design workshops",
             "The ability to translate complex material into digestible content",
             "A dedication to cultivating inclusive and accessible classroom or workshop environments"]},

        {"user_job_name": "Illustrator",
         "skills": [
             "Experience using computer-aided design (CAD) software",
             "Drawing, painting and digital drawing skills",
             "Knowledge of image editing and design software such as Adobe Illustrator and Photoshop",
             "Strong conceptual and artistic skills"]},

        {"user_job_name": "Graphic/Logo Design",
         "skills": [
             "Familiar with composition, marketing, and drawing",
             "Able to create concepts for both product and web solutions",
             "Proficient in Photoshop",
             "Proficient in InDesign",
             "Proficient in Canva",
             "Proficient in Adobe Illustrator"]},

        {"user_job_name": "Photography",
         "skills": [
             "Experience capturing portraits",
             "Experience capturing nature",
             "Experience with travel photography",
             "A substantial portfolio of work",
             "Proficiency with complex camera equipment",
             "Relative fitness and stamina to work long hours",
             "The ability to set up and position complex lighting",
             "A keen eye for when and where to set up and take pictures",
             "Proficiency in photo-editing software such as Premiere, After Effects, Photoshop, and Illustrator"]},

        {"user_job_name": "PR",
         "skills": [
             "Manage the reputation of a company",
             "Write press releases",
             "Deal with press enquiries",
             "Calmly and effectively manage crises",
             "Write and edit promotional materials such as leaflets, brochures, speeches, and newsletters"]},

        {"user_job_name": "Social Media Manager/ Brand Specialist/ SEO Professional",
         "skills": [
             "Expertly use LinkedIn",
             "Expertly use Facebook",
             "Expertly use Twitter",
             "Expertly use Pinterest",
             "Expertly use Instagram",
             "Expertly use Tiktok",
             "Expertly use YouTube",
             "Analyse competitors",
             "Track social media analytics and compile reports",
             "Plan digital campaigns to build community online",
             "Produce innovative daily content",
             "Manage and allocate budgets",
             "Conduct, understand, and translate market research",
             "Optimise copy and landing pages for search engine optimisation",
             "Perform ongoing keyword research",
             "Identify strategies, techniques and tactics to increase the number of visitors to a website",
             "Obtain a high-ranking placement in the results page of search engines"]},

        {"user_job_name": "UX/UI Design/ Web Design/ Front End Developer",
         "skills": [
             "Create and prioritise user-centered designs",
             "Create user flows, wireframes, prototypes, and mockups",
             "Collect, research, investigate, and evaluate user requirements",
             "Create and code websites using HTML/CSS/JavaScript",
             "Effectively liaise with designers and programmers for web-based projects",
             "Strike a balance between functional and aesthetic design",
             "Combine text with sounds, pictures, graphics and video clips",
             "Create design and layout of a website or web page to meet business specifications",
             "Keep the site up to date",
             "Understanding of both graphic design and computer programming",
             "Ensure web design is optimised for smartphones"]},

        {"user_job_name": "Videography/ Video Editing",
         "skills": [
             "Excellent computer/ technical literacy",
             "Proficiency with complex camera equipment",
             "Experience with Adobe products including Premiere, After Effects, Photoshop, and Illustrator",
             "Experience cutting and editing recorded footage using features such as colour corrections",
             "Experience creating motion and title graphics",
             "Experience editing audio tracks using software such as Garage Band",
             "Excellent interpersonal skills",
             "Relative fitness and stamina to work long hours"
             ]},

        {"user_job_name": " Visual/ Mixed Media Art",
         "skills": [
             "Painting",
             "Drawing",
             "Printmaking",
             "Sculpture",
             "Ceramics",
             "Crafts",
             "Coloured Pencils",
             "Acrylic",
             "Watercolor",
             "Ink",
             "Collage",
             "3D sculpture/ installation art",
             "Online interactive art",
             "Clay"]},

        {"user_job_name": "Writing/ Copywriting/ Blogging",
         "skills": [
             "Demonstrate strong writing, grammatical, and proofreading skills",
             "Perform background research as needed",
             "Generate, research, and pitch ideas for posts",
             "Write, edit, and publish content",
             "Promote new posts using advertisements, emails, and social media",
             "Advocate and educate others about interests, products, or services",
             "Collaborate and work within a team",
             "Assist with SEO optimisation"]},
    ]

    users = [
        {"firstname": "John",
         "surname": "Johnson",
         "email": "john.johnson@gmail.com",
         "location": "Europe",
         "timezone": pytz.timezone("Europe/London"),
         "time_diff_tolerance": datetime.time(3, 0, 0),
         "bio": "Every moment is a miracle and my photos capture this beauty.",
         "values": ["Sexual Health", "Mental Health", "Disability Right"],
         "freelancer_data": {
             "hourly_rate": "£20-£30",
             "time_diff_tolerance": datetime.time(3, 0, 0),
             "skill_set": [
                 {"user_job": "Photography",
                  "skills": ["Experience capturing portraits",
                             "Experience capturing nature", ]},

                 {"user_job": "Admin Support",
                  "skills": ["Be proficient in Microsoft Word",
                             "Be proficient in Microsoft Excel", ]},
             ]
         },
         "outsourcer_data": None},

        {"firstname": "Tom",
         "surname": "Tomlinson",
         "email": "tom.tomlinson@gmail.com",
         "location": "Europe",
         "timezone": pytz.timezone("Europe/Riga"),
         "time_diff_tolerance": datetime.time(2, 0, 0),
         "bio": "I like taking photos of the wild and also animate various stories.",
         "values": ["Sexual Health", "Climate Justice"],
         "freelancer_data": {
             "hourly_rate": "£20-£30",
             "time_diff_tolerance": datetime.time(2, 0, 0),
             "skill_set": [
                 {"user_job": "Photography",
                  "skills": ["Experience capturing nature", ]},

                 {"user_job": "Animation",
                  "skills": ["Stop motion and computer-generated animation",
                             "CGI software (Photoshop, 3ds Max, Maya etc.)",
                             "Story-boarding", ]},
             ]
         },
         "outsourcer_data": None},

        {"firstname": "Andy",
         "surname": "Anderson",
         "email": "andy.anderson@gmail.com",
         "location": "Europe",
         "timezone": pytz.timezone("Europe/Amsterdam"),
         "time_diff_tolerance": datetime.time(1, 30, 0),
         "bio": "I was inspired to help people understand themselves better via photography and created a company named The Great Lens for this cause.",
         "values": ["COVID19", "Mental Health", "Voting Rights"],
         "freelancer_data": None,
         "outsourcer_data": {
             "company": "The Great Lens"
         }},
    ]

    job_posts = [
        {"outsourcer": "andy.anderson@gmail.com",
         "title": "Christmas Fair Photography",
         "location": "Europe",
         "hourly_rate": "£20-£30",
         "description": "The Christmas fair should be photographed on the 23th December.",
         "created_at": datetime.datetime(2022, 10, 27, 12, 0, 0, tzinfo=pytz.UTC),
         "job_types": ["Photography", ],
         "social_values": ["Sexual Health", "Mental Health"],
         "time_diff_tolerance": datetime.time(1, 30, 0),
         "skill_set": [
             {"user_job": "Photography",
              "skills": [("Experience capturing portraits", True),
                         ("Experience capturing nature", True)]}
         ]}
    ]

    new_social_values = [add_social_value(value) for value in social_values]
    new_locations = [add_location(location) for location in locations]
    new_user_jobs = [add_user_job(user_job) for user_job in user_jobs]
    new_users = [add_custom_user(user) for user in users]
    new_job_posts = [add_job_post(job_post) for job_post in job_posts]


def add_social_value(name):
    social_value = SocialValue.objects.get_or_create(social_value_name=name)[0]
    social_value.save()
    return social_value


def add_location(name):
    location = Location.objects.get_or_create(location=name)[0]
    location.save()
    return location


def add_user_job(dictionary):
    user_job = UserJob.objects.get_or_create(user_job_name=dictionary["user_job_name"])[0]
    user_job.save()

    for skill in dictionary["skills"]:
        data_dictionary = {"skill_name": skill, "user_job": user_job}
        add_skill(data_dictionary)

    return user_job


def add_skill(dictionary):
    skill = Skill.objects.get_or_create(skill_name=dictionary["skill_name"], user_job=dictionary["user_job"])[0]
    skill.save()
    return skill


def add_custom_user(dictionary):
    custom_user = CustomUser.objects.get_or_create(email=dictionary["email"])[0]
    custom_user.save()

    data_dictionary = dictionary.copy()
    data_dictionary["custom_user"] = custom_user
    add_user(data_dictionary)

    return custom_user


def add_user(dictionary):
    location = Location.objects.get(location=dictionary["location"])
    time_diff_tolerance = dictionary["time_diff_tolerance"]
    user = User.objects.get_or_create(user=dictionary["custom_user"], location=location, time_diff_tolerance=time_diff_tolerance)[0]
    user.firstname = dictionary["firstname"]
    user.surname = dictionary["surname"]
    user.timezone = dictionary["timezone"]
    user.time_diff_tolerance = dictionary["time_diff_tolerance"]
    user.bio = dictionary["bio"]

    for value_name in dictionary["values"]:
        value = SocialValue.objects.get(social_value_name=value_name)
        user.values.add(value)

    user.save()

    dictionary["user"] = user
    if dictionary["freelancer_data"] is not None:
        add_freelancer(dictionary)
    if dictionary["outsourcer_data"] is not None:
        add_outsourcer(dictionary)

    return user


def add_freelancer(dictionary):
    freelancer = Freelancer.objects.get_or_create(user=dictionary["user"])[0]
    freelancer.hourly_rate = dictionary["freelancer_data"]["hourly_rate"]
    freelancer.time_diff_tolerance = dictionary["freelancer_data"]["time_diff_tolerance"]
    freelancer.save()

    data_dictionary = dictionary.copy()
    data_dictionary["freelancer"] = freelancer

    for user_job_description in dictionary["freelancer_data"]["skill_set"]:
        user_job = UserJob.objects.get(user_job_name=user_job_description["user_job"])

        for skill_name in user_job_description["skills"]:
            data_dictionary["skill"] = Skill.objects.get(skill_name=skill_name, user_job=user_job)
            add_freelancer_skill_set(data_dictionary)

    return freelancer


def add_freelancer_skill_set(dictionary):
    freelancer_skill_set = FreelancerSkillSet.objects.get_or_create(freelancer=dictionary["freelancer"],
                                                                    skill=dictionary["skill"])[0]
    freelancer_skill_set.save()
    return freelancer_skill_set


def add_outsourcer(dictionary):
    outsourcer = Outsourcer.objects.get_or_create(user=dictionary["user"],
                                                  company=dictionary["outsourcer_data"]["company"])[0]
    return outsourcer


def add_job_post(dictionary):
    corresponding_custom_user = CustomUser.objects.get(email=dictionary["outsourcer"])
    corresponding_user = User.objects.get(user=corresponding_custom_user)
    outsourcer = Outsourcer.objects.get(user=corresponding_user)
    location = Location.objects.get(location=dictionary["location"])

    job_post = JobPost.objects.get_or_create(outsourcer=outsourcer,
                                             title=dictionary["title"],
                                             location=location,
                                             hourly_rate=dictionary["hourly_rate"],
                                             description=dictionary["description"],
                                             time_diff_tolerance=dictionary["time_diff_tolerance"])[0]

    job_post.created_at = dictionary["created_at"]

    for user_job_required in dictionary["skill_set"]:
        user_job = UserJob.objects.get(user_job_name=user_job_required["user_job"])
        job_post.job_types.add(user_job)

    for value_name in dictionary["social_values"]:
        value = SocialValue.objects.get(social_value_name=value_name)
        job_post.social_values.add(value)

    job_post.save()

    data_dictionary = dictionary.copy()
    data_dictionary["outsourcer"] = outsourcer
    data_dictionary["job_post"] = job_post

    for user_job_description in dictionary["skill_set"]:
        user_job = UserJob.objects.get(user_job_name=user_job_description["user_job"])

        for skill_name, requirement in user_job_description["skills"]:
            data_dictionary["skill"] = Skill.objects.get(skill_name=skill_name, user_job=user_job)
            data_dictionary["required"] = requirement
            add_outsourcer_skill_set(data_dictionary)

    return job_post


def add_outsourcer_skill_set(dictionary):
    outsourcer_skill_set = OutsourcerSkillSet.objects.get_or_create(outsourcer=dictionary["outsourcer"],
                                                                    job_post=dictionary["job_post"],
                                                                    skill=dictionary["skill"],
                                                                    required=dictionary["required"])[0]
    outsourcer_skill_set.save()
    return outsourcer_skill_set


if __name__ == '__main__':
    print("Starting Goodbridge population script...")
    populate()
    print("Done")
