"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import { fetchProductDetail, getImageSrc } from "@/lib/api";
import { FaChevronLeft, FaChevronRight, FaTimes } from "react-icons/fa";

type ProductDetail = {
  id: number;
  title: string;
  slug: string;
  short_description: string;
  full_description: string;
  features: string[];
  applications: string[];
  benefits: string[];
  main_image: string | null;
  images: { id: number; image: string; alt_text: string }[];
};

export default function ProductDetails() {
  const params = useParams();
  const slug = params.slug as string;

  const [product, setProduct] = useState<ProductDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  
  // Gallery State
  const [activeImageIdx, setActiveImageIdx] = useState(0);
  const [isLightboxOpen, setIsLightboxOpen] = useState(false);

  useEffect(() => {
    if (!slug) return;
    fetchProductDetail(slug)
      .then(setProduct)
      .catch(() => setError("Product not found"))
      .finally(() => setLoading(false));
  }, [slug]);

  const allImages = product ? [
    { id: 'main', image: product.main_image, alt_text: product.title },
    ...(product.images || [])
  ].filter(img => img.image) : [];

  const handleNext = (e?: React.MouseEvent) => {
    e?.stopPropagation();
    if (allImages.length === 0) return;
    setActiveImageIdx((prev) => (prev + 1) % allImages.length);
  };

  const handlePrev = (e?: React.MouseEvent) => {
    e?.stopPropagation();
    if (allImages.length === 0) return;
    setActiveImageIdx((prev) => (prev - 1 + allImages.length) % allImages.length);
  };

  // Handle keyboard navigation for lightbox
  useEffect(() => {
    if (!isLightboxOpen) return;
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") setIsLightboxOpen(false);
      if (e.key === "ArrowRight") handleNext();
      if (e.key === "ArrowLeft") handlePrev();
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [isLightboxOpen, allImages.length]);

  if (loading) {
    return (
      <div className="bg-gray-100 min-h-screen">
        <div className="max-w-6xl mx-auto px-6 pt-40 pb-20">
          <div className="skeleton h-64 w-full rounded-xl mb-8" />
          <div className="grid md:grid-cols-2 gap-12">
            <div className="skeleton h-96 rounded-xl" />
            <div className="space-y-4">
              <div className="skeleton h-8 w-3/4" />
              <div className="skeleton h-4 w-full" />
              <div className="skeleton h-4 w-5/6" />
              <div className="skeleton h-4 w-4/5" />
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (error || !product) {
    return (
      <div className="bg-gray-100 min-h-screen">
        <div className="text-center mt-32">
          <p className="text-3xl mb-4">❌</p>
          <p className="text-xl text-gray-700 mb-6">Product not found</p>
          <Link href="/products" className="bg-orange-500 text-white px-6 py-3 rounded-lg hover:bg-orange-600 transition">
            Back to Products
          </Link>
        </div>
      </div>
    );
  }

  const heroImage = getImageSrc(product.main_image);

  return (
    <div className="bg-gray-100 min-h-screen">
      {/* HERO */}
      <section className="relative h-[40vh] flex items-center justify-center text-white overflow-hidden">
        <img
          src={heroImage}
          alt={product.title}
          className="absolute inset-0 w-full h-full object-cover"
          onError={(e) => { (e.currentTarget as HTMLImageElement).src = '/silica.jpg'; }}
        />
        <div className="absolute inset-0 bg-black/70" />
        <h1 className="relative z-10 text-4xl font-bold text-center px-6">{product.title}</h1>
      </section>

      {/* CONTENT */}
      <section className="max-w-6xl mx-auto px-6 py-16 grid md:grid-cols-2 gap-12">

        {/* IMAGE COLUMN */}
        <motion.div initial={{ opacity: 0, x: -60 }} animate={{ opacity: 1, x: 0 }} className="flex flex-col gap-4">
          
          {/* Main Preview */}
          <div 
            className="w-full aspect-[4/3] rounded-xl overflow-hidden shadow-lg cursor-zoom-in relative group bg-white border border-gray-100"
            onClick={() => setIsLightboxOpen(true)}
          >
            <motion.img
              key={activeImageIdx}
              initial={{ opacity: 0.5 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 0.3 }}
              src={getImageSrc(allImages[activeImageIdx]?.image)}
              alt={allImages[activeImageIdx]?.alt_text || product.title}
              className="w-full h-full object-contain group-hover:scale-105 transition-transform duration-500"
              onError={(e) => { (e.currentTarget as HTMLImageElement).src = '/silica.jpg'; }}
            />
            {/* Overlay hint */}
            <div className="absolute inset-0 bg-black/0 group-hover:bg-black/10 transition duration-300 flex items-center justify-center">
               <span className="opacity-0 group-hover:opacity-100 bg-white/90 text-gray-900 text-sm font-semibold px-4 py-2 rounded-full shadow-md transition-opacity duration-300 transform translate-y-4 group-hover:translate-y-0">
                 Click to enlarge
               </span>
            </div>
          </div>

          {/* Thumbnail Gallery */}
          {allImages.length > 1 && (
            <div className="grid grid-cols-4 sm:grid-cols-5 gap-3">
              {allImages.map((img, idx) => {
                const isActive = idx === activeImageIdx;
                return (
                  <div 
                    key={img.id}
                    onClick={() => setActiveImageIdx(idx)}
                    className={`aspect-square rounded-lg overflow-hidden cursor-pointer border-2 transition-all duration-200 ${
                      isActive ? "border-orange-500 ring-2 ring-orange-500/30 ring-offset-1" : "border-gray-200 hover:border-orange-300 opacity-70 hover:opacity-100"
                    }`}
                  >
                    <img
                      src={getImageSrc(img.image)}
                      alt={img.alt_text || product.title}
                      className="w-full h-full object-cover"
                      onError={(e) => { (e.currentTarget as HTMLImageElement).src = '/silica.jpg'; }}
                    />
                  </div>
                );
              })}
            </div>
          )}
        </motion.div>

        {/* TEXT COLUMN */}
        <motion.div initial={{ opacity: 0, x: 60 }} animate={{ opacity: 1, x: 0 }}>

          <h2 className="text-3xl font-bold mb-4 text-gray-900">Product Overview</h2>
          <p className="text-gray-600 mb-6 leading-relaxed">
            {product.full_description || product.short_description}
          </p>

          {product.features?.length > 0 && (
            <div className="mb-6">
              <h3 className="text-xl font-semibold mb-3 text-gray-800">Features</h3>
              <ul className="space-y-2">
                {product.features.map((item, i) => (
                  <li key={i} className="flex items-start gap-2 text-gray-600">
                    <span className="text-orange-500 font-bold mt-0.5">✔</span>
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          )}

          {product.applications?.length > 0 && (
            <div className="mb-6">
              <h3 className="text-xl font-semibold mb-3 text-gray-800">Applications</h3>
              <ul className="space-y-2">
                {product.applications.map((item, i) => (
                  <li key={i} className="flex items-start gap-2 text-gray-600">
                    <span className="text-orange-500 mt-0.5">•</span>
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          )}

          {product.benefits?.length > 0 && (
            <div className="mb-8">
              <h3 className="text-xl font-semibold mb-3 text-gray-800">Key Benefits</h3>
              <ul className="space-y-2">
                {product.benefits.map((item, i) => (
                  <li key={i} className="flex items-start gap-2 text-gray-600">
                    <span className="text-green-500 mt-0.5">•</span>
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          )}

          <div className="flex gap-4 flex-wrap">
            <Link
              href={`/contact?product_id=${product.id}&product_title=${encodeURIComponent(product.title)}`}
              className="bg-orange-500 text-white px-6 py-3 rounded-lg hover:bg-orange-600 transition font-medium"
            >
              Request a Quote
            </Link>
            <Link
              href="/products"
              className="bg-gray-200 text-gray-800 px-6 py-3 rounded-lg hover:bg-gray-300 transition font-medium"
            >
              ← Back to Products
            </Link>
          </div>

        </motion.div>
      </section>

      {/* LIGHTBOX OVERLAY */}
      {isLightboxOpen && (
        <div 
          className="fixed inset-0 z-50 flex items-center justify-center bg-black/95 backdrop-blur-sm"
          onClick={() => setIsLightboxOpen(false)}
        >
          {/* Close Button */}
          <button 
            className="absolute top-6 right-6 text-white/70 hover:text-white p-2 rounded-full hover:bg-white/10 transition"
            onClick={(e) => { e.stopPropagation(); setIsLightboxOpen(false); }}
            aria-label="Close Lightbox"
          >
            <FaTimes size={28} />
          </button>

          {/* Navigation Arrows */}
          {allImages.length > 1 && (
            <>
              <button 
                className="absolute left-4 md:left-8 top-1/2 -translate-y-1/2 text-white/70 hover:text-white p-4 rounded-full hover:bg-white/10 transition"
                onClick={handlePrev}
                aria-label="Previous image"
              >
                <FaChevronLeft size={32} />
              </button>
              <button 
                className="absolute right-4 md:right-8 top-1/2 -translate-y-1/2 text-white/70 hover:text-white p-4 rounded-full hover:bg-white/10 transition"
                onClick={handleNext}
                aria-label="Next image"
              >
                <FaChevronRight size={32} />
              </button>
            </>
          )}

          {/* Main Lightbox Image */}
          <div 
            className="relative w-full max-w-5xl max-h-[85vh] px-4 md:px-20"
            onClick={(e) => e.stopPropagation()} /* Prevent closing when clicking the image area */
          >
            <motion.img
              key={activeImageIdx}
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.3 }}
              src={getImageSrc(allImages[activeImageIdx]?.image)}
              alt={allImages[activeImageIdx]?.alt_text || product.title}
              className="w-full h-full max-h-[85vh] object-contain rounded-md"
            />
            <div className="absolute bottom-[-40px] left-0 right-0 text-center text-white/80 text-sm">
              {activeImageIdx + 1} / {allImages.length}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}