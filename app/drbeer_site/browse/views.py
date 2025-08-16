from django.shortcuts import render
from django.views.decorators.http import require_GET
from django import forms
from django.conf import settings
import requests

class BrowseForm(forms.Form):
    url = forms.URLField(label="URL", required=True,
                         widget=forms.URLInput(attrs={"class":"input","placeholder":"https://example.com"}))

@require_GET
def browse_home(request):
    form = BrowseForm()
    return render(request,"browse/home.html",{"form":form,"html":None})

@require_GET
def browse_fetch(request):
    form = BrowseForm(request.GET or None)
    html = None; error=None
    if form.is_valid():
        url = form.cleaned_data["url"]
        proxies = {"http":settings.HTTP_PROXY,"https":settings.HTTP_PROXY} if settings.HTTP_PROXY else None
        try:
            r = requests.get(url, proxies=proxies, timeout=20,
                             headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"})
            r.raise_for_status()
            html = r.text
        except Exception as e:
            error = str(e)
    return render(request,"browse/home.html",{"form":form,"html":html,"error":error})
