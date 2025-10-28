from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .antlr.interpreter import ejecutar_codigo

def index(request):
    resultado = None
    codigo = ""
    error = None
    if request.method == "POST":
        codigo = request.POST.get("codigo", "")
        try:
            resultado = ejecutar_codigo(codigo)
        except Exception as e:
            error = str(e)
    return render(request, "calculadora_app/index.html", {
        "resultado": resultado,
        "codigo": codigo,
        "error": error,
    })
