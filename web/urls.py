# from django.conf.urls import url
from django.urls import re_path as url
from . import views


urlpatterns = [
    url(r'^submit/expense/$', views.submit_expense, name='submit_expense')
]