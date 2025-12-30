from django.contrib import admin
from app.models import category,Articles

# Register your models here.
class CategoryAdmin(admin.ModelAdmin):
    list_display=['name','created_at']

class ArticleAdmin(admin.ModelAdmin):
    list_display=['title','author','category','updated_at','status','is_treanding']
    # prepopulated_fields={
    #     'sulg':('title',)
    # }
admin.site.register(category,CategoryAdmin)
admin.site.register(Articles,ArticleAdmin)
