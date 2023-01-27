from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

<<<<<<< HEAD
from .models import CustomUser, User, SocialValue
=======
from .models import CustomUser, User, Location, SocialValue, Freelancer, Outsourcer, UserJob, JobPost, Skill, WorkMatch, \
    SkillSet, FriendMatch
>>>>>>> main
from .forms import CustomUserCreationForm, CustomUserChangeForm


class CustomUserAdmin(BaseUserAdmin):
    form = CustomUserChangeForm
    add_form = CustomUserCreationForm

    list_display = ('email', 'is_staff',  'is_superuser')
    list_filter = ('is_superuser',)

    fieldsets = (
        (None, {'fields': ('email', 'is_staff', 'is_superuser', 'password')}),
        ('Groups', {'fields': ('groups',)}),
        ('Permissions', {'fields': ('user_permissions',)}),
    )
    add_fieldsets = (
        (None, {'fields': ('email', 'is_staff', 'is_superuser', 'password1', 'password2')}),
        ('Groups', {'fields': ('groups',)}),
        ('Permissions', {'fields': ('user_permissions',)}),
    )

    search_fields = ('email',)
    ordering = ('email',)
    filter_horizontal = ()


class UserAdmin(admin.ModelAdmin):
    list_display = ('user', 'firstname', 'surname', 'location')

class SocialValueAdmin(admin.ModelAdmin):
    list_display = ('social_value_name',)


class LocationAdmin(admin.ModelAdmin):
    list_display = ('location',)


class SocialValueAdmin(admin.ModelAdmin):
    list_display = ('social_value_name',)


class FreelancerAdmin(admin.ModelAdmin):
    list_display = ('user',)


class OutsourcerAdmin(admin.ModelAdmin):
    list_display = ('user',)


class UserJobAdmin(admin.ModelAdmin):
    list_display = ('user_job_name',)


class JobPostAdmin(admin.ModelAdmin):
    list_display = ('outsourcer', 'title', 'work_type', 'location',
                    'hourly_rate', 'description', 'created_at')


class SkillAdmin(admin.ModelAdmin):
    list_display = ('skill_name', 'user_job')


class WorkMatchAdmin(admin.ModelAdmin):
    list_display = ('freelancer', 'outsourcer', 'job_post')


class SkillSetAdmin(admin.ModelAdmin):
    list_display = ('user_id', 'user_status', 'user_job', 'skill', 'required')


class FriendMatchAdmin(admin.ModelAdmin):
    list_display = ('user1', 'user2')


admin.site.register(User, UserAdmin)
admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Location, LocationAdmin)
admin.site.register(SocialValue, SocialValueAdmin)
admin.site.register(Freelancer, FreelancerAdmin)
admin.site.register(Outsourcer, OutsourcerAdmin)
admin.site.register(UserJob, UserJobAdmin)
admin.site.register(JobPost, JobPostAdmin)
admin.site.register(Skill, SkillAdmin)
admin.site.register(WorkMatch, WorkMatchAdmin)
admin.site.register(SkillSet, SkillSetAdmin)
admin.site.register(FriendMatch, FriendMatchAdmin)


