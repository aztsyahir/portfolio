import { Award, GraduationCap, Sparkles } from 'lucide-react';
import FadeIn from '../components/FadeIn';
import { AI_TOOLS, EDUCATION, EXPERIENCE, HIGHLIGHTS, LANGUAGES, SKILLS } from '../data/profile';

const INK = '#0C0C0C';
const BORDER = '1px solid rgba(12, 12, 12, 0.15)';

function SubHeading({ children }: { children: string }) {
  return (
    <h3
      className="mb-6 font-black uppercase leading-none tracking-tight sm:mb-8"
      style={{ fontSize: 'clamp(1.6rem, 4vw, 3.2rem)', color: INK }}
    >
      {children}
    </h3>
  );
}

export default function ExperienceSection() {
  return (
    <section
      id="experience"
      className="relative z-20 -mt-10 rounded-t-[40px] px-5 pb-28 pt-20 sm:-mt-12 sm:rounded-t-[50px] sm:px-8 sm:pt-24 md:-mt-14 md:rounded-t-[60px] md:px-10 md:pt-32"
      style={{ background: '#FFFFFF', color: INK }}
    >
      <FadeIn y={40}>
        <h2
          className="mb-16 text-center font-black uppercase leading-none tracking-tight sm:mb-20 md:mb-28"
          style={{ fontSize: 'clamp(3rem, 12vw, 160px)' }}
        >
          Experience
        </h2>
      </FadeIn>

      <div className="mx-auto max-w-5xl">
        {/* Work */}
        <ul>
          {EXPERIENCE.map((job, i) => (
            <FadeIn
              key={job.role}
              as="li"
              delay={i * 0.1}
              className="grid gap-4 py-8 sm:py-10 md:grid-cols-[1fr_2fr] md:gap-10 md:py-12"
              style={{ borderTop: BORDER, borderBottom: i === EXPERIENCE.length - 1 ? BORDER : undefined }}
            >
              <div>
                <p className="font-light uppercase tracking-widest opacity-60" style={{ fontSize: 'clamp(0.75rem, 1.1vw, 0.95rem)' }}>
                  {job.period}
                </p>
                <h3 className="mt-2 font-medium uppercase leading-tight" style={{ fontSize: 'clamp(1.1rem, 2vw, 1.7rem)' }}>
                  {job.role}
                </h3>
                <p className="mt-1 font-light opacity-70" style={{ fontSize: 'clamp(0.85rem, 1.2vw, 1rem)' }}>
                  {job.org}
                </p>
              </div>
              <ul className="flex flex-col gap-3">
                {job.points.map((pt) => (
                  <li
                    key={pt}
                    className="relative pl-5 font-light leading-relaxed opacity-70"
                    style={{ fontSize: 'clamp(0.85rem, 1.4vw, 1.1rem)' }}
                  >
                    <span className="absolute left-0 top-[0.65em] h-1.5 w-1.5 rounded-full" style={{ background: '#B600A8' }} />
                    {pt}
                  </li>
                ))}
              </ul>
            </FadeIn>
          ))}
        </ul>

        <div className="mt-20 grid gap-16 md:mt-28 md:grid-cols-2 md:gap-12">
          {/* Education */}
          <FadeIn>
            <SubHeading>Education</SubHeading>
            <ul className="flex flex-col gap-6">
              {EDUCATION.map((ed) => (
                <li key={ed.title} className="flex gap-4">
                  <GraduationCap className="mt-1 h-6 w-6 flex-shrink-0" strokeWidth={1.5} />
                  <div>
                    <p className="font-medium leading-snug" style={{ fontSize: 'clamp(0.95rem, 1.4vw, 1.15rem)' }}>
                      {ed.title}
                    </p>
                    <p className="font-light opacity-70">{ed.place}</p>
                    <p className="text-sm font-light opacity-60">
                      {ed.period} · {ed.note}
                    </p>
                  </div>
                </li>
              ))}
            </ul>
          </FadeIn>

          {/* Awards, certs, hackathons */}
          <FadeIn delay={0.1}>
            <SubHeading>Highlights</SubHeading>
            <ul className="flex flex-col">
              {HIGHLIGHTS.map((h) => (
                <li key={h.label} className="flex items-start gap-4 py-3" style={{ borderBottom: BORDER }}>
                  {h.icon ? (
                    <img src={h.icon} alt="" loading="lazy" className="mt-0.5 h-5 w-5 flex-shrink-0 rounded-md" />
                  ) : (
                    <Award className="mt-0.5 h-5 w-5 flex-shrink-0" strokeWidth={1.5} />
                  )}
                  <span className="flex-1 font-light" style={{ fontSize: 'clamp(0.9rem, 1.3vw, 1.05rem)' }}>
                    {h.label}
                  </span>
                  <span className="text-sm font-medium opacity-50">{h.year}</span>
                </li>
              ))}
            </ul>
          </FadeIn>
        </div>

        {/* Skills */}
        <FadeIn className="mt-20 md:mt-28">
          <SubHeading>Toolkit</SubHeading>
          <ul className="flex flex-wrap gap-2 sm:gap-3">
            {SKILLS.map((s) => (
              <li
                key={s}
                className="rounded-full border-2 px-4 py-1.5 text-sm font-medium uppercase tracking-wider sm:px-5 sm:py-2 sm:text-base"
                style={{ borderColor: INK }}
              >
                {s}
              </li>
            ))}
          </ul>

          <div className="mt-12 grid gap-12 md:grid-cols-2">
            <div>
              <p className="mb-4 font-medium uppercase tracking-widest opacity-60">AI tools & IDEs</p>
              <ul className="flex flex-wrap gap-2 sm:gap-3">
                {AI_TOOLS.map((t) => (
                  <li
                    key={t.name}
                    className="flex items-center gap-2 rounded-full px-4 py-1.5 text-sm font-medium uppercase tracking-wider text-white sm:px-5 sm:py-2 sm:text-base"
                    style={{ background: INK }}
                  >
                    {t.logo ? (
                      <img src={t.logo} alt="" loading="lazy" className="h-5 w-5 flex-shrink-0 rounded object-contain" />
                    ) : (
                      <Sparkles className="h-5 w-5 flex-shrink-0" strokeWidth={1.75} />
                    )}
                    {t.name}
                  </li>
                ))}
              </ul>
            </div>
            <div>
              <p className="mb-4 font-medium uppercase tracking-widest opacity-60">Languages</p>
              <ul className="flex flex-col">
                {LANGUAGES.map((l) => (
                  <li key={l.name} className="flex justify-between py-2" style={{ borderBottom: BORDER }}>
                    <span className="font-medium">{l.name}</span>
                    <span className="font-light opacity-60">{l.level}</span>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </FadeIn>
      </div>
    </section>
  );
}
