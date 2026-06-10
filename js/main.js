/* ============================================================
   SIGN STAR – Main JavaScript
============================================================ */

(function () {
  'use strict';

  /* ── Sticky Header ──────────────────────────────────────── */
  const header = document.getElementById('header');
  const onScroll = () => {
    header.classList.toggle('scrolled', window.scrollY > 60);
    document.getElementById('back-to-top').classList.toggle('visible', window.scrollY > 400);
  };
  window.addEventListener('scroll', onScroll, { passive: true });

  /* ── Active Nav Link ────────────────────────────────────── */
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav__link');
  const activeObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        navLinks.forEach(l => l.classList.remove('active'));
        const active = document.querySelector(`.nav__link[href="#${entry.target.id}"]`);
        if (active) active.classList.add('active');
      }
    });
  }, { rootMargin: '-40% 0px -55% 0px' });
  sections.forEach(s => activeObserver.observe(s));

  /* ── Mobile Menu ────────────────────────────────────────── */
  const toggle = document.getElementById('nav-toggle');
  const menu   = document.getElementById('nav-menu');
  toggle.addEventListener('click', () => {
    const isOpen = menu.classList.toggle('open');
    toggle.classList.toggle('open', isOpen);
    document.body.style.overflow = isOpen ? 'hidden' : '';
  });
  document.querySelectorAll('.nav__link').forEach(link => {
    link.addEventListener('click', () => {
      menu.classList.remove('open');
      toggle.classList.remove('open');
      document.body.style.overflow = '';
    });
  });
  document.addEventListener('click', (e) => {
    if (!header.contains(e.target)) {
      menu.classList.remove('open');
      toggle.classList.remove('open');
      document.body.style.overflow = '';
    }
  });

  /* ── Scroll Animations (AOS-lite) ──────────────────────── */
  const aosObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('aos-animate');
        aosObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });
  document.querySelectorAll('[data-aos]').forEach(el => aosObserver.observe(el));

  /* ── Animated Counters ──────────────────────────────────── */
  const counterEls = document.querySelectorAll('[data-count]');
  let countersStarted = false;
  const startCounters = () => {
    if (countersStarted) return;
    const statsSection = document.querySelector('.stats');
    if (!statsSection) return;
    const rect = statsSection.getBoundingClientRect();
    if (rect.top < window.innerHeight * 0.85) {
      countersStarted = true;
      counterEls.forEach(el => {
        const target = parseInt(el.dataset.count, 10);
        const duration = 1800;
        const step = 16;
        const increment = target / (duration / step);
        let current = 0;
        const timer = setInterval(() => {
          current += increment;
          if (current >= target) { current = target; clearInterval(timer); }
          el.textContent = Math.floor(current);
        }, step);
      });
    }
  };
  window.addEventListener('scroll', startCounters, { passive: true });
  startCounters();

  /* ── Portfolio Filter ───────────────────────────────────── */
  const filterBtns  = document.querySelectorAll('.filter-btn');
  const portfolioItems = document.querySelectorAll('.portfolio-item');

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('filter-btn--active'));
      btn.classList.add('filter-btn--active');
      const filter = btn.dataset.filter;
      portfolioItems.forEach(item => {
        const match = filter === 'all' || item.dataset.category === filter;
        item.style.opacity = '0';
        item.style.transform = 'scale(0.95)';
        setTimeout(() => {
          item.classList.toggle('hidden', !match);
          if (match) {
            requestAnimationFrame(() => {
              item.style.opacity = '1';
              item.style.transform = 'scale(1)';
              item.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
            });
          }
        }, 150);
      });
    });
  });

  /* ── Testimonial Slider ─────────────────────────────────── */
  const testimonials = document.querySelectorAll('.testimonial');
  const dots         = document.querySelectorAll('.dot');
  let current = 0;
  let autoplayTimer;

  const showTestimonial = (index) => {
    testimonials.forEach((t, i) => t.classList.toggle('testimonial--active', i === index));
    dots.forEach((d, i) => d.classList.toggle('dot--active', i === index));
    current = index;
  };

  const next = () => showTestimonial((current + 1) % testimonials.length);
  const prev = () => showTestimonial((current - 1 + testimonials.length) % testimonials.length);

  const startAutoplay = () => { autoplayTimer = setInterval(next, 5000); };
  const stopAutoplay  = () => clearInterval(autoplayTimer);

  document.getElementById('next-testimonial').addEventListener('click', () => { stopAutoplay(); next(); startAutoplay(); });
  document.getElementById('prev-testimonial').addEventListener('click', () => { stopAutoplay(); prev(); startAutoplay(); });
  dots.forEach((dot, i) => dot.addEventListener('click', () => { stopAutoplay(); showTestimonial(i); startAutoplay(); }));
  startAutoplay();

  /* ── Contact Form ───────────────────────────────────────── */
  const form       = document.getElementById('contact-form');
  const submitBtn  = document.getElementById('submit-btn');
  const successMsg = document.getElementById('form-success');

  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll('[required]').forEach(field => {
        field.classList.remove('error');
        if (!field.value.trim()) {
          field.classList.add('error');
          valid = false;
        }
      });
      const emailField = form.querySelector('#email');
      if (emailField && emailField.value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailField.value)) {
        emailField.classList.add('error');
        valid = false;
      }
      if (!valid) return;

      submitBtn.disabled = true;
      submitBtn.querySelector('.btn-text').hidden = true;
      submitBtn.querySelector('.btn-loader').hidden = false;

      await new Promise(r => setTimeout(r, 1500));

      form.reset();
      submitBtn.disabled = false;
      submitBtn.querySelector('.btn-text').hidden = false;
      submitBtn.querySelector('.btn-loader').hidden = true;
      successMsg.hidden = false;
      setTimeout(() => { successMsg.hidden = true; }, 6000);
    });

    form.querySelectorAll('input, select, textarea').forEach(field => {
      field.addEventListener('input', () => field.classList.remove('error'));
    });
  }

  /* ── Smooth Scroll ──────────────────────────────────────── */
  document.querySelectorAll('a[href^="#"]').forEach(link => {
    link.addEventListener('click', (e) => {
      const target = document.querySelector(link.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  /* ── Particle Background (Hero) ────────────────────────── */
  const canvas = document.createElement('canvas');
  const particleContainer = document.getElementById('particles');
  if (particleContainer) {
    canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;opacity:0.35;pointer-events:none;';
    particleContainer.appendChild(canvas);
    const ctx = canvas.getContext('2d');
    let particles = [];
    const resize = () => {
      canvas.width  = particleContainer.offsetWidth;
      canvas.height = particleContainer.offsetHeight;
    };
    resize();
    window.addEventListener('resize', resize, { passive: true });

    class Particle {
      constructor() { this.reset(); }
      reset() {
        this.x = Math.random() * canvas.width;
        this.y = Math.random() * canvas.height;
        this.size = Math.random() * 2 + 0.5;
        this.speedX = (Math.random() - 0.5) * 0.4;
        this.speedY = -Math.random() * 0.6 - 0.2;
        this.opacity = Math.random() * 0.4 + 0.1;
      }
      update() {
        this.x += this.speedX;
        this.y += this.speedY;
        if (this.y < -10) this.reset();
      }
      draw() {
        ctx.save();
        ctx.globalAlpha = this.opacity;
        ctx.fillStyle = '#F59E0B';
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        ctx.fill();
        ctx.restore();
      }
    }

    for (let i = 0; i < 60; i++) particles.push(new Particle());

    const animate = () => {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      particles.forEach(p => { p.update(); p.draw(); });
      requestAnimationFrame(animate);
    };
    animate();
  }

})();
