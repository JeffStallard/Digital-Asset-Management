import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';

const certRoot = '/Digital-Asset-Management/Portfolio/certs/';
const certifications = [
  {title: 'Generative AI Leader', file: 'GenerativeAILeader20261221-20-2y80c5'},
  {title: 'Adobe Experience Manager Foundations', file: 'adobeexperiencemanagerfoundations-20261022'},
];

const areas = [
  {title: 'About', detail: 'Career background and approach to technical communication.', to: '/about/'},
  {title: 'Resume', detail: 'Experience, skills, education, and professional credentials.', href: 'https://jeffstallard.github.io/Digital-Asset-Management/resume/Jeffrey%20M%20Stallard%20Resume.pdf'},
  {title: 'Portfolio', detail: 'Online help, installation documentation, release notes, and a live repository project.', to: '/portfolio/'},
  {title: 'Blog', detail: 'Notes on writing, information architecture, and documentation practices.', to: '/blog/'},
];

export default function Home() {
  return (
    <Layout title="Technical writing and documentation" description="Professional portfolio of Jeffrey M Stallard">
      <main>
        <section className="portfolio-hero">
          <div className="container portfolio-hero-layout">
            <div>
            <p className="portfolio-kicker">TECHNICAL COMMUNICATION • INFORMATION MANAGEMENT</p>
            <h1>Jeffrey M Stallard</h1>
            <p className="portfolio-lead">Senior Technical Writer who owns the end-to-end enterprise ERP documentation lifecycle, lends expertise to customer-facing departments to help solve their content problems, and develops human-in-the-loop AI workflows with human validation checkpoints.</p>
            <div className="portfolio-actions">
              <Link className="button button--primary button--lg" to="/portfolio/">View writing samples</Link>
              <Link className="button button--primary button--lg" href="https://jeffstallard.github.io/Digital-Asset-Management/resume/Jeffrey%20M%20Stallard%20Resume.pdf">View resume</Link>
            </div>
            </div>
            <aside className="portfolio-certifications" aria-label="Certificates">
              {certifications.map(({title, file}) => (
                <a className="portfolio-cert" key={file} href={`${certRoot}${file}.pdf`} target="_blank" rel="noopener noreferrer">
                  <img src={`${certRoot}${file}.png`} alt={`${title} certificate`} />
                  <span>{title} ↗</span>
                </a>
              ))}
            </aside>
          </div>
        </section>
        <section className="container portfolio-section" aria-labelledby="explore-heading">
          <h2 id="explore-heading">Explore the site</h2>
          <div className="portfolio-grid">
            {areas.map(({title, detail, to, href}) => (
              <Link className="portfolio-card" {...(href ? {href} : {to})} key={title}>
                <h3>{title}</h3>
                <p>{detail}</p>
                <span className="portfolio-card-link">Explore →</span>
              </Link>
            ))}
          </div>
        </section>
      </main>
    </Layout>
  );
}
