export default function CredentialsSection({
  education,
  certifications,
  achievements,
}) {
  return (
    <section id="cred">
      <h2 className="h2">Credentials</h2>
      <div className="cred-grid">
        <div className="cred-block">
          <h3>Education</h3>
          {education.map((edu) => (
            <div className="cred-item" key={edu.degree}>
              <strong>{edu.degree}</strong>
              <p>{edu.institution}</p>
              <span className="cred-year">{edu.year}</span>
            </div>
          ))}
        </div>

        <div className="cred-block">
          <h3>Key Achievements</h3>
          <ul className="cred-list">
            {achievements.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>

        <div className="cred-block cred-wide">
          <h3>Professional Certifications ({certifications.length})</h3>
          <div className="cert-grid">
            {certifications.map((cert) => (
              <div className="cert-card" key={cert.title}>
                {cert.category && (
                  <span className="cert-cat">{cert.category}</span>
                )}
                <strong>{cert.title}</strong>
                <p>
                  {cert.issuer} ({cert.year})
                </p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  )
}
