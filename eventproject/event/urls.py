

from django.urls import path
from event.views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', home ,name='home'),
    path('log_inpage/', log_inpage ,name='log_inpage'),
    path('sign_uppage/', sign_uppage ,name='sign_uppage'),
    path('logoutpage/', logoutpage ,name='logoutpage'),


    path('catagory/', catagory ,name='catagory'),
    path('add_catagory/', add_catagory ,name='add_catagory'),
    path('edit_catagory/<int:id>/', edit_catagory ,name='edit_catagory'),
    path('delete_catagory/<int:id>/', delete_catagory ,name='delete_catagory'),

    path('eventlist/', eventlist ,name='eventlist'),
    path('addevent/', addevent ,name='addevent'),
    path('edit_event/<int:id>/', edit_event ,name='edit_event'),
    path('delete_event/<int:id>/', delete_event ,name='delete_event'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
