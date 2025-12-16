from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [

    path('add_observateur/', views.add_observateur, name='add_observateur'),
    path('list_observateur/', views.list_observateur, name='list_observateur'),
    path('detail_observateur/<str:pk>', views.detail_observateur, name='detail_observateur'),
    path('update_observateur/<str:pk>', views.update_observateur, name='update_observateur'),
    path('delete_observateur/<str:pk>', views.delete_observateur, name='delete_observateur'),

    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT, )
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT, )

