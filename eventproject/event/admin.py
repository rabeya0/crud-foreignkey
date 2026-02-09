from django.contrib import admin
from event.models import *


admin.site.register([EventUserModel,EventModel,CategoryModel])
