"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { fetchCompanyInfo, fetchSiteSettings, getImageSrc } from "@/lib/api";
import { FaLinkedin, FaFacebook, FaTwitter, FaPhoneAlt, FaEnvelope, FaMapMarkerAlt, FaYoutube, FaTiktok, FaInstagram } from "react-icons/fa";

export default function Footer() {
  const [settings, setSettings] = useState<any>(null);
  const [companyInfo, setCompanyInfo] = useState<Record<string, string>>({});

  useEffect(() => {
    Promise.all([
      fetchSiteSettings().catch(() => null),
      fetchCompanyInfo().catch(() => ({}))
    ]).then(([settingsData, companyData]) => {
      setSettings(settingsData);
      setCompanyInfo(companyData || {});
    });
  }, []);

  const siteName = settings?.site_name || "UniTherm Refractory";
  const bio = settings?.footer_description || "Specializing in sourcing, processing, and recycling refractory materials for industrial applications.";
  const socialLinks = settings?.social_links || {};

  return (
    <footer className="bg-[#111111] border-t border-gray-800 text-gray-300 font-sans pt-16 pb-8">
      <div className="max-w-7xl mx-auto px-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 mb-16">
        
        {/* 1. Company Info */}
        <div className="space-y-6">
          <div className="flex items-center gap-3">
            {settings?.logo ? (
              <img src={getImageSrc(settings.logo)} alt={siteName} width={50} className="rounded" />
            ) : (
              <img src="/logo2.png" alt="UniTherm Logo" width={50} />
            )}
            <h2 className="text-xl font-bold text-white tracking-tight">{siteName}</h2>
          </div>
          <p className="text-gray-400 text-sm leading-relaxed">
            {bio}
          </p>
        </div>

        {/* 2. Navigation */}
        <div>
          <h3 className="text-white font-semibold mb-6 uppercase tracking-wider text-sm border-b border-gray-800 pb-3 inline-block">Navigation</h3>
          <ul className="space-y-3">
            <li>
              <Link href="/" className="group flex items-center text-sm text-gray-400 hover:text-orange-500 transition-colors">
                <span className="w-1.5 h-1.5 rounded-full bg-gray-700 group-hover:bg-orange-500 mr-3 transition-colors"></span>
                Home
              </Link>
            </li>
            <li>
              <Link href="/about" className="group flex items-center text-sm text-gray-400 hover:text-orange-500 transition-colors">
                <span className="w-1.5 h-1.5 rounded-full bg-gray-700 group-hover:bg-orange-500 mr-3 transition-colors"></span>
                About Us
              </Link>
            </li>
            <li>
              <Link href="/products" className="group flex items-center text-sm text-gray-400 hover:text-orange-500 transition-colors">
                <span className="w-1.5 h-1.5 rounded-full bg-gray-700 group-hover:bg-orange-500 mr-3 transition-colors"></span>
                Products
              </Link>
            </li>
            <li>
              <Link href="/contact" className="group flex items-center text-sm text-gray-400 hover:text-orange-500 transition-colors">
                <span className="w-1.5 h-1.5 rounded-full bg-gray-700 group-hover:bg-orange-500 mr-3 transition-colors"></span>
                Contact
              </Link>
            </li>
          </ul>
        </div>

        {/* 3. Contact Info */}
        <div>
          <h3 className="text-white font-semibold mb-6 uppercase tracking-wider text-sm border-b border-gray-800 pb-3 inline-block">Contact Us</h3>
          <ul className="space-y-4 text-sm">
            {companyInfo.address && (
              <li className="flex items-start gap-4 text-gray-400">
                <FaMapMarkerAlt className="text-orange-500 mt-1 flex-shrink-0 text-base" />
                <span className="leading-relaxed">{companyInfo.address}</span>
              </li>
            )}
            {companyInfo.phone && (
              <li className="flex items-center gap-4 text-gray-400">
                <FaPhoneAlt className="text-orange-500 flex-shrink-0 text-base" />
                <span>{companyInfo.phone}</span>
              </li>
            )}
            {companyInfo.email && (
              <li className="flex items-center gap-4 text-gray-400">
                <FaEnvelope className="text-orange-500 flex-shrink-0 text-base" />
                <a href={`mailto:${companyInfo.email}`} className="hover:text-orange-500 transition-colors">
                  {companyInfo.email}
                </a>
              </li>
            )}
          </ul>
        </div>

        {/* 4. Social Media */}
        <div>
          <h3 className="text-white font-semibold mb-6 uppercase tracking-wider text-sm border-b border-gray-800 pb-3 inline-block">Follow Us</h3>
          {Object.keys(socialLinks).length > 0 ? (
            <div className="flex flex-wrap gap-3">
              {Object.entries(socialLinks).map(([platform, url]) => {
                if (!url || typeof url !== 'string') return null;
                
                let Icon = null;
                switch (platform.toLowerCase()) {
                  case 'linkedin': Icon = FaLinkedin; break;
                  case 'facebook': Icon = FaFacebook; break;
                  case 'twitter': Icon = FaTwitter; break;
                  case 'youtube': Icon = FaYoutube; break;
                  case 'tiktok': Icon = FaTiktok; break;
                  case 'instagram': Icon = FaInstagram; break;
                  default: return null;
                }

                if (!Icon) return null;

                return (
                  <a 
                    key={platform} 
                    href={url} 
                    target="_blank" 
                    rel="noopener noreferrer" 
                    className="flex items-center justify-center w-10 h-10 rounded bg-gray-800 text-gray-400 hover:bg-orange-500 hover:text-white transition-all duration-300 shadow-sm"
                    aria-label={`Follow us on ${platform}`}
                  >
                    <Icon size={18} />
                  </a>
                );
              })}
            </div>
          ) : (
            <p className="text-gray-500 text-sm italic">No social links configured.</p>
          )}
        </div>

      </div>

      {/* Footer Bottom */}
      <div className="border-t border-gray-800 bg-[#0a0a0a] py-6 px-6 text-center">
        <div className="max-w-7xl mx-auto text-sm text-gray-500">
          <p>&copy; {new Date().getFullYear()} {siteName}. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
}
