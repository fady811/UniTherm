"use client";

import { motion } from "framer-motion";
import { useEffect, useState } from "react";
import { fetchPageContents } from "@/lib/api";

export default function About() {
  const [content, setContent] = useState<any>({});
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadContent = async () => {
      try {
        const pageData = await fetchPageContents();
        setContent(pageData || {});
      } catch (err) {
        console.error("Failed to load about page content", err);
      } finally {
        setLoading(false);
      }
    };
    loadContent();
  }, []);

  const hero = { title: content.about_hero_title || "About UniTherm", body: content.about_hero_body || "Leading sustainable refractory innovation", image: content.about_hero_image };
  const whoWeAre = { title: content.about_who_we_are_title || "Who We Are", body: content.about_who_we_are_body || "UniTherm transforms industrial waste into high-performance refractory materials.", image: content.about_who_we_are_image };
  const mission = { title: content.about_mission_title || "Our Mission", body: content.about_mission_body || "To lead the refractory recycling industry with sustainable solutions." };
  const vision = { title: content.about_vision_title || "Our Vision", body: content.about_vision_body || "To become a global leader in circular economy innovation." };
  const conclusion = { title: content.about_conclusion_title || "Your Strategic Partner in Sustainable Growth", body: content.about_conclusion_body || "Profitability and sustainability are no longer a compromise." };

  return (
    <main>
      {/* Hero */}
      <section className="relative h-[60vh] flex items-center justify-center text-center">

        <img
          src={hero.image || "/silica.jpg"}
          className="absolute w-full h-full object-cover"
          alt="hero"
        />

        <div className="absolute inset-0 bg-gradient-to-b from-black/70 to-black/90"></div>

        <motion.div
          initial={{ opacity: 0, y: 50 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 1 }}
          className="relative z-10 text-white"
        >
            <img
              src="/logo2.png"
              alt="UniTherm Logo"
              width={200}
              height={200}
              className="mx-auto mb-4 drop-shadow-lg"
            />
          <h1 className="text-5xl font-bold mb-4">
            {hero.title}
          </h1>
          <p className="text-gray-300 whitespace-pre-line">
            {hero.body}
          </p>
        </motion.div>
      </section>

      {/* About Content */}
      <section className="py-24 bg-white">
        <div className="max-w-6xl mx-auto px-6 grid md:grid-cols-2 gap-12 items-center">

          {/* Text */}
          <motion.div
            initial={{ opacity: 0, x: -80 }}
            whileInView={{ opacity: 1, x: 0 }}
            transition={{ duration: 1 }}
          >
            <h2 className="text-3xl font-bold mb-6">
              {whoWeAre.title}
            </h2>

            <p className="text-gray-600 mb-6 whitespace-pre-line">
              {whoWeAre.body}
            </p>
          </motion.div>

          {/* Image */}
          <motion.div
            initial={{ opacity: 0, x: 80 }}
            whileInView={{ opacity: 1, x: 0 }}
            transition={{ duration: 1 }}
          >
            <img
              src={whoWeAre.image || "/95alumina.jpg"}
              className="rounded-xl shadow-lg"
              alt="about info"
            />
          </motion.div>

        </div>
      </section>

      {/* Mission & Vision */}
      <section className="py-20 bg-gray-100">
        <div className="max-w-6xl mx-auto px-6 grid md:grid-cols-2 gap-12">

          <motion.div
            whileHover={{ scale: 1.05 }}
            initial={{ opacity: 0, y: 50 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="bg-white p-8 rounded-xl shadow-md"
          >
            <h2 className="text-2xl font-bold mb-4 text-orange-500">
              {mission.title}
            </h2>
            <p className="text-gray-600 whitespace-pre-line">
              {mission.body}
            </p>
          </motion.div>

          <motion.div
            whileHover={{ scale: 1.05 }}
            initial={{ opacity: 0, y: 50 }}
            whileInView={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8, delay: 0.2 }}
            className="bg-white p-8 rounded-xl shadow-md"
          >
            <h2 className="text-2xl font-bold mb-4 text-orange-500">
              {vision.title}
            </h2>
            <p className="text-gray-600 whitespace-pre-line">
              {vision.body}
            </p>
          </motion.div>

        </div>
      </section>

      {/* Conclusion */}
      <section className="py-24 bg-gray-900 text-white text-center">

        <motion.div
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          transition={{ duration: 1 }}
          className="max-w-4xl mx-auto px-6"
        >

          <h2 className="text-3xl font-bold mb-6">
            {conclusion.title}
          </h2>

          <p className="text-gray-300 mb-6 whitespace-pre-line">
            {conclusion.body}
          </p>

          <h3 className="text-xl text-orange-400 mb-4 mt-10">
            Choose efficiency. Choose sustainability. Choose UniTherm.
          </h3>

        </motion.div>

      </section>

    </main>
  );
}