from django.shortcuts import render

def loan_home(request):
    result = None

    if request.method == "POST":
        P = float(request.POST.get("principal", 0))
        R = float(request.POST.get("rate", 0))
        T = float(request.POST.get("time", 0))

        si = (P * R * T) / 100
        total = P + si

        result = {
            "principal": round(P, 2),
            "rate": R,
            "time": T,
            "si": round(si, 2),
            "total": round(total, 2),
        }

    return render(request, "loans/loan_home.html", {"result": result})
