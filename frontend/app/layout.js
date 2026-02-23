import "./globals.css"


export const metadata = {
  title: "EdgeModel Doctor",
  description: "AMD Edge AI Benchmark Commander"
}


export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
