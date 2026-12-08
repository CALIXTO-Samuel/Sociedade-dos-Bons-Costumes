import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "A Sociedade dos Bons Costumes | Ashbourne",
  description: "Uma vida inteira aguarda por você em Ashbourne.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="pt-BR">
      <body>{children}</body>
    </html>
  );
}
