import React, { useState, useEffect } from 'react';

interface EnquiryModalProps {
  initialProject?: string;
}

export const EnquiryModal: React.FC<EnquiryModalProps> = ({ initialProject = 'all' }) => {
  const [isOpen, setIsOpen] = useState(false);
  const [selectedProject, setSelectedProject] = useState(initialProject);
  const [fullName, setFullName] = useState('');
  const [phone, setPhone] = useState('');
  const [email, setEmail] = useState('');
  const [whatsappOptin, setWhatsappOptin] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isSuccess, setIsSuccess] = useState(false);
  const [submitError, setSubmitError] = useState<string | null>(null);

  // Background offline queue listener & processor
  useEffect(() => {
    const processQueuedLeads = async () => {
      try {
        const queued = localStorage.getItem('pscl_offline_lead_vault');
        if (queued) {
          const leads = JSON.parse(queued);
          if (Array.isArray(leads) && leads.length > 0) {
            for (const lead of leads) {
              await fetch('/api/lead-capture', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
                body: JSON.stringify(lead)
              }).catch(() => {});
            }
            localStorage.removeItem('pscl_offline_lead_vault');
          }
        }
      } catch (e) {}
    };

    window.addEventListener('online', processQueuedLeads);
    processQueuedLeads();

    const handleOpen = (e: CustomEvent) => {
      if (e.detail && e.detail.project) {
        setSelectedProject(e.detail.project);
      }
      setIsOpen(true);
    };

    window.addEventListener('open-enquiry-modal' as any, handleOpen);
    (window as any).openEnquiryModal = (projectOrEvent?: any) => {
      if (typeof projectOrEvent === 'string') {
        setSelectedProject(projectOrEvent);
      }
      setIsOpen(true);
    };

    // Auto-open enquiry modal on website load (SEO & UX safe)
    let autoOpenTimer: ReturnType<typeof setTimeout> | null = null;
    try {
      const path = (window.location.pathname || '').toLowerCase();
      const ua = navigator.userAgent || '';
      const isBot = Boolean(navigator.webdriver) || /bot|crawl|spider|googlebot|bingbot|lighthouse|gtmetrix|pagespeed/i.test(ua);
      const isExcludedPage = path.startsWith('/thank-you') || path.startsWith('/404');
      const alreadyDismissed = sessionStorage.getItem('pscl_modal_dismissed') === '1';
      const alreadySubmitted = Boolean(localStorage.getItem('pscl_last_lead'));

      if (!isBot && !isExcludedPage && !alreadyDismissed && !alreadySubmitted) {
        autoOpenTimer = setTimeout(() => {
          setIsOpen(true);
        }, 3000);
      }
    } catch (e) {}

    return () => {
      window.removeEventListener('online', processQueuedLeads);
      window.removeEventListener('open-enquiry-modal' as any, handleOpen);
      if (autoOpenTimer) clearTimeout(autoOpenTimer);
    };
  }, []);

  const closeModal = () => {
    setIsOpen(false);
    try {
      sessionStorage.setItem('pscl_modal_dismissed', '1');
    } catch (e) {}
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!phone || phone.length < 10) {
      setSubmitError('Please enter a valid 10-digit mobile number.');
      return;
    }
    setSubmitError(null);
    setIsSubmitting(true);

    const leadPayload = {
      name: fullName,
      phone: `+91${phone}`,
      email: email || 'N/A',
      project: selectedProject,
      whatsappOptin: whatsappOptin ? 'YES' : 'NO',
      source: window.location.href,
      timestamp: new Date().toISOString(),
      _subject: `🌟 New Website Lead: ${selectedProject} - ${fullName} (+91${phone})`,
      _captcha: 'false'
    };

    // 1. Vault to LocalStorage immediately (Zero-Loss Guarantee)
    try {
      const existing = JSON.parse(localStorage.getItem('pscl_offline_lead_vault') || '[]');
      existing.push(leadPayload);
      localStorage.setItem('pscl_offline_lead_vault', JSON.stringify(existing));
    } catch (e) {}

    // 1b. Enhanced Conversions Persistence & Direct Google Ads Conversion Dispatch
    try {
      const leadInfo = {
        name: fullName,
        phone: `+91${phone}`,
        email: email || '',
        project: selectedProject,
        leadId: 'LEAD_' + Date.now()
      };
      sessionStorage.setItem('pscl_last_lead', JSON.stringify(leadInfo));
      localStorage.setItem('pscl_last_lead', JSON.stringify(leadInfo));
      if (typeof (window as any).gtag === 'function') {
        (window as any).gtag('event', 'conversion', {
          'send_to': 'AW-17430583486/2oseCKuOodYcEL6xxvdA',
          'transaction_id': leadInfo.leadId
        });
        (window as any).gtag('event', 'generate_lead', {
          'send_to': 'AW-17430583486/2oseCKuOodYcEL6xxvdA',
          'transaction_id': leadInfo.leadId,
          'value': 1.0,
          'currency': 'INR'
        });
      }
    } catch (e) {}

    try {
      // 2. Single Authoritative Edge API Dispatch (D1 storage + Cloudflare Email Sending)
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 8000);
      let res: Response;
      try {
        res = await fetch('/api/lead-capture', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'application/json'
          },
          body: JSON.stringify(leadPayload),
          signal: controller.signal
        });
      } finally {
        clearTimeout(timeoutId);
      }

      const data = await res.json().catch(() => ({}));
      if (!res.ok || !data.success) {
        throw new Error(data.error || 'Unable to submit enquiry right now.');
      }

      // Clear from offline vault only after confirmed server acceptance
      try {
        localStorage.removeItem('pscl_offline_lead_vault');
      } catch (e) {}

      setIsSuccess(true);
      setTimeout(() => {
        window.location.href = '/thank-you.html';
      }, 600);
    } catch (err: any) {
      console.error('Lead submission failed:', err);
      setSubmitError(
        err?.message || 'Network issue while sending your enquiry. Your details are saved locally — please retry or message us on WhatsApp.'
      );
    } finally {
      setIsSubmitting(false);
    }
  };

  if (!isOpen) return null;

  return (
    <div
      style={{
        position: 'fixed',
        inset: 0,
        zIndex: 999999,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '1rem',
        boxSizing: 'border-box'
      }}
    >
      {/* Backdrop */}
      <div
        onClick={closeModal}
        style={{
          position: 'absolute',
          inset: 0,
          background: 'rgba(0, 0, 0, 0.88)',
          backdropFilter: 'blur(16px)',
          WebkitBackdropFilter: 'blur(16px)'
        }}
      />

      {/* Modal Container */}
      <div
        style={{
          position: 'relative',
          background: 'linear-gradient(170deg, #16161c 0%, #0d0d10 100%)',
          width: '100%',
          maxWidth: '480px',
          margin: '0 auto',
          borderRadius: '20px',
          overflow: 'hidden',
          boxShadow: '0 25px 60px rgba(0,0,0,0.95), 0 0 40px rgba(212,175,55,0.25)',
          border: '1.5px solid rgba(212, 175, 55, 0.45)',
          boxSizing: 'border-box',
          maxHeight: '88vh',
          display: 'flex',
          flexDirection: 'column'
        }}
      >
        {/* Top Gold Shimmer Bar */}
        <div style={{ height: '3px', background: 'linear-gradient(90deg, #6B0D0D, #D4AF37, #6B0D0D)', flexShrink: 0 }} />

        {/* Close Button */}
        <button
          onClick={closeModal}
          aria-label="Close enquiry modal window"
          type="button"
          style={{
            position: 'absolute',
            top: '10px',
            right: '12px',
            background: 'rgba(255, 255, 255, 0.1)',
            border: '1px solid rgba(255, 255, 255, 0.25)',
            color: '#ffffff',
            width: '28px',
            height: '28px',
            borderRadius: '50%',
            fontSize: '0.85rem',
            cursor: 'pointer',
            zIndex: 10,
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            transition: 'all 0.2s ease'
          }}
        >
          ✕
        </button>

        <div style={{ padding: '1.2rem 1.4rem 1.1rem', overflowY: 'auto', boxSizing: 'border-box' }}>
          {/* Header */}
          <div style={{ textAlign: 'center', marginBottom: '0.8rem' }}>
            <span
              style={{
                display: 'inline-block',
                background: 'rgba(212, 175, 55, 0.15)',
                border: '1px solid rgba(212, 175, 55, 0.4)',
                color: '#D4AF37',
                fontWeight: 800,
                fontSize: '0.62rem',
                letterSpacing: '0.1em',
                textTransform: 'uppercase',
                padding: '0.15rem 0.7rem',
                borderRadius: '50px',
                marginBottom: '0.35rem'
              }}
            >
              ✦ OFFICIAL SALES DESK
            </span>
            <h3 style={{ fontFamily: "'Playfair Display', serif", fontSize: '1.3rem', color: '#ffffff', margin: '0 0 0.15rem', lineHeight: 1.2, fontWeight: 700 }}>
              Get Instant <span style={{ color: '#D4AF37' }}>Price & Brochure</span>
            </h3>
            <p style={{ color: 'rgba(255, 255, 255, 0.7)', fontSize: '0.74rem', lineHeight: 1.3, margin: 0 }}>
              Direct developer pricing, master blueprints & site visit guidance.
            </p>
          </div>

          {isSuccess ? (
            <div style={{ textAlign: 'center', padding: '2rem 1rem' }}>
              <div style={{ fontSize: '2.5rem', marginBottom: '0.5rem' }}>✅</div>
              <h4 style={{ color: '#D4AF37', fontSize: '1.2rem', margin: '0 0 0.5rem' }}>Request Received!</h4>
              <p style={{ color: '#fff', fontSize: '0.85rem', margin: 0 }}>Redirecting to your VIP brochure package...</p>
            </div>
          ) : (
            <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '0.6rem' }}>
              {/* Project Select */}
              <div>
                <label htmlFor="modal-project-interest" style={{ display: 'block', color: 'rgba(255,255,255,0.85)', fontSize: '0.66rem', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.04em', marginBottom: '0.2rem' }}>
                  Project Interest
                </label>
                <div style={{ position: 'relative' }}>
                  <select
                    id="modal-project-interest"
                    aria-label="Project Interest"
                    value={selectedProject}
                    onChange={(e) => setSelectedProject(e.target.value)}
                    required
                    style={{
                      width: '100%',
                      background: '#1c1c22',
                      color: '#ffffff',
                      border: '1.5px solid rgba(212, 175, 55, 0.35)',
                      borderRadius: '8px',
                      padding: '0.5rem 0.75rem',
                      fontSize: '0.78rem',
                      outline: 'none',
                      appearance: 'none',
                      WebkitAppearance: 'none',
                      cursor: 'pointer',
                      boxSizing: 'border-box'
                    }}
                  >
                    <option value="all">🌟 All Paranjape Forest Trails Projects</option>
                    <option value="misty-greens">🌳 Misty Greens (NA Plots from ₹1.23 Cr*)</option>
                    <option value="the-rivolo">🏡 The Rivolo (4 & 5 BHK Villas from ₹3.89 Cr*)</option>
                    <option value="the-cove">🏰 The Cove (4 BHK Duet Villas from ₹2.85 Cr*)</option>
                    <option value="athashri-senior-living">👴 Athashri (2 BHK Senior Living from ₹83 L*)</option>
                    <option value="everglades">🏢 Everglades (1 & 2 BHK PRO Homes from ₹48.50 L*)</option>
                    <option value="the-canopy">🌅 The Canopy (2 & 3 BHK Flats from ₹89 L*)</option>
                    <option value="the-highgardens">🌿 The Highgardens (Terrace Homes from ₹89 L*)</option>
                    <option value="verandah">🏡 Verandah (Duplex Homes from ₹93 L*)</option>
                    <option value="orchard-residences">🍃 Orchard Residences (Hillside Homes from ₹83 L*)</option>
                    <option value="swaniketan">🤝 Swaniketan (Assisted Living from ₹79 L*)</option>
                  </select>
                  <div style={{ position: 'absolute', right: '10px', top: '50%', transform: 'translateY(-50%)', pointerEvents: 'none', color: '#D4AF37', fontSize: '0.65rem' }}>
                    ▼
                  </div>
                </div>
              </div>

              {/* Full Name */}
              <div>
                <label htmlFor="modal-full-name" style={{ display: 'block', color: 'rgba(255,255,255,0.85)', fontSize: '0.66rem', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.04em', marginBottom: '0.2rem' }}>
                  Full Name *
                </label>
                <input
                  id="modal-full-name"
                  aria-label="Full Name"
                  type="text"
                  value={fullName}
                  onChange={(e) => setFullName(e.target.value)}
                  placeholder="e.g. Rahul Sharma"
                  required
                  style={{
                    width: '100%',
                    background: '#1c1c22',
                    color: '#ffffff',
                    border: '1.5px solid rgba(255, 255, 255, 0.18)',
                    borderRadius: '8px',
                    padding: '0.5rem 0.75rem',
                    fontSize: '0.78rem',
                    outline: 'none',
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* Mobile Phone */}
              <div>
                <label htmlFor="modal-mobile-phone" style={{ display: 'block', color: 'rgba(255,255,255,0.85)', fontSize: '0.66rem', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.04em', marginBottom: '0.2rem' }}>
                  Mobile Phone Number *
                </label>
                <div style={{ display: 'flex', gap: '6px' }}>
                  <div
                    style={{
                      padding: '0.5rem 0.65rem',
                      background: '#1c1c22',
                      border: '1.5px solid rgba(212, 175, 55, 0.35)',
                      borderRadius: '8px',
                      color: '#D4AF37',
                      fontWeight: 800,
                      fontSize: '0.75rem',
                      display: 'flex',
                      alignItems: 'center',
                      gap: '4px',
                      whiteSpace: 'nowrap'
                    }}
                  >
                    <span>🇮🇳</span> +91
                  </div>
                  <input
                    id="modal-mobile-phone"
                    aria-label="10-digit mobile phone number"
                    type="tel"
                    value={phone}
                    onChange={(e) => setPhone(e.target.value.replace(/\D/g, ''))}
                    placeholder="10-digit mobile number"
                    pattern="[0-9]{10}"
                    maxLength={10}
                    required
                    style={{
                      flex: 1,
                      width: '100%',
                      background: '#1c1c22',
                      color: '#ffffff',
                      border: '1.5px solid rgba(255, 255, 255, 0.18)',
                      borderRadius: '8px',
                      padding: '0.5rem 0.75rem',
                      fontSize: '0.78rem',
                      outline: 'none',
                      boxSizing: 'border-box'
                    }}
                  />
                </div>
              </div>

              {/* Email Address */}
              <div>
                <label htmlFor="modal-email-address" style={{ display: 'block', color: 'rgba(255,255,255,0.85)', fontSize: '0.66rem', fontWeight: 700, textTransform: 'uppercase', letterSpacing: '0.04em', marginBottom: '0.2rem' }}>
                  Email Address (For Instant PDF Brochure)
                </label>
                <input
                  id="modal-email-address"
                  aria-label="Email Address"
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="Enter your email address"
                  style={{
                    width: '100%',
                    background: '#1c1c22',
                    color: '#ffffff',
                    border: '1.5px solid rgba(255, 255, 255, 0.18)',
                    borderRadius: '8px',
                    padding: '0.5rem 0.75rem',
                    fontSize: '0.78rem',
                    outline: 'none',
                    boxSizing: 'border-box'
                  }}
                />
              </div>

              {/* WhatsApp Opt-in */}
              <div
                style={{
                  display: 'flex',
                  alignItems: 'flex-start',
                  gap: '8px',
                  background: 'rgba(37, 211, 102, 0.08)',
                  padding: '0.4rem 0.65rem',
                  borderRadius: '8px',
                  border: '1px solid rgba(37, 211, 102, 0.25)'
                }}
              >
                <input
                  type="checkbox"
                  id="wa-modal-optin"
                  checked={whatsappOptin}
                  onChange={(e) => setWhatsappOptin(e.target.checked)}
                  style={{ width: '15px', height: '15px', accentColor: '#25D366', cursor: 'pointer', flexShrink: 0, marginTop: '2px' }}
                />
                <label htmlFor="wa-modal-optin" style={{ color: 'rgba(255,255,255,0.9)', fontSize: '0.68rem', cursor: 'pointer', lineHeight: 1.3 }}>
                  Send brochure, pricing sheet & floor plans on WhatsApp
                </label>
              </div>

              {submitError && (
                <div
                  role="alert"
                  style={{
                    background: 'rgba(220, 38, 38, 0.14)',
                    border: '1px solid rgba(248, 113, 113, 0.45)',
                    color: '#fecaca',
                    borderRadius: '8px',
                    padding: '0.5rem 0.65rem',
                    fontSize: '0.72rem',
                    lineHeight: 1.35
                  }}
                >
                  {submitError}{' '}
                  <a
                    href={`https://wa.me/917744009295?text=${encodeURIComponent(`Hi, I am interested in ${selectedProject}. Name: ${fullName}, Phone: +91${phone}`)}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    style={{ color: '#4ade80', fontWeight: 700, textDecoration: 'underline' }}
                  >
                    WhatsApp Us →
                  </a>
                </div>
              )}

              {/* Submit Button */}
              <button
                type="submit"
                disabled={isSubmitting}
                style={{
                  width: '100%',
                  background: 'linear-gradient(135deg, #6B0D0D 0%, #8B1A1A 50%, #D4AF37 100%)',
                  color: '#ffffff',
                  border: '1.5px solid #D4AF37',
                  padding: '0.75rem 1.2rem',
                  borderRadius: '10px',
                  fontWeight: 800,
                  fontSize: '0.78rem',
                  letterSpacing: '0.06em',
                  textTransform: 'uppercase',
                  cursor: isSubmitting ? 'not-allowed' : 'pointer',
                  boxShadow: '0 8px 20px rgba(107, 13, 13, 0.5)',
                  transition: 'all 0.2s',
                  marginTop: '0.1rem',
                  opacity: isSubmitting ? 0.7 : 1
                }}
              >
                {isSubmitting ? 'PROCESSING...' : 'GET INSTANT BROCHURE & PRICING →'}
              </button>

              {/* Trust Badges */}
              <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '8px', marginTop: '0.1rem', color: 'rgba(255,255,255,0.5)', fontSize: '0.63rem' }}>
                <span>🔒 100% Privacy</span>
                <span>•</span>
                <span>🏛️ Direct PSCL Advisory</span>
                <span>•</span>
                <span>📜 Zero Spam</span>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
};
