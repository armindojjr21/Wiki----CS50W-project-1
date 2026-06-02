from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("search_results/", views.search, name="search"),
    path("create_page/", views.create_page, name="create_page"),
    path("wiki/<str:title>/", views.entry, name="entry"),
    path("edit_page/<str:title>/", views.edit_page, name='edit')   
]
