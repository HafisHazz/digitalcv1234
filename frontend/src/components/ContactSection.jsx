export default function ContactSection({ contact }) {
  return (
    <section id="ct">
      <h2 className="h2 g">{contact.heading}</h2>
      {contact.portfolio_handle && (
        <p>
          <a
            href={`https://${contact.portfolio_handle}`}
            target="_blank"
            rel="noreferrer"
          >
            {contact.portfolio_handle}
          </a>
        </p>
      )}
      <a className="btn" href={`mailto:${contact.email}`}>
        {contact.email}
      </a>
      <div className="ln">
        {contact.links.map((link) => {
          const isExternal = link.href.startsWith('http')
          return (
            <a
              key={link.href}
              href={link.href}
              target={isExternal ? '_blank' : undefined}
              rel={isExternal ? 'noreferrer' : undefined}
            >
              {link.label}
            </a>
          )
        })}
      </div>
      <p style={{ opacity: 0.5, fontSize: '0.9rem' }}>
        {contact.location_line}
      </p>
    </section>
  )
}
