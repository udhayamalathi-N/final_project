from django.shortcuts import render
from app.models import category,Articles

# Create your views here.
def home(request):
    context={
        'articles':Articles.objects.filter(status='published',is_treanding=True).order_by('updated_at'),
        'not_treanding_articles':Articles.objects.filter(status='pulished',is_treanding=False)
    }
    return render (request,'home.html',context)

def category_articles(request,cat):
    # return render(request,'category.html')
     var=category.objects.get(name=cat)
     data={
          'articles':Articles.objects.filter(category=var.id)
     }
     return render(request,'category.html',data)