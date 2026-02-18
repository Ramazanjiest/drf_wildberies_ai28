from rest_framework import serializers
from .models import (UserProfile, Category, SubCategory, Product,Images, ReviewImage,Reviews,Cart,CartItem,Favorite)

from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'age',
                  'phone_number', 'status']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['username']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id','category_name','category_image']

class SubCategorySerializer(serializers.ModelSerializer):
    category = CategorySerializer()
    class Meta:
        model = SubCategory
        fields = ['id','category','sub_category_name']

class ImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Images
        fields = ['id','Image']

class ProductListSerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer()
    get_avg_rating = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id','product_name','sub_category', 'product_image','price','get_avg_rating','get_count_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()

class ProductDetailSerializer(serializers.ModelSerializer):
    sub_category = SubCategorySerializer()
    images = ImagesSerializer(read_only=True,many=True)
    owner = UserProfileSerializer()

    class Meta:
        model = Product
        fields = ['id','product_name','sub_category', 'product_image','product_video','price','description','owner','images']

class ReviewImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewImage
        fields = ['id','image']

class ReviewsSerializer(serializers.ModelSerializer):
    user = UserProfileSerializer()
    review_image = ReviewImageSerializer(read_only=True,many=True)
    class Meta:
        model = Reviews
        fields = ['id','user','product','comment','rating','review_image']

class CartItemSerializer(serializers.ModelSerializer):

    class Meta:
        model = CartItem
        fields = ['product','quantity']


class CartItemSimpleSerializer(serializers.ModelSerializer):
    product = ProductListSerializer()
    get_sum_product = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['product', 'quantity', 'get_sum_product']

    def get_sum_product(self,obj):
        return obj.get_sum_product()

class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(read_only=True,many=True)
    user = UserProfileSerializer
    get_all_sum = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'user', 'items', 'get_all_sum']

    def get_all_sum(self,obj):
        return obj.get_all_sum()

class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'