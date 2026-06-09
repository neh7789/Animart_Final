from django.core.management.base import BaseCommand
from store.models import Category, Product


class Command(BaseCommand):
    help = 'Seed the database with sample products'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # Categories
        categories_data = [
            {'name': 'Electronics',  'icon': '⚡', 'slug': 'electronics'},
            {'name': 'Fashion',      'icon': '👗', 'slug': 'fashion'},
            {'name': 'Home & Living','icon': '🏠', 'slug': 'home-living'},
            {'name': 'Sports',       'icon': '⚽', 'slug': 'sports'},
            {'name': 'Books',        'icon': '📚', 'slug': 'books'},
            {'name': 'Beauty',       'icon': '💄', 'slug': 'beauty'},
        ]
        cats = {}
        for c in categories_data:
            obj, _ = Category.objects.get_or_create(slug=c['slug'], defaults={'name': c['name'], 'icon': c['icon']})
            cats[c['slug']] = obj

        # Products
        products_data = [
            # Electronics
            {
                'name': 'Premium Wireless Headphones',
                'slug': 'premium-wireless-headphones',
                'category': cats['electronics'],
                'description': 'Experience crystal-clear sound with active noise cancellation. 30-hour battery life, premium leather cushions, and foldable design for travel.',
                'price': 2999,
                'original_price': 4999,
                'image_url': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&q=80',
                'stock': 25,
                'rating': 4.8,
                'review_count': 342,
                'is_featured': True,
                'is_new': False,
            },
            {
                'name': 'Smart Watch Series X',
                'slug': 'smart-watch-series-x',
                'category': cats['electronics'],
                'description': 'Track your fitness, receive notifications, and monitor your health with this sleek smartwatch. GPS, heart rate, SpO2 monitoring included.',
                'price': 5499,
                'original_price': 7999,
                'image_url': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&q=80',
                'stock': 18,
                'rating': 4.6,
                'review_count': 215,
                'is_featured': True,
                'is_new': True,
            },
            {
                'name': 'Ultra HD 4K Camera',
                'slug': 'ultra-hd-4k-camera',
                'category': cats['electronics'],
                'description': 'Capture stunning 4K footage and 24MP photos. Features built-in stabilization, Wi-Fi connectivity, and weather-sealed body.',
                'price': 38999,
                'original_price': 49999,
                'image_url': 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600&q=80',
                'stock': 8,
                'rating': 4.9,
                'review_count': 89,
                'is_featured': True,
                'is_new': False,
            },
            {
                'name': 'Mechanical Gaming Keyboard',
                'slug': 'mechanical-gaming-keyboard',
                'category': cats['electronics'],
                'description': 'RGB backlit mechanical keyboard with tactile switches. Anti-ghosting, N-key rollover, and durable aluminum frame for intense gaming sessions.',
                'price': 3499,
                'original_price': 4999,
                'image_url': 'https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&q=80',
                'stock': 32,
                'rating': 4.5,
                'review_count': 178,
                'is_featured': False,
                'is_new': True,
            },
            # Fashion
            {
                'name': 'Classic Leather Sneakers',
                'slug': 'classic-leather-sneakers',
                'category': cats['fashion'],
                'description': 'Premium full-grain leather sneakers with cushioned insoles. Versatile design fits casual and semi-formal looks. Available in multiple colors.',
                'price': 2499,
                'original_price': 3999,
                'image_url': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80',
                'stock': 50,
                'rating': 4.7,
                'review_count': 456,
                'is_featured': True,
                'is_new': False,
            },
            {
                'name': 'Designer Tote Bag',
                'slug': 'designer-tote-bag',
                'category': cats['fashion'],
                'description': 'Spacious canvas tote bag with genuine leather handles. Perfect for daily errands, work, or weekend outings. Multiple interior pockets.',
                'price': 1799,
                'original_price': 2500,
                'image_url': 'https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600&q=80',
                'stock': 40,
                'rating': 4.4,
                'review_count': 123,
                'is_featured': False,
                'is_new': True,
            },
            {
                'name': 'Premium Sunglasses',
                'slug': 'premium-sunglasses',
                'category': cats['fashion'],
                'description': 'UV400 polarized lenses in a timeless aviator frame. Lightweight titanium construction with spring hinges for all-day comfort.',
                'price': 1299,
                'original_price': 2000,
                'image_url': 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=600&q=80',
                'stock': 30,
                'rating': 4.3,
                'review_count': 201,
                'is_featured': True,
                'is_new': False,
            },
            # Home & Living
            {
                'name': 'Scented Soy Candle Set',
                'slug': 'scented-soy-candle-set',
                'category': cats['home-living'],
                'description': 'Set of 3 hand-poured soy wax candles in relaxing lavender, vanilla, and cedarwood scents. 40+ hours burn time each. Gift-ready packaging.',
                'price': 799,
                'original_price': 1200,
                'image_url': 'https://images.unsplash.com/photo-1602028915047-37269d1a73f7?w=600&q=80',
                'stock': 60,
                'rating': 4.6,
                'review_count': 88,
                'is_featured': True,
                'is_new': False,
            },
            {
                'name': 'Ceramic Coffee Mug Set',
                'slug': 'ceramic-coffee-mug-set',
                'category': cats['home-living'],
                'description': 'Set of 4 hand-crafted ceramic mugs with minimalist design. Microwave and dishwasher safe. Perfect housewarming or wedding gift.',
                'price': 899,
                'original_price': 1299,
                'image_url': 'https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=600&q=80',
                'stock': 45,
                'rating': 4.5,
                'review_count': 67,
                'is_featured': False,
                'is_new': True,
            },
            # Sports
            {
                'name': 'Pro Yoga Mat',
                'slug': 'pro-yoga-mat',
                'category': cats['sports'],
                'description': 'Extra-thick 6mm non-slip yoga mat with alignment guides. Eco-friendly TPE material, moisture-resistant, with carry strap included.',
                'price': 1299,
                'original_price': 1999,
                'image_url': 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=600&q=80',
                'stock': 35,
                'rating': 4.7,
                'review_count': 312,
                'is_featured': True,
                'is_new': False,
            },
            {
                'name': 'Stainless Water Bottle',
                'slug': 'stainless-water-bottle',
                'category': cats['sports'],
                'description': 'Double-walled vacuum insulated bottle keeps drinks cold for 24 hours, hot for 12. BPA-free, leak-proof lid. 750ml capacity.',
                'price': 699,
                'original_price': 999,
                'image_url': 'https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=600&q=80',
                'stock': 80,
                'rating': 4.8,
                'review_count': 540,
                'is_featured': False,
                'is_new': False,
            },
            # Books
            {
                'name': 'The Creative Mind',
                'slug': 'the-creative-mind',
                'category': cats['books'],
                'description': 'A best-selling guide to unlocking creativity and building a growth mindset. Packed with practical exercises and inspiring stories from innovators.',
                'price': 449,
                'original_price': 699,
                'image_url': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=600&q=80',
                'stock': 100,
                'rating': 4.6,
                'review_count': 1200,
                'is_featured': False,
                'is_new': False,
            },
            # Beauty
            {
                'name': 'Vitamin C Serum',
                'slug': 'vitamin-c-serum',
                'category': cats['beauty'],
                'description': '20% Vitamin C + Hyaluronic Acid brightening serum. Reduces dark spots, boosts collagen, and gives you radiant glowing skin in 4 weeks.',
                'price': 999,
                'original_price': 1599,
                'image_url': 'https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600&q=80',
                'stock': 55,
                'rating': 4.9,
                'review_count': 876,
                'is_featured': True,
                'is_new': True,
            },
        ]

        for data in products_data:
            Product.objects.get_or_create(slug=data['slug'], defaults=data)

        self.stdout.write(self.style.SUCCESS(
            f'✅ Seeded {len(products_data)} products across {len(categories_data)} categories!'
        ))
