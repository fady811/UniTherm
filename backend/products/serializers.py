from rest_framework import serializers
from .models import Category, Product, ProductImage


def build_absolute_url(request, path):
    """Return full absolute URL for a media file path."""
    if not path:
        return None
    if request:
        return request.build_absolute_uri(path)
    return path


class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'sort_order', 'is_active', 'product_count']

    def get_product_count(self, obj):
        return obj.products.filter(is_active=True).count()


class ProductImageSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text', 'sort_order']

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image:
            return build_absolute_url(request, obj.image.url)
        return None


class ProductListSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    main_image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'title', 'slug', 'short_description', 'main_image', 'category', 'is_featured', 'is_active', 'sort_order']

    def get_main_image(self, obj):
        request = self.context.get('request')
        if obj.main_image:
            return build_absolute_url(request, obj.main_image.url)
        return None


class ProductDetailSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    main_image = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = [
            'id', 'title', 'slug', 'short_description', 'full_description',
            'features', 'applications', 'benefits', 'main_image',
            'images', 'category', 'is_featured', 'is_active', 'sort_order',
            'created_at', 'updated_at'
        ]

    def get_main_image(self, obj):
        request = self.context.get('request')
        if obj.main_image:
            return build_absolute_url(request, obj.main_image.url)
        return None


class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

