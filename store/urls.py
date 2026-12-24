from django.urls import path
from rest_framework_nested import routers

from . import views

# urlpatterns = [
#     path('products/', views.ProductList.as_view()),
#     path('products/<int:pk>',views.ProductDetail.as_view()),
#     path('categories/',views.CategoryList.as_view()),
#     path('categories/<int:pk>', views.CategoryDetail.as_view())
#
# ]


router = routers.DefaultRouter()
router.register('products',views.ProductViewSet,basename='product')
router.register('categories',views.CategoryViewSet,basename='category')
router.register('carts',views.CartViewSet,basename='cart')

product_router = routers.NestedDefaultRouter(router,'products',lookup='product')
product_router.register('comments',views.CommentViewSet,basename='product-comments')

cart_item_router = routers.NestedDefaultRouter(router,'carts',lookup='cart')
cart_item_router.register('items',views.CartItemViewSet,basename='cart-items')

urlpatterns = router.urls + product_router.urls+cart_item_router.urls

