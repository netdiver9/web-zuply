import type { Metadata, Viewport } from "next";
import { Geist, Geist_Mono } from "next/font/google";
// Noto Sans KR (SIL OFL 1.1)은 npm 패키지의 파일을 쓴다. next/font/google 로 받으면
// 한글 글꼴 조각 수백 개를 빌드 때마다 내려받다가 실패해 배포가 깨진 적이 있다.
import "@fontsource-variable/noto-sans-kr";
import "./globals.css";

// 셀프 호스팅 웹폰트. 기기 기본 글꼴(iOS=SF Pro, Android=Roboto)에 맡기면
// 같은 페이지가 기기마다 다르게 보이므로 세 계열 모두 직접 싣는다.
const geist = Geist({
  subsets: ["latin"],
  variable: "--font-geist",
  display: "swap",
});

const geistMono = Geist_Mono({
  subsets: ["latin"],
  variable: "--font-geist-mono",
  display: "swap",
});

export const metadata: Metadata = {
  title: "Zuply Studio — WEB · APP · AI 제작 스튜디오",
  description: "아이디어를 실제 제품으로. 전략, UX/UI, 웹·앱 개발, AI 자동화, 배포까지 하나의 팀으로 만듭니다.",
};

// 모바일 브라우저 상단/하단 크롬을 페이지 배경과 같은 색으로 맞춘다.
export const viewport: Viewport = {
  themeColor: "#080b12",
  colorScheme: "dark",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="ko"
      className={`scroll-smooth ${geist.variable} ${geistMono.variable}`}
    >
      <body className="bg-[#080b12] text-white antialiased">{children}</body>
    </html>
  );
}
