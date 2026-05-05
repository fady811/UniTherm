"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { useEffect, useState } from "react";
import { fetchFeaturedProducts, fetchPageContents } from "@/lib/api";

export default function Home() {
  const [featuredProducts, setFeaturedProducts] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const [content, setContent] = useState<any>({});

  useEffect(() => {
    const loadData = async () => {
      try {
        const [productsData, pageData] = await Promise.all([
          fetchFeaturedProducts(),
          fetchPageContents().catch(() => ({}))
        ]);
        
        setFeaturedProducts(productsData.results || productsData);
        setContent(pageData);
      } catch (err) {
        console.error(err);
      } finally {
        setLoading(false);
      }
    };
    loadData();
  }, []);

  const heroSection = { 
    title: content.home_hero_title || "Empowering Industry Through Sustainable Refractories",
    body: content.home_hero_body || "Transforming industrial waste into high-value raw materials for steel, cement, and glass industries.",
    image: content.home_hero_image || "/steel.jpeg"
  };

  const aboutSection = {
    title: content.home_about_title || "About UniTherm",
    body: content.home_about_body || "UniTherm specializes in sourcing, processing, and recycling refractory materials. By transforming industrial waste into high-quality raw materials, we support a circular economy that reduces environmental impact while improving industrial efficiency."
  };

  const ctaSection = {
    title: content.home_cta_title || "Your Strategic Partner in Sustainable Growth",
    body: content.home_cta_body || "Empowering you to achieve profitability and sustainability."
  };

  return (
    <main>

      {/* Hero Section */}
      <section className="relative h-screen flex items-center justify-center text-center overflow-hidden">
        {/* Background */}
        <motion.img
          src={heroSection.image || "/steel.jpeg"}
          alt="industrial"
          className="absolute w-full h-full object-cover"
          initial={{ scale: 1.2 }}
          animate={{ scale: 1 }}
          transition={{ duration: 2 }}
        />

        {/* Overlay */}
        <div className="absolute inset-0 bg-gradient-to-b from-orange-600/70 via-black/50 to-black/90"></div>

        {/* Content */}
        <motion.div
          initial={{ opacity: 0, y: 50 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: false }}
          transition={{ duration: 1 }}
          className="relative z-10 max-w-3xl px-6 py-8 text-white backdrop-blur-md bg-white/10 rounded-xl border border-white/20 shadow-xl"
        >
          <img
            src="/logo2.png"
            alt="UniTherm Logo"
            width={200}
            height={200}
            className="mx-auto mb-0 drop-shadow-lg"
          />
          <p className="text-orange-400 mb-3 tracking-widest">
            UniTherm Refractory
          </p>

          <h1 className="text-5xl font-extrabold mb-4 leading-tight">
            {heroSection.title}
          </h1>

          <p className="text-gray-300 mb-6">
            {heroSection.body}
          </p>

          <div className="flex gap-4 justify-center flex-wrap">
            <Link
              href="/products"
              className="bg-orange-500 px-6 py-3 rounded-lg hover:scale-105 hover:bg-orange-600 transition shadow-lg"
            >
              View Products
            </Link>

            <Link
              href="/contact"
              className="border border-white px-6 py-3 rounded-lg hover:bg-white hover:text-black transition"
            >
              Contact Us
            </Link>
          </div>
        </motion.div>

        {/* Scroll Indicator */}
        <div className="absolute bottom-10 left-1/2 -translate-x-1/2">
          <div className="w-6 h-10 border-2 border-white rounded-full flex justify-center items-start p-1">
            <div className="w-1 h-2 bg-white rounded animate-bounce"></div>
          </div>
        </div>

      </section>

      {/* About Section */}
      <section className="py-20 bg-white">
        <div className="max-w-6xl mx-auto px-6 text-center">
          <h2 className="text-3xl font-bold mb-6">
            {aboutSection.title}
          </h2>
          <p className="text-gray-600 max-w-3xl mx-auto leading-relaxed whitespace-pre-line">
            {aboutSection.body}
          </p>
        </div>
      </section>

      {/* Products Section */}
      <section className="py-20 bg-gray-100">
        <div className="max-w-6xl mx-auto px-6 text-center">
          <h2 className="text-3xl font-bold mb-4">
            Featured Products
          </h2>
          <p className="text-gray-600 mb-12">
            High-purity recycled refractory materials designed for demanding industrial applications.
          </p>

          {loading ? (
             <p>Loading featured products...</p>
          ) : featuredProducts.length === 0 ? (
             <p>No featured products available.</p>
          ) : (
            <div className="grid md:grid-cols-3 gap-8">
              {featuredProducts.map((product) => (
                <div key={product.id} className="bg-white rounded-xl shadow-md p-6 hover:shadow-xl transition hover:-translate-y-2">
                  <h3 className="text-xl font-semibold mb-2">
                    {product.title}
                  </h3>
                  <p className="text-gray-600 mb-4 h-16 overflow-hidden text-ellipsis">
                    {product.short_description}
                  </p>
                  <Link
                    href={`/products/${product.slug}`}
                    className="inline-block bg-black text-white px-4 py-2 rounded-lg hover:bg-orange-500 transition"
                  >
                    View Details
                  </Link>
                </div>
              ))}
            </div>
          )}
        </div>
      </section>
      {/* Conclusion CTA */}
      <section className="py-24 bg-gray-900 text-white">
        <div className="max-w-5xl mx-auto px-6 text-center">

          <h2 className="text-3xl md:text-4xl font-bold mb-6">
              {ctaSection.title}
          </h2>

          <div className="text-gray-300 mb-10 leading-relaxed whitespace-pre-line text-lg">
              {ctaSection.body}
          </div>

          {/* CTA Button */}
          <a
              href="/contact"
              className="inline-block bg-orange-500 px-8 py-3 rounded-lg font-semibold text-lg hover:bg-orange-600 transition shadow-lg"
          >
              Contact Us
          </a>

          </div>
    </section>

    </main>
  );
}