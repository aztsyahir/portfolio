import { Download, Linkedin, Mail, MapPin } from 'lucide-react';
import FadeIn from '../components/FadeIn';
import ContactButton from '../components/ContactButton';
import OutlineButton from '../components/OutlineButton';
import { PROFILE } from '../data/profile';

export default function ContactSection() {
  return (
    <section
      id="contact"
      className="relative z-30 -mt-10 flex min-h-[80vh] flex-col rounded-t-[40px] px-5 pt-20 sm:-mt-12 sm:rounded-t-[50px] sm:px-8 sm:pt-24 md:-mt-14 md:rounded-t-[60px] md:px-10 md:pt-32"
      style={{ background: '#0C0C0C' }}
    >
      <div className="flex flex-1 flex-col items-center justify-center gap-10 text-center sm:gap-14">
        <FadeIn y={40}>
          <h2
            className="hero-heading font-black uppercase leading-none tracking-tight"
            style={{ fontSize: 'clamp(3rem, 12vw, 160px)' }}
          >
            Let&apos;s talk
          </h2>
        </FadeIn>

        <FadeIn delay={0.1}>
          <p className="max-w-[560px] font-light leading-relaxed text-[#D7E2EA]" style={{ fontSize: 'clamp(1rem, 2vw, 1.35rem)' }}>
            Open to software developer roles, freelance builds and hackathon teams. Drop me a message and I&apos;ll get back to you.
          </p>
        </FadeIn>

        <FadeIn delay={0.2} className="flex flex-col items-center gap-4 sm:flex-row">
          <ContactButton label="Email Me" />
          <OutlineButton href={PROFILE.linkedin} external>
            <Linkedin className="h-4 w-4 sm:h-5 sm:w-5" /> LinkedIn
          </OutlineButton>
          <OutlineButton href={PROFILE.cv} download>
            <Download className="h-4 w-4 sm:h-5 sm:w-5" /> CV
          </OutlineButton>
        </FadeIn>

        <FadeIn delay={0.3} className="flex flex-col items-center gap-3 text-[#D7E2EA]/70 sm:flex-row sm:gap-8">
          <a href={`mailto:${PROFILE.email}`} className="flex items-center gap-2 transition-opacity hover:opacity-70">
            <Mail className="h-4 w-4" /> {PROFILE.email}
          </a>
          <span className="flex items-center gap-2">
            <MapPin className="h-4 w-4" /> {PROFILE.location}, Malaysia
          </span>
        </FadeIn>
      </div>

      <footer className="mt-20 flex flex-col items-center justify-between gap-2 border-t border-[#D7E2EA]/15 py-8 text-sm uppercase tracking-wider text-[#D7E2EA]/50 sm:flex-row">
        <span>© {new Date().getFullYear()} {PROFILE.fullName}</span>
        <span>{PROFILE.role}</span>
      </footer>
    </section>
  );
}
