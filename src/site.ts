// Edit your personal details here — used across the whole site.
export const SITE = {
  name: 'Michael Muir',
  headline: 'Creative Technologist +',
  tagline: 'Visual Effects, Real-Time and AI',
  skills: [
    'Agentic and Generative AI',
    'Real-Time Visualization',
    'Product Management',
    'VFX Supervision',
    'Pipeline Development',
    'Look Development',
    'Lighting',
    'Compositing',
  ],
  // Primary reels on the home page: use vimeoId (number in vimeo.com/123) or youtubeId (part after watch?v=)
  reels: [
    { title: 'VFX Showreel', vimeoId: '1251948847', tip: 'Look development, lighting, FX and compositing on feature films at ILM and Sony Pictures Imageworks.' },
    { title: 'Feature Animation Showreel', vimeoId: '1251964405', tip: 'Look development, lighting and CG supervision on animated features at Sony Pictures Imageworks and Laika.' },
  ],
  // Faint interactive dot background on every page. Set to false to turn it off.
  // Ask search engines not to list the site, and AI crawlers to stay away (see public/robots.txt)
  hideFromSearch: true,
  // Popup descriptions when hovering reels and project cards (not Generative AI sets). Set to false to turn off.
  hoverTips: true,
  dots: true,
  // Accent colour drifts randomly between orange, green and violet. Set to false for solid orange.
  accentCycle: true,
  // Glowing accent-coloured dots behind the home page title (like the blog). Set to false to turn it off.
  heroGlow: true,
  // Blue anamorphic lens flare behind the Filmography posters. Set to false to turn it off.
  lensFlare: true,
  // 3D award statuette (turntable sprite) in front of posters with an "award" field in credits.json
  awardStatuettes: true,
  // Small star sparkles that pop on the statuette's gold figure to draw the eye. Set to false to turn it off.
  awardGlints: true,
  email: 'mvmuir@gmail.com',
  links: {
    vimeo: 'https://vimeo.com/showcase/12520440',
    linkedin: 'https://www.linkedin.com/in/muirmichael/',
    github: 'https://github.com/michael-muir',
    imdb: 'https://www.imdb.com/name/nm1145926/',
    blog: 'https://michael-muir.com/astro_blog/',
  },
};

// Display names for the links above
export const LINK_LABELS: Record<string, string> = {
  vimeo: 'Vimeo',
  linkedin: 'LinkedIn',
  github: 'GitHub',
  imdb: 'IMDb',
  blog: 'Blog',
};
