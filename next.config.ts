import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  async redirects() {
    return [{ source: '/la-ptite-coursiere', destination: '/', permanent: true }];
  },
};

export default nextConfig;
