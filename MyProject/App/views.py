from django.shortcuts import render,HttpResponse

# Create your views here.
# def Hello(request,classe):
#     # return HttpResponse("Bonjour <b>"+classe+"</b>")
#     contexte={'c':classe}
#     return render(request,'App/Hello.html',contexte)
def Hello(request):
    # return HttpResponse("Bonjour <b>"+classe+"</b>")
    # contexte={'c':classe}
    return render(request,'App/Hello.html')