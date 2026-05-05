"use client";

import { motion } from "framer-motion";
import { FaEnvelope, FaGlobe, FaMapMarkerAlt, FaPhoneAlt } from "react-icons/fa";
import { useState, useEffect, Suspense } from "react";
import { useSearchParams } from "next/navigation";
import { submitInquiry, fetchCompanyInfo, fetchSiteSettings, getImageSrc } from "@/lib/api";

function ContactForm() {
  const searchParams = useSearchParams();
  const productId = searchParams.get('product_id');
  const productTitle = searchParams.get('product_title');

  const [formData, setFormData] = useState({
    full_name: "",
    email: "",
    phone: "",
    company: "",
    subject: productTitle ? `Inquiry regarding ${productTitle}` : "",
    message: "",
    product: productId || null
  });

  const [status, setStatus] = useState<"idle" | "loading" | "success" | "error">("idle");
  const [errorMsg, setErrorMsg] = useState("");

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setStatus("loading");
    setErrorMsg("");

    try {
      await submitInquiry(formData);
      setStatus("success");
      setFormData({
        full_name: "", email: "", phone: "", company: "", subject: "", message: "", product: null
      });
    } catch (err: any) {
      setStatus("error");
      setErrorMsg("Failed to submit inquiry. Please try again later.");
    }
  };

  if (status === "success") {
    return (
      <div className="bg-green-50 border border-green-200 text-green-700 p-6 rounded-lg text-center">
        <h3 className="text-xl font-bold mb-2">Thank you!</h3>
        <p>Your inquiry has been successfully submitted. Our team will get back to you shortly.</p>
        <button 
          onClick={() => setStatus("idle")}
          className="mt-4 bg-green-600 text-white px-6 py-2 rounded shadow hover:bg-green-700 transition"
        >
          Send Another
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div className="grid md:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Full Name *</label>
          <input required type="text" name="full_name" value={formData.full_name} onChange={handleChange} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none" />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Email Address *</label>
          <input required type="email" name="email" value={formData.email} onChange={handleChange} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none" />
        </div>
      </div>
      
      <div className="grid md:grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Phone Number</label>
          <input type="tel" name="phone" value={formData.phone} onChange={handleChange} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none" />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">Company</label>
          <input type="text" name="company" value={formData.company} onChange={handleChange} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none" />
        </div>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">Subject *</label>
        <input required type="text" name="subject" value={formData.subject} onChange={handleChange} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none" />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">Message *</label>
        <textarea required name="message" value={formData.message} onChange={handleChange} rows={5} className="w-full border border-gray-300 rounded-lg px-4 py-2 focus:ring-2 focus:ring-orange-500 focus:outline-none"></textarea>
      </div>

      {status === "error" && (
        <div className="text-red-500 text-sm py-2">{errorMsg}</div>
      )}

      <button 
        type="submit" 
        disabled={status === "loading"}
        className={`w-full bg-orange-500 text-white font-semibold py-3 rounded-lg shadow-lg hover:bg-orange-600 transition ${status === "loading" ? "opacity-70 cursor-not-allowed" : ""}`}
      >
        {status === "loading" ? "Submitting..." : "Submit Inquiry"}
      </button>
    </form>
  );
}

export default function Contact() {
  const [settings, setSettings] = useState<any>(null);
  const [companyInfo, setCompanyInfo] = useState<Record<string, string>>({});

  useEffect(() => {
    fetchSiteSettings().then(setSettings).catch(() => {});
    fetchCompanyInfo().then(setCompanyInfo).catch(() => {});
  }, []);

  return (
    <main className="relative min-h-screen text-white bg-gray-50 pt-20">
      <section className="pt-24 pb-16 px-6 text-center text-gray-900">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          {settings?.logo ? (
            <img src={getImageSrc(settings.logo)} alt="Logo" className="mx-auto mb-6 drop-shadow-sm h-24 object-contain" />
          ) : (
            <img src="/logo2.png" alt="UniTherm Logo" className="mx-auto mb-6 drop-shadow-sm h-24 object-contain" />
          )}
          <h1 className="text-4xl md:text-5xl font-bold mb-4">Contact Us</h1>
          <p className="text-gray-600 text-lg max-w-2xl mx-auto">
            Get in touch with our team for inquiries, product quotes, or any information about our sustainable refractory solutions.
          </p>
        </motion.div>
      </section>

      <section className="max-w-6xl mx-auto px-6 grid md:grid-cols-2 gap-12 pb-20">
        
        {/* Form Container */}
        <motion.div
          initial={{ opacity: 0, x: -40 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.3, duration: 0.8 }}
          className="bg-white p-8 rounded-2xl shadow-xl border border-gray-100 text-gray-800"
        >
          <h2 className="text-2xl font-semibold mb-6">Send us a message</h2>
          <Suspense fallback={<div>Loading form...</div>}>
            <ContactForm />
          </Suspense>
        </motion.div>

        {/* Contact Info Container */}
        <motion.div
          initial={{ opacity: 0, x: 40 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.6, duration: 0.8 }}
          className="flex flex-col justify-center gap-8 text-gray-900"
        >
          {companyInfo.address && (
            <div className="bg-white p-6 rounded-2xl shadow-md border hover:-translate-y-1 transition duration-300 border-gray-100 flex items-start gap-4">
              <div className="bg-orange-100 text-orange-600 p-4 rounded-full text-2xl">
                <FaMapMarkerAlt />
              </div>
              <div>
                <h3 className="text-xl font-bold text-gray-900 mb-1">Headquarters</h3>
                <p className="text-gray-600">{companyInfo.address}</p>
              </div>
            </div>
          )}

          {companyInfo.email && (
            <div className="bg-white p-6 rounded-2xl shadow-md border hover:-translate-y-1 transition duration-300 border-gray-100 flex items-start gap-4">
              <div className="bg-blue-100 text-blue-600 p-4 rounded-full text-2xl">
                <FaEnvelope />
              </div>
              <div>
                <h3 className="text-xl font-bold text-gray-900 mb-1">Email Us</h3>
                <p className="text-gray-600">{companyInfo.email}</p>
              </div>
            </div>
          )}

          {companyInfo.phone && (
            <div className="bg-white p-6 rounded-2xl shadow-md border hover:-translate-y-1 transition duration-300 border-gray-100 flex items-start gap-4">
              <div className="bg-green-100 text-green-600 p-4 rounded-full text-2xl">
                <FaPhoneAlt />
              </div>
              <div>
                <h3 className="text-xl font-bold text-gray-900 mb-1">Call Us</h3>
                <p className="text-gray-600">{companyInfo.phone}</p>
              </div>
            </div>
          )}

        </motion.div>
      </section>
    </main>
  );
}