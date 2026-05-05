const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000/api/v1';
export const MEDIA_BASE_URL = process.env.NEXT_PUBLIC_MEDIA_URL || 'http://127.0.0.1:8000';

/**
 * Resolves a backend image URL to a full displayable URL.
 * Backend now returns absolute URLs, but if it's a relative path, prefix it.
 * Falls back to a local placeholder image.
 */
export function getImageSrc(url: string | null | undefined, fallback = '/silica.jpg'): string {
  if (!url) return fallback;
  if (url.startsWith('http://') || url.startsWith('https://')) return url;
  // Legacy: relative path — prefix with media base
  return `${MEDIA_BASE_URL}${url}`;
}

/**
 * Generic fetch wrapper with error details
 */
async function apiFetch(path: string, options?: RequestInit) {
  const res = await fetch(`${API_BASE_URL}${path}`, {
    cache: 'no-store',
    ...options,
  });
  if (!res.ok) {
    const detail = await res.text().catch(() => res.statusText);
    throw new Error(`API error ${res.status}: ${detail}`);
  }
  return res.json();
}

export const fetchProducts = (params: Record<string, string> = {}) => {
  const query = new URLSearchParams(params).toString();
  return apiFetch(`/products/${query ? `?${query}` : ''}`);
};

export const fetchFeaturedProducts = () =>
  apiFetch('/products/featured/');

export const fetchProductDetail = (slug: string) =>
  apiFetch(`/products/${slug}/`);

export const fetchPageContents = () =>
  apiFetch(`/content/pages/`);

export const fetchCompanyInfo = () =>
  apiFetch('/content/company-info/');

export const fetchSiteSettings = () =>
  apiFetch('/content/site-settings/');

export const submitInquiry = (data: Record<string, any>) =>
  apiFetch('/inquiries/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
