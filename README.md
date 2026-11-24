# Syahir -- Portfolio

React + TypeScript + Tailwind CSS + Framer Motion + Lucide React, built with Vite.

## Run it

```bash
npm install
npm run dev      # http://localhost:5173
npm run build    # production build in dist/
```

## Structure

```
src/
  App.tsx                     section order
  index.css                   global reset, Kanit font, .hero-heading gradient
  data/profile.ts             ALL TEXT CONTENT (edit this to update the site)
  components/
    FadeIn.tsx                whileInView fade/slide wrapper (motion.create)
    Magnet.tsx                mouse-following magnetic effect
    AnimatedText.tsx          scroll-driven char-by-char reveal
    ContactButton.tsx         gradient "Contact Me" pill
    OutlineButton.tsx         ghost outline pill
  sections/
    HeroSection.tsx
    MarqueeSection.tsx
    AboutSection.tsx
    ServicesSection.tsx
    ProjectsSection.tsx       sticky stacking cards
    ExperienceSection.tsx     work, education, highlights, toolkit
    ContactSection.tsx        contact + footer
public/
  cv.pdf                    downloadable CV
  images/                   generated SVG illustrations (hero, projects, skills, decor)
```

## Swapping in your photo

The hero uses `public/images/hero.svg`. To use your own photo, drop a transparent PNG cut-out
at `public/images/portrait.png` and change `HERO_IMAGE` in `src/sections/HeroSection.tsx`.

## Regenerating the illustrations

`scripts/gen_assets.py` draws every SVG in `public/images`:

```bash
python scripts/gen_assets.py public/images
```
