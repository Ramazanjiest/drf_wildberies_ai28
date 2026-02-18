from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MinLengthValidator, MaxValueValidator


USER_STATUS = (
('gold', 'gold'),
('silver', 'silver'),
('bronze', 'bronze'),
('simple', 'simple'),
)

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(region='KG', default='+996')
    age = models.SmallIntegerField(default=0, validators=[MinValueValidator(18),
                                                          MaxValueValidator(80)])
    profile_pic = models.ImageField()
    status = models.CharField(max_length=10, choices=USER_STATUS, default='silver')

    def __str__(self):
        return self.username

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField()

    def __str__(self):
        return self.category_name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    sub_category_name = models.CharField(max_length=32)

    def __str__(self):
        return self.sub_category_name

class Product(models.Model):
    sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField()
    product_video = models.FileField()
    price = models. PositiveSmallIntegerField(default=0)
    description = models.TextField(null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.sub_category}: {self.product_name}'

    def get_avg_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return  sum([reviews.rating  for review in reviews]) / reviews.count()
        return 0

    def get_count_rating(self):
        reviews = self.reviews.all()
        if reviews.exists():
            return reviews.count()
        return 0

class Images(models.Model):
    Product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='images')
    Image = models.ImageField()

class Reviews(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='reviews')
    comment = models.TextField(null=True, blank=True)
    rating = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1,6)],
                                              null=True, blank=True)
    def __str__(self):
        return f'{self.user}: {self.product}'


class ReviewImage(models.Model):
    review = models.ForeignKey(Reviews, on_delete=models.CASCADE, related_name='review_image')
    image = models.ImageField()

class Cart(models.Model):
    User = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

    def get_all_sum(self):
        items = self.items.all()
        all_sum = sum([i.get_sum_product() for i in items])
        discount = 0
        if self.user == 'gold':
            discount = 0.70
        elif self.user.status == 'silver':
            discount = 0.50
        elif self.user.status == 'bronze':
            discount = 0.20

        discount_sum = (discount - 1)
        return round(all_sum * discount_sum)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE,related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f'{self.cart}: {self.product}'

    def get_sum_product(self):
        return self.quantity * self.product.price


class Favorite(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.user}: {self.product}'
