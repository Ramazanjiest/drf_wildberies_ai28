from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet,CategoryViewSet,CartViewSet,CartItemViewSet,ProductListViewSet,ProductDetailViewSet,ImagesViewSet,ReviewImageViewSet,ReviewsViewSet,FavoriteViewSet, SubCategoryViewSet,CustomLoginView,RegisterView,LogoutView)


router = routers.DefaultRouter()
router.register('user-profile',UserProfileViewSet,basename='user-profile')
router.register('category',CategoryViewSet,basename='category')
router.register('images',ImagesViewSet,basename='images')
router.register('reviews',ReviewsViewSet,basename='reviews')
router.register('review_image',FavoriteViewSet,basename='review_image')
router.register('favorite',FavoriteViewSet,basename='favorite')
router.register('sub-category',SubCategoryViewSet,basename='sub-category')

urlpatterns = [
    path('', include(router.urls)),
    path('register/',RegisterView.as_view(),name='register'),
    path('login/',CustomLoginView.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),

    path('product/',ProductListViewSet.as_view(),name='product_list'),
    path('product/<int:pk>',ProductDetailViewSet.as_view(),name='product_detail'),

    path('cart/', CartViewSet.as_view({'get': 'retrieve'}), name='cart_detail'),

    path('cart_items/', CartItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_item_list'),
    path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),
]


