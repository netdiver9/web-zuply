import type { NextConfig } from "next";

// ZUPLY Learn moved to its own site: learn.zuply.co.kr (repo netdiver9/learn-zuply).
// Old links such as zuply.co.kr/learn/camera keep working by redirecting there.
const LEARN = "https://learn.zuply.co.kr";

const nextConfig: NextConfig = {
  async redirects() {
    return [
      { source: "/learn", destination: LEARN, permanent: true },
      { source: "/learn/:path*", destination: `${LEARN}/:path*`, permanent: true },
    ];
  },
};

export default nextConfig;
