from app.models import category
def extract_categories(request):
    return{'categories':category.objects.all()}