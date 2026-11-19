const path = require('path');

module.exports = {
  darkMode: 'class',
  content: [
    path.join(__dirname, 'template.html'),
    path.join(__dirname, '..', 'scripts', 'build_dashboard.py')
  ],
  theme: {
    extend: {
      fontFamily: {
        serif: ['"Noto Serif SC"', '"Songti SC"', '"SimSun"', 'ui-serif', 'Georgia', 'serif'],
        sans: ['"PingFang SC"', '"Microsoft YaHei"', '"Noto Sans SC"', 'system-ui', 'sans-serif'],
        cinzel: ['Cinzel', 'Georgia', 'serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'monospace']
      },
      colors: {
        obsidian: {
          deep: '#06070b',
          bg: '#090b12',
          surface: '#10131d',
          card: '#151926',
          border: 'rgba(255, 255, 255, 0.08)',
          borderGold: 'rgba(212, 168, 83, 0.4)'
        },
        parchment: '#f4ede0',
        gold: {
          light: '#fef08a',
          glow: '#fbbf24',
          DEFAULT: '#d4a853',
          dark: '#855b1a'
        }
      }
    }
  },
  plugins: []
};
