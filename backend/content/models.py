from django.db import models

class SiteSettings(models.Model):
    logo = models.ImageField(upload_to='settings/', blank=True)
    favicon = models.ImageField(upload_to='settings/', blank=True)
    site_name = models.CharField(max_length=200, default='UniTherm Refractory')
    footer_description = models.TextField(default="Specializing in sourcing, processing, and recycling refractory materials for industrial applications.")
    meta_description = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "Site Settings"


class SocialLink(models.Model):
    PLATFORM_CHOICES = [
        ('facebook', 'Facebook'),
        ('instagram', 'Instagram'),
        ('linkedin', 'LinkedIn'),
        ('twitter', 'Twitter / X'),
        ('youtube', 'YouTube'),
        ('tiktok', 'TikTok'),
    ]

    site_settings = models.ForeignKey(SiteSettings, on_delete=models.CASCADE, related_name='social_links_set')
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES)
    url = models.URLField(max_length=500, help_text="e.g. https://facebook.com/yourpage")

    class Meta:
        verbose_name = 'Social Link'
        verbose_name_plural = 'Social Links'
        unique_together = ('site_settings', 'platform')

    def __str__(self):
        return f"{self.get_platform_display()}"

class PageContents(models.Model):
    # Home Page Fixed Sections
    home_hero_title = models.CharField(max_length=300, default="Empowering Industry Through Sustainable Refractories")
    home_hero_body = models.TextField(blank=True)
    home_hero_image = models.ImageField(upload_to='content/home/', blank=True, null=True)
    
    home_about_title = models.CharField(max_length=300, default="About UniTherm")
    home_about_body = models.TextField(blank=True)
    
    home_cta_title = models.CharField(max_length=300, default="Your Strategic Partner in Sustainable Growth")
    home_cta_body = models.TextField(blank=True)

    # About Page Fixed Sections
    about_hero_title = models.CharField(max_length=300, default="About UniTherm")
    about_hero_body = models.TextField(blank=True)
    about_hero_image = models.ImageField(upload_to='content/about/', blank=True, null=True)

    about_who_we_are_title = models.CharField(max_length=300, default="Who We Are")
    about_who_we_are_body = models.TextField(blank=True)
    about_who_we_are_image = models.ImageField(upload_to='content/about/', blank=True, null=True)

    about_mission_title = models.CharField(max_length=300, default="Our Mission")
    about_mission_body = models.TextField(blank=True)
    
    about_vision_title = models.CharField(max_length=300, default="Our Vision")
    about_vision_body = models.TextField(blank=True)

    about_conclusion_title = models.CharField(max_length=300, default="Your Strategic Partner in Sustainable Growth")
    about_conclusion_body = models.TextField(blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Page Contents'
        verbose_name_plural = 'Page Contents'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "Page Contents"


class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default='UniTherm Refractory')
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Company Info'
        verbose_name_plural = 'Company Info'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return "Company Info"
