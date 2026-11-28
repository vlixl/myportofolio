from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from main.api_views import *

app_name = "api"
urlpatterns = [
    path("auth/token/", obtain_auth_token, 
        name="api_token_auth"),

    path("auth/register/", api_register,
        name="api_register"),

    path("auth/logout/", api_logout,
        name="api_logout"),

    path("projects/", project_list, 
        name="project-list"),

    path("projects/<uuid:project_id>/", project_detail, 
        name="project-detail"),

    path("projects/<uuid:project_id>/star/", project_star, 
        name="project-star"),

    path("achievements/", achievement_list, 
        name="achievement-list"),

    path("achievements/<uuid:achievement_id>/", achievement_detail, 
        name="achievement-detail"),

    path("achievements/<uuid:achievement_id>/star/", achievement_star, 
        name="achievement-star"),
]
