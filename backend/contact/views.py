from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.mail import send_mail
from .models import ContactMessage

ADMIN_EMAIL = "youremailhere@googlemail.com"

@csrf_exempt
def process_php(request):
    if request.method != "POST":
        return JsonResponse({})
    if request.GET.get("send") != "comments":
        return JsonResponse({})
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    website = request.POST.get("website", "").strip()
    comment = request.POST.get("comment", "").strip()
    if not name or not email or not comment:
        return JsonResponse({"frm_check": "error", "msg": "Please fill in all required fields!"})
    from django.core.validators import validate_email
    from django.core.exceptions import ValidationError
    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({"frm_check": "error", "msg": "Please enter a valid email address!"})
    subject = "New Contact Us Message: " + name
    message = "Name: " + name + "\n" + email + "\n" + "Website: " + website + "\n" + "Message: " + comment
    try:
        send_mail(subject, message, email, [ADMIN_EMAIL], fail_silently=True)
    except Exception:
        pass
    try:
        ContactMessage.objects.create(name=name, email=email, website=website, comment=comment)
    except Exception:
        pass
    return JsonResponse({})
