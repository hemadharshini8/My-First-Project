from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy


def home(request):
    return render(request, "core/home.html")


class SimpleLoginView(LoginView):
    template_name = "core/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy("dashboard")


@login_required
def dashboard(request):
    return render(request, "core/dashboard.html")


def new_notification_have_or_not(request):
    company_id = request.GET.get("companyId")
    user_id = request.GET.get("userId")
    payload = {
        "companyId": company_id,
        "userId": user_id,
        "has_notification": False,
    }
    return JsonResponse(payload)

# Create your views here.
