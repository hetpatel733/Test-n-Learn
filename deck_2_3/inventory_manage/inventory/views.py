import json
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt

def home(request):
    print("Method:", request.method)
    print("Path:", request.path)
    print("Headers:", request.headers)
    print("Query parameters:", request.GET)
    print("Cookies:", request.COOKIES)

    return HttpResponse("Inventory Management System")

@csrf_exempt
def product_list(request):

    if request.method == "GET":
        return JsonResponse(PRODUCTS, safe=False)

    elif request.method == "POST":

        try:
            data = json.loads(request.body)

            if not isinstance(data, dict):
                raise ValueError("Expected a JSON object")

            name = data["name"]
            price = data["price"]
            quantity = data["quantity"]

            if not isinstance(name, str) or not name.strip():
                raise ValueError("Name is required")

            if type(price) not in (int, float) or not 0 <= price < float("inf"):
                raise ValueError("Invalid price")

            if type(quantity) is not int or quantity < 0:
                raise ValueError("Invalid quantity")

        except (ValueError, KeyError, TypeError):
            return JsonResponse(
                {"error": "Invalid product data"},
                status=400
            )

        product = {
            "id": max(
                (p["id"] for p in PRODUCTS),
                default=0
            ) + 1,
            "name": name.strip(),
            "price": price,
            "quantity": quantity,
        }

        PRODUCTS.append(product)

        return JsonResponse(product, status=201)

    return JsonResponse(
        {"error": "Method not allowed"},
        status=405,
        headers={"Allow": "GET, POST"}
    )


def category_list(request):
    return HttpResponse("categories List")

def supplier_list(request):
    return HttpResponse("Supplier List")

def product_detail(request, product_id):
    for product in PRODUCTS:
        if product["id"] == product_id:
            return JsonResponse(product)

    return JsonResponse(
        {"error": "Product not found"},
        status=404
    )

def supplier_detail(request, supplier_id):
    return HttpResponse(f"displaying the product with supplier ID: {supplier_id}")

def category_detail(request, category_name):
    return HttpResponse(f"displaying the product with Category Name: {category_name}")

def product_by_sku(request, sku):
    return HttpResponse(f"Product SKU: {sku}")

def monthly_report(request, year, month):
    print(type(year))
    print(type(month))

    return HttpResponse(
        f"Inventory report for {month}/{year}"
    )

def yearly_report(request, year):
    print(type(year))

    return HttpResponse(
        f"Inventory report for Year: {year}"
    )

def product_search(request):
    queryq = request.GET.get("q", "")
    queryprice = int(request.GET.get("max_price", ""))
    if queryprice<0:
        return JsonResponse(
                {"error": "Please enter valid positive number"},
                status=404
            )

    results = [
        product for product in PRODUCTS
        if queryq.lower() in product["name"].lower() and queryprice>=product["price"]
    ]

    if not results:
        return JsonResponse({
            "error":"No Product Exists with match"
        })

    return JsonResponse(results, safe=False)

def product_avail(request):
    availprod = [
        product for product in PRODUCTS
        if product["quantity"] > 0
    ]

    return JsonResponse(availprod, safe=False)

PRODUCTS = [
    {"id": 1, "name": "Keyboard", "price": 800, "quantity": 15},
    {"id": 2, "name": "Mouse", "price": 400, "quantity": 20},
    {"id": 3, "name": "Monitor", "price": 7000, "quantity": 5},
    {"id": 4, "name": "USB Cable", "price": 150, "quantity": 0},
]