
import json
from pathlib import Path
from django.shortcuts import render
from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import redirect
from .models import Contact

# Create your views here.

def contact_list(request):
    if request.method == "POST":
        name = request.POST.get("name","").strip()
        phone = request.POST.get("phone","").strip()
        email = request.POST.get("email","").strip()
        if name and phone:
            Contact.objects.create(name=name, phone=phone, email=email)
        return redirect("contact_list")

    q = request.GET.get("q","").strip()
    contacts = Contact.objects.order_by("name")
    if q:
        contacts = contacts.filter(name__icontains=q) | contacts.filter(phone__icontains=q)
    return render(request, "contacts/index.html", {"contacts": contacts, "query": q})

def delete_contact(request, pk):
    Contact.objects.filter(pk=pk).delete()
    return redirect("contact_list")

def save_to_json(request):
    data = list(Contact.objects.order_by("id").values("id","name","phone","email"))
    file_path = Path(settings.BASE_DIR) / "contacts_backup.json"
    file_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return JsonResponse({"saved": len(data), "file": str(file_path)})