import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "[PRODUCT NAME] — [CLEAR BENEFIT]",
  description: "[Accurate product description]",
  openGraph: { title: "[PRODUCT NAME]", description: "[Accurate product description]", type: "website" }
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="pt-BR"><body>{children}</body></html>;
}
