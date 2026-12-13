// Ρύθμιση Tailwind CSS (v3) για το thecybersec.gr.
// Το CSS παράγεται κατά το build στο GitHub Actions (.github/workflows/hugo.yml),
// διαβάζοντας τις κλάσεις από τις έτοιμες σελίδες στο public/.
// Το theme εδώ πρέπει να μένει ίδιο με το tailwind.config του
// layouts/partials/header.html, που χρησιμοποιεί το hugo server τοπικά.
module.exports = {
  darkMode: 'class',
  content: ['./public/**/*.html', './public/**/*.js'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['system-ui', '-apple-system', 'sans-serif'],
        mono: ['ui-monospace', 'SFMono-Regular', 'Menlo', 'Monaco', 'Consolas', 'monospace'],
      },
      colors: {
        slate: {
          950: '#020617',
          900: '#0f172a',
          800: '#1e293b',
          300: '#cbd5e1',
          400: '#94a3b8',
        },
        fluent: {
          bg: '#020617',
          panel: '#0f172a',
          border: '#1e293b',
          hover: '#1e293b',
          textPrimary: '#f8fafc',
          textSecondary: '#94a3b8',
          blue: '#3b82f6',
          green: '#10b981',
          purple: '#a855f7',
        },
      },
    },
  },
  plugins: [require('@tailwindcss/typography')],
};
