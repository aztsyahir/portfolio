// All portfolio content lives here, taken from the CV. Edit this file to update the site.

export const PROFILE = {
  fullName: 'Muhammad Aizat Syahir',
  shortName: 'Syahir',
  role: 'Software Developer',
  location: 'Kajang, Selangor',
  email: 'aztsyahir@gmail.com',
  linkedin: 'https://www.linkedin.com/in/aizat-syahir-90816b288',
  cv: '/cv.pdf',
  tagline: 'a software developer turning business requirements into secure, reliable systems',
  about:
    "Software developer with over a year of building enterprise web applications, currently the lead developer of a visitor and site access management platform. I work across React, Spring Boot, PostgreSQL and Supabase, from requirements workshops and database design to role-based security, UAT and deployment. Let's build something reliable together!",
};

export const EXPERTISE = [
  {
    name: 'Full-Stack Web Development',
    description:
      'Enterprise web apps with React (Vite) on the front end and Spring Boot, Supabase or FastAPI behind them, connected through clean REST APIs.',
  },
  {
    name: 'System Architecture & Databases',
    description:
      'Turning business and security policies into system architecture, PostgreSQL schemas and user workflows that stay maintainable as they grow.',
  },
  {
    name: 'Security & Access Control',
    description:
      'Role-based access and Row Level Security at the database level, immutable audit logs, MyDigital ID single sign-on and PDPA-aligned data handling.',
  },
  {
    name: 'Requirements Engineering',
    description:
      'IREB CPRE certified. Stakeholder workshops, SRS and design documents, and clear requirements that keep the build aligned with what the business needs.',
  },
  {
    name: 'Testing & Deployment',
    description:
      'User acceptance testing, server deployment, operational and installation manuals, and support from first demo to go-live.',
  },
];

export interface Project {
  name: string;
  category: string;
  period: string;
  description: string;
  tags: string[];
  col1: [string, string];
  col2: string;
}

export const PROJECTS: Project[] = [
  {
    name: 'Mi-VAMS',
    category: 'Lead Developer · MIMOS',
    period: 'Oct 2025 – Present',
    description:
      'Enterprise visitor and site access platform: QR digital passes, group visits, contractor permit-to-work, staff passes, a live occupancy dashboard and immutable audit logs.',
    tags: ['React', 'Supabase', 'PostgreSQL', 'RLS', 'MyDigital ID'],
    col1: ['/images/projects/vams-1.svg', '/images/projects/vams-2.svg'],
    col2: '/images/projects/vams-3.svg',
  },
  {
    name: 'FraudX',
    category: 'Hackathon · TnG FinHack',
    period: 'Apr 2026',
    description:
      'Hybrid cloud fraud intelligence platform with recipient screening, rule + ML payment risk scoring, explainable decisions and full audit traceability.',
    tags: ['FastAPI', 'Supabase', 'AWS', 'Machine Learning'],
    col1: ['/images/projects/fraudx-1.svg', '/images/projects/fraudx-2.svg'],
    col2: '/images/projects/fraudx-3.svg',
  },
  {
    name: 'MyDigital ID Kiosk',
    category: 'Developer · MIMOS',
    period: 'Jun 2025 – Dec 2025',
    description:
      'Full standee kiosk software: troubleshooting, UAT, operation and installation manuals, and an anti-tampering app that locks the device into kiosk mode.',
    tags: ['Android', 'Kiosk Mode', 'UAT', 'SRS'],
    col1: ['/images/projects/kiosk-1.svg', '/images/projects/kiosk-2.svg'],
    col2: '/images/projects/kiosk-3.svg',
  },
  {
    name: 'UltimateNav',
    category: 'Final Year Project · UiTM',
    period: 'Oct 2023 – Aug 2024',
    description:
      'Frisbee event discovery system with attribute-based filtering. Gold award at i-JaMCSIIX 2024 and Best Presenter at the FYP exhibition.',
    tags: ['Spring Boot', 'PostgreSQL', 'Bootstrap', 'Heroku'],
    col1: ['/images/projects/nav-1.svg', '/images/projects/nav-2.svg'],
    col2: '/images/projects/nav-3.svg',
  },
];

export const EXPERIENCE = [
  {
    role: 'Engineer 1 – Software Developer',
    org: 'Lead Developer · MIMOS Services Sdn. Bhd.',
    period: 'Jun 2025 – Present',
    points: [
      'Led end-to-end design and development of an enterprise visitor and site access platform (React + Supabase/PostgreSQL).',
      'Ran requirements workshops and turned security policies into architecture, schema and workflows.',
      'Secured data with role-based access, Row Level Security and immutable audit logs, aligned with PDPA.',
      'Integrated MyDigital ID SSO and automated email notifications, cutting front-desk check-in time significantly.',
    ],
  },
  {
    role: 'Software Engineer (Intern)',
    org: 'MIMOS Services Sdn. Bhd.',
    period: 'Sep 2024 – Feb 2025',
    points: [
      'Troubleshot and improved the MyDigital ID standing kiosk code.',
      'Ran user acceptance testing and wrote operational and installation manuals.',
      'Helped prepare the System Requirement Specification for new MyDigital ID use cases.',
    ],
  },
];

export const EDUCATION = [
  {
    title: 'Bachelor of Information Systems (Hons.) – Information Systems Engineering',
    place: 'Universiti Teknologi MARA (UiTM), Jasin',
    period: 'Oct 2021 – Feb 2025',
    note: "CGPA 3.48 · Dean's List Sem 1, 2 & 6",
  },
  {
    title: 'Science Module II (Computer Science)',
    place: 'Selangor Matriculation College',
    period: 'May 2019 – Jul 2021',
    note: "CGPA 3.37 · Dean's List Sem 3 · MUET Band 4",
  },
];

export const HIGHLIGHTS = [
  { label: 'Gold Award – i-JaMCSIIX 2024', year: '2024' },
  { label: 'Best Presenter – FYP Exhibition, UiTM', year: '2024' },
  { label: 'IREB Certified Professional for Requirements Engineering', year: '2023' },
  { label: 'AI Office Productivity Certificate', year: '2025' },
  { label: 'Selangor AI Hackathon', year: '2026' },
  { label: "Touch 'n Go Digital FinHack", year: '2026' },
  { label: 'Deriv Hackathon (JomHack)', year: '2026' },
];

export const SKILLS = [
  'Java', 'JavaScript', 'React', 'Vite', 'Spring Boot', 'JSP', 'Node.js', 'FastAPI',
  'PostgreSQL', 'Supabase', 'Oracle SQL', 'REST APIs', 'HTML', 'CSS', 'Bootstrap', 'Git', 'GitHub',
  'Linux', 'Server Deployment', 'UAT', 'Figma',
];
