from django.core.management.base import BaseCommand
from django.db import transaction
from content.models import SiteSettings, SocialLink, PageContents, CompanyInfo
from products.models import Category, Product, ProductImage
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Reset and seed the database with default frontend data'

    def handle(self, *args, **options):
        self.stdout.write("Starting database reset and seed...")

        with transaction.atomic():
            # 1. Clear existing data
            self.stdout.write("Flushing existing data...")
            ProductImage.objects.all().delete()
            Product.objects.all().delete()
            Category.objects.all().delete()
            SocialLink.objects.all().delete()
            SiteSettings.objects.all().delete()
            PageContents.objects.all().delete()
            CompanyInfo.objects.all().delete()

            # 2. Seed Site Settings
            self.stdout.write("Seeding Site Settings...")
            site_settings = SiteSettings.objects.create(
                site_name="UniTherm Refractory",
                footer_description="Specializing in sourcing, processing, and recycling refractory materials for industrial applications.",
                meta_description="UniTherm specializes in sourcing, processing, and recycling refractory materials for steel, cement, and glass industries. Sustainable solutions for demanding industrial applications."
            )

            # 3. Seed Social Links
            self.stdout.write("Seeding Social Links...")
            socials = [
                ('linkedin', 'https://linkedin.com/company/unitherm'),
                ('facebook', 'https://facebook.com/unitherm'),
                ('twitter', 'https://twitter.com/unitherm'),
                ('instagram', 'https://instagram.com/unitherm'),
            ]
            for platform, url in socials:
                SocialLink.objects.create(
                    site_settings=site_settings,
                    platform=platform,
                    url=url
                )

            # 4. Seed Company Info
            self.stdout.write("Seeding Company Info...")
            CompanyInfo.objects.create(
                name="UniTherm Refractory",
                phone="+20 100 000 0000",
                email="info@unitherm.com",
                address="Giza Industrial Area, Egypt"
            )

            # 5. Seed Page Contents
            self.stdout.write("Seeding Page Contents...")
            PageContents.objects.create(
                home_hero_title="Empowering Industry Through Sustainable Refractories",
                home_hero_body="Transforming industrial waste into high-value raw materials for steel, cement, and glass industries.",
                home_about_title="About UniTherm",
                home_about_body="UniTherm specializes in sourcing, processing, and recycling refractory materials. By transforming industrial waste into high-quality raw materials, we support a circular economy that reduces environmental impact while improving industrial efficiency.",
                home_cta_title="Your Strategic Partner in Sustainable Growth",
                home_cta_body="In today’s rapidly evolving industrial landscape, the choice between profitability and sustainability is no longer a compromise — it is a competitive advantage. At UniTherm for Refractories, we empower you to achieve both.",
                about_hero_title="About UniTherm",
                about_hero_body="Leading sustainable refractory innovation for a greener future.",
                about_who_we_are_title="Who We Are",
                about_who_we_are_body="UniTherm transforms industrial waste into high-performance refractory materials, supporting sustainability and efficiency worldwide.",
                about_mission_title="Our Mission",
                about_mission_body="To lead the refractory recycling industry with sustainable solutions that benefit both our partners and the planet.",
                about_vision_title="Our Vision",
                about_vision_body="To become a global leader in circular economy innovation, setting the standard for sustainable industrial materials.",
                about_conclusion_title="Your Strategic Partner in Sustainable Growth",
                about_conclusion_body="Profitability and sustainability are no longer a compromise — they are a competitive advantage. Our materials reduce costs while minimizing environmental impact."
            )

            # 6. Seed Categories & Products
            self.stdout.write("Seeding Categories and Products...")
            cat_refractories = Category.objects.create(
                name="Refractory Materials",
                slug="refractory-materials",
                description="High-quality recycled refractory bricks and materials."
            )
            
            cat_raw_materials = Category.objects.create(
                name="Raw Materials",
                slug="raw-materials",
                description="Processed industrial minerals and raw materials."
            )

            products_data = [
                {
                    "title": "Magnesite Bricks",
                    "category": cat_refractories,
                    "short_description": "High-purity recycled magnesite bricks for steel furnaces.",
                    "full_description": "Our recycled magnesite bricks offer excellent thermal stability and corrosion resistance, specifically processed for high-demand steel industry applications.",
                    "features": ["High thermal resistance", "Chemical stability", "Eco-friendly"],
                    "applications": ["Steel Ladles", "Electric Arc Furnaces", "Cement Kilns"],
                    "benefits": ["Cost reduction", "Lower carbon footprint", "Reliable performance"],
                    "is_featured": True
                },
                {
                    "title": "Alumina Bricks",
                    "category": cat_refractories,
                    "short_description": "Premium alumina-based refractories for glass and cement.",
                    "full_description": "Sustainable alumina bricks with high density and low porosity, ideal for glass melting and cement production environments.",
                    "features": ["Low porosity", "High density", "Wear resistance"],
                    "applications": ["Glass Tanks", "Rotary Kilns", "Incinerators"],
                    "benefits": ["Extended furnace life", "Material efficiency", "Sustainability"],
                    "is_featured": True
                },
                {
                    "title": "Silica Sand",
                    "category": cat_raw_materials,
                    "short_description": "High-purity silica sand for glass manufacturing.",
                    "full_description": "Consistent, high-purity silica sand processed from industrial by-products, ensuring quality for fine glass production.",
                    "features": ["High purity", "Consistent grain size"],
                    "applications": ["Glassware", "Foundry Molds", "Construction"],
                    "benefits": ["Resource efficiency", "Quality assurance"],
                    "is_featured": False
                }
            ]

            for p_data in products_data:
                Product.objects.create(
                    title=p_data['title'],
                    slug=slugify(p_data['title']),
                    category=p_data['category'],
                    short_description=p_data['short_description'],
                    full_description=p_data['full_description'],
                    features=p_data['features'],
                    applications=p_data['applications'],
                    benefits=p_data['benefits'],
                    is_featured=p_data['is_featured']
                )

        self.stdout.write(self.style.SUCCESS("Successfully reset and seeded the database."))
