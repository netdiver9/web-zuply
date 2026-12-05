import type { NextConfig } from "next";

// learn.zuply.co.kr 와 zuply.co.kr/learn 를 public/learn 의 정적 레슨 페이지로 연결
const LEARN_HOST = [{ type: "host" as const, value: "learn.zuply.co.kr" }];

// 가이드 사진 보호: 다른 사이트가 사진 주소를 직접 걸어 쓰면(핫링크) 안내 이미지로 바꾼다.
// 우리 사이트·미리보기·로컬에서 열거나, 리퍼러 없이 직접 연 경우(링크 공유)는 그대로 보여 준다.
const GUIDE_PHOTOS = "/learn/:guide([a-z0-9-]+)/photos/:file*";
const OTHER_SITE_REFERER = [
  {
    type: "header" as const,
    key: "referer",
    value: "(?!https?://([a-z0-9-]+\\.)*(zuply\\.co\\.kr|vercel\\.app|localhost)(:\\d+)?(/|$)).+",
  },
];

const nextConfig: NextConfig = {
  async redirects() {
    return [
      { source: GUIDE_PHOTOS, has: OTHER_SITE_REFERER, destination: "/learn/hotlink.svg", permanent: false },
    ];
  },
  async headers() {
    return [
      {
        // 이미지 검색에 수집되지 않게 (사진은 강의 페이지에서만 보도록)
        source: GUIDE_PHOTOS,
        headers: [{ key: "X-Robots-Tag", value: "noindex, noimageindex" }],
      },
    ];
  },
  async rewrites() {
    return {
      beforeFiles: [
        { source: "/", has: LEARN_HOST, destination: "/learn/index.html" },
        // 카메라 레슨만 모아 보는 목록: learn.zuply.co.kr/cam, zuply.co.kr/learn/cam
        { source: "/cam", has: LEARN_HOST, destination: "/learn/index.html" },
        { source: "/:topic([a-z0-9-]+)", has: LEARN_HOST, destination: "/learn/:topic/index.html" },
        { source: "/learn", destination: "/learn/index.html" },
        { source: "/learn/cam", destination: "/learn/index.html" },
        { source: "/learn/:topic([a-z0-9-]+)", destination: "/learn/:topic/index.html" },
      ],
    };
  },
};

export default nextConfig;
