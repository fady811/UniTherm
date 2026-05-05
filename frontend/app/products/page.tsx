"use client";

import { motion } from "framer-motion";
import Link from "next/link";
import { useEffect, useState } from "react";
import { fetchProducts, getImageSrc } from "@/lib/api";

type ProductList = {
  id: number;
  title: string;
  slug: string;
  short_description: string;
  main_image: string | null;
};

function ProductSkeleton() {
  return (
    <div className="bg-white rounded-xl overflow-hidden shadow-md">
      <div className="skeleton h-48 w-full" />
      <div className="p-6">
        <div className="skeleton h-6 w-3/4 mx-auto mb-3" />
        <div className="skeleton h-4 w-full mb-2" />
        <div className="skeleton h-4 w-5/6 mx-auto mb-6" />
        <div className="skeleton h-10 w-32 mx-auto rounded-lg" />
      </div>
    </div>
  );
}

export default function Products() {
  const [products, setProducts] = useState<ProductList[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchProducts()
      .then((data) => setProducts(data.results ?? data))
      .catch(() => setError("Failed to load products. Please try again later."))
      .finally(() => setLoading(false));
  }, []);

  return (
    <main className="bg-gray-100 min-h-screen">
      {/* HERO SECTION */}
      <section className="relative h-[50vh] flex items-center justify-center text-center overflow-hidden mb-16">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: "url('/steel.jpeg')" }}
        />
        <div className="absolute inset-0 bg-black/70" />
        <div className="relative z-10 text-white px-6">
          <img src="/logo2.png" alt="UniTherm Logo" width={180} height={180} className="mx-auto mb-4 drop-shadow-lg" />
          <h1 className="text-5xl font-bold mb-3">Our Products</h1>
          <p className="text-gray-300 text-lg">Sustainable and high-performance refractory solutions.</p>
        </div>
      </section>

      {/* Products Grid */}
      <section className="max-w-7xl mx-auto px-6 pb-20">
        {error ? (
          <div className="text-center py-16">
            <p className="text-red-500 text-lg mb-4">{error}</p>
            <button
              onClick={() => { setError(""); setLoading(true); fetchProducts().then(d => setProducts(d.results ?? d)).catch(() => setError("Failed to load products.")).finally(() => setLoading(false)); }}
              className="bg-orange-500 text-white px-6 py-2 rounded-lg hover:bg-orange-600 transition"
            >
              Retry
            </button>
          </div>
        ) : loading ? (
          <div className="grid md:grid-cols-3 gap-8">
            {[...Array(6)].map((_, i) => <ProductSkeleton key={i} />)}
          </div>
        ) : products.length === 0 ? (
          <div className="text-center py-16">
            <p className="text-gray-500 text-xl">No products available yet.</p>
            <p className="text-gray-400 mt-2">Check back soon or contact us directly.</p>
          </div>
        ) : (
          <div className="grid md:grid-cols-3 gap-8">
            {products.map((product) => (
              <motion.div
                key={product.id}
                initial={{ opacity: 0, y: 40 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6 }}
                className="bg-white rounded-xl overflow-hidden shadow-md hover:shadow-2xl transition group"
              >
                {/* Product Image */}
                <div className="h-48 overflow-hidden">
                  <img
                    src={getImageSrc(product.main_image)}
                    alt={product.title}
                    className="w-full h-full object-cover group-hover:scale-110 transition duration-500"
                    onError={(e) => { (e.currentTarget as HTMLImageElement).src = '/silica.jpg'; }}
                  />
                </div>

                {/* Content */}
                <div className="p-6 text-center">
                  <h3 className="text-xl font-bold mb-2 text-gray-900">{product.title}</h3>
                  <p className="text-gray-600 mb-5 line-clamp-2 text-sm leading-relaxed">
                    {product.short_description}
                  </p>
                  <Link
                    href={`/products/${product.slug}`}
                    className="bg-orange-500 text-white px-5 py-2 rounded-lg hover:bg-orange-600 transition inline-block font-medium text-sm"
                  >
                    View Details
                  </Link>
                </div>
              </motion.div>
            ))}
          </div>
        )}
      </section>
    </main>
  );
}