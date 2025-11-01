from django.urls import path
from . import views

app_name = 'resume_maker'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('generate/', views.GenerateResumeView.as_view(), name='generate'),
    path('resume/<int:resume_id>/', views.ResumeDetailView.as_view(), name='detail'),
    path('resume/<int:resume_id>/download/', views.DownloadResumeView.as_view(), name='download'),
    path('preview/', views.PreviewResumeView.as_view(), name='preview'),
    path('templates/', views.TemplateSelectionView.as_view(), name='templates'),
]
