import os
import sys
import django

# Set up Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from content.models import PageContent, CompanyInfo, SiteSettings

def seed_db():
    print("Seeding Site Settings...")
    settings, _ = SiteSettings.objects.get_or_create(pk=1)
    if settings.site_name == 'UniTherm Refractory' and not settings.meta_description:
        settings.site_name = "UniTherm Refractory"
        settings.meta_description = "UniTherm specializes in sourcing, processing, and recycling refractory materials for steel, cement, and glass industries. Sustainable solutions for demanding industrial applications."
        settings.social_links = {
            "linkedin": "https://linkedin.com",
            "facebook": "https://facebook.com",
            "twitter": "https://twitter.com"
        }
        settings.save()

    print("Seeding Company Info...")
    company_infos = [
        {"key": "address", "value": "Giza Industrial Area, Egypt", "value_type": "text"},
        {"key": "email", "value": "info@unitherm.com", "value_type": "email"},
        {"key": "phone", "value": "+20 100 000 0000", "value_type": "phone"},
        {"key": "company_name", "value": "UniTherm Refractory", "value_type": "text"}
    ]
    for info in company_infos:
        obj, created = CompanyInfo.objects.get_or_create(key=info['key'], defaults=info)
        if not created:
            for k, v in info.items():
                setattr(obj, k, v)
            obj.save()

    print("Seeding Page Content...")
    pages = [
        {
            "page_key": "home",
            "section_key": "hero",
            "title": "Empowering Industry Through Sustainable Refractories",
            "body": "Transforming industrial waste into high-value raw materials for steel, cement, and glass industries."
        },
        {
            "page_key": "home",
            "section_key": "about",
            "title": "About UniTherm",
            "body": "UniTherm specializes in sourcing, processing, and recycling refractory materials. By transforming industrial waste into high-quality raw materials, we support a circular economy that reduces environmental impact while improving industrial efficiency."
        },
        {
            "page_key": "home",
            "section_key": "cta",
            "title": "Your Strategic Partner in Sustainable Growth",
            "body": "In today’s rapidly evolving industrial landscape, the choice between profitability and sustainability is no longer a compromise — it is a competitive advantage. At UniTherm for Refractories, we empower you to achieve both.\n\nBy integrating our high-purity recycled refractories into your production lines, you not only optimize raw material costs but also contribute to a global movement toward waste reduction and carbon footprint minimization.\n\nOur commitment to rigorous processing, chemical consistency, and technical integrity ensures that every product meets the highest industrial standards."
        },
        {
            "page_key": "about",
            "section_key": "hero",
            "title": "About UniTherm",
            "body": "Leading sustainable refractory innovation"
        },
        {
            "page_key": "about",
            "section_key": "who_we_are",
            "title": "Who We Are",
            "body": "UniTherm transforms industrial waste into high-performance refractory materials, supporting sustainability and efficiency.\n\nServing steel, cement, and glass industries worldwide."
        },
        {
            "page_key": "about",
            "section_key": "mission",
            "title": "Our Mission",
            "body": "To lead the refractory recycling industry with sustainable solutions."
        },
        {
            "page_key": "about",
            "section_key": "vision",
            "title": "Our Vision",
            "body": "To become a global leader in circular economy innovation."
        },
        {
            "page_key": "about",
            "section_key": "conclusion",
            "title": "Your Strategic Partner in Sustainable Growth",
            "body": "Profitability and sustainability are no longer a compromise — they are a competitive advantage.\n\nOur materials reduce costs while minimizing environmental impact.\n\nDelivering consistent quality and industrial excellence."
        }
    ]

    for p in pages:
        obj, created = PageContent.objects.get_or_create(
            page_key=p['page_key'], 
            section_key=p['section_key'], 
            defaults=p
        )
        if not created:
            for k, v in p.items():
                setattr(obj, k, v)
            obj.save()

    print("Database seeding completed.")

if __name__ == "__main__":
    seed_db()
