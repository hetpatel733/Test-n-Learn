from django.urls import path, re_path, register_converter, reverse
from . import views
from .converters import SKUConverter

app_name = "inventory"

register_converter(SKUConverter, "sku")
urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.product_list, name="product_list"),
    path("products/available/", views.product_avail, name="product_avail"),
    path("categories/", views.category_list, name="category_list"),
    path("suppliers/", views.supplier_list, name="supplier_list"),
    path("products/<int:product_id>/",views.product_detail, name="product_detail"),
    path("suppliers/<int:supplier_id>/",views.supplier_detail, name="supplier_detail"),
    path("categories/<slug:category_name>/",views.category_detail, name="category_detail"),
    path("products/sku/<sku:sku>/",views.product_by_sku,name="product_by_sku"),
    re_path(r"^reports/(?P<year>[0-9]{4})/(?P<month>0[1-9]|1[0-2])/$", views.monthly_report, name="monthly_report"),
    re_path(r"^reports/annual/(?P<year>[0-9]{4})/$", views.yearly_report, name="yearly_report"),

    path(
    "products/search/",
    views.product_search,
    name="product_search",
    ),
]
