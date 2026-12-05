import type { MetadataRoute } from 'next';

export default function sitemap(): MetadataRoute.Sitemap {
  const lastModified = new Date();
  return [
    { url: 'https://lap-tite-coursiere.vercel.app', lastModified, changeFrequency: 'monthly', priority: 1 },
    { url: 'https://lap-tite-coursiere.vercel.app/mentions', lastModified, changeFrequency: 'yearly', priority: 0.3 },
  ];
}