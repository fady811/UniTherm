"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { fetchSiteSettings, getImageSrc } from "@/lib/api";

export default function Navbar() {
  const pathname = usePathname();
  const [settings, setSettings] = useState<any>(null);

  useEffect(() => {
    fetchSiteSettings().then(setSettings).catch(() => {});
  }, []);

  const siteName = settings?.site_name || "UniTherm";

  const linkStyle = (path: string) =>
    `px-4 py-2 rounded-lg font-medium transition-all duration-300 ${
      pathname === path
        ? "bg-black text-white"
        : "text-white hover:bg-black/20"
    }`;

  return (
    <nav className="absolute top-0 left-0 w-full bg-[#4a1200] px-8 py-0 flex justify-between items-center z-20">

      {/* Logo */}
      <div className="flex items-center gap-3">
        <Link href="/" className="flex items-center gap-3 py-2">
          {settings?.logo ? (
            <img src={getImageSrc(settings.logo)} alt={siteName} width={100} className="rounded" style={{ maxHeight: '80px', objectFit: 'contain' }} />
          ) : (
            <img src="/logo2.png" alt="UniTherm Logo" width={100} />
          )}
          <h1 className="text-2xl font-bold text-white hidden md:block">
            {siteName}
          </h1>
        </Link>
      </div>

      {/* Links */}
      <div className="flex gap-3">
        <Link href="/" className={linkStyle("/")}>Home</Link>
        <Link href="/about" className={linkStyle("/about")}>About</Link>
        <Link href="/products" className={linkStyle("/products")}>Products</Link>
        <Link href="/contact" className={linkStyle("/contact")}>Contact</Link>
      </div>

      {/* Soft Line */}
      <div className="absolute bottom-0 left-0 w-full h-[1px] bg-white/20"></div>

      {/* Smooth Fade */}
      <div className="absolute bottom-0 left-0 w-full h-20 bg-gradient-to-b from-white/10 via-orange-600/20 to-transparent pointer-events-none"></div>

    </nav>
  );
}