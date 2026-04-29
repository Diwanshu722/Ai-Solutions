// Business AI Solutions — Main JavaScript

document.addEventListener('DOMContentLoaded', () => {
  initNav();
  initChatbot();
  initCounters();
  initAnimations();
});

// ── Navigation ──────────────────────────────────────────────────────────────
function initNav() {
  const nav = document.querySelector('.nav');
  const hamburger = document.querySelector('.hamburger');
  const navLinks = document.querySelector('.nav-links');

  // Scroll effect
  const onScroll = () => {
    if (nav && !nav.classList.contains('solid')) {
      nav.classList.toggle('scrolled', window.scrollY > 50);
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu
  if (hamburger && navLinks) {
    hamburger.addEventListener('click', () => {
      navLinks.classList.toggle('mobile-open');
      const open = navLinks.classList.contains('mobile-open');
      document.body.style.overflow = open ? 'hidden' : '';
      hamburger.setAttribute('aria-expanded', open);
    });
    navLinks.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => {
        navLinks.classList.remove('mobile-open');
        document.body.style.overflow = '';
      });
    });
  }

  // Active link
  const currentPath = window.location.pathname;
  document.querySelectorAll('.nav-links a').forEach(link => {
    if (link.getAttribute('href') === currentPath) link.classList.add('active');
  });
}

// ── Chatbot ──────────────────────────────────────────────────────────────────
function initChatbot() {
  const toggle = document.getElementById('chatbot-toggle');
  const panel = document.getElementById('chatbot-panel');
  const closeBtn = document.getElementById('chatbot-close');
  const input = document.getElementById('chat-input');
  const sendBtn = document.getElementById('chat-send');
  const messages = document.getElementById('chat-messages');
  const badge = document.querySelector('.chat-badge');

  if (!toggle || !panel) return;

  let sessionId = 'sess_' + Math.random().toString(36).substr(2, 9);
  let isOpen = false;

  toggle.addEventListener('click', () => {
    isOpen = !isOpen;
    panel.classList.toggle('open', isOpen);
    if (badge) badge.style.display = isOpen ? 'none' : 'block';
    if (isOpen && input) setTimeout(() => input.focus(), 300);
  });

  if (closeBtn) closeBtn.addEventListener('click', () => {
    isOpen = false;
    panel.classList.remove('open');
    if (badge) badge.style.display = 'block';
  });

  function appendMessage(text, role) {
    const div = document.createElement('div');
    div.className = `chat-msg ${role}`;
    const bubble = document.createElement('div');
    bubble.className = 'msg-bubble';
    // Convert **bold** markdown
    bubble.innerHTML = text.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>').replace(/\n/g, '<br>');
    div.appendChild(bubble);
    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
    return div;
  }

  function showTyping() {
    const div = document.createElement('div');
    div.className = 'chat-msg bot';
    div.id = 'typing-indicator';
    div.innerHTML = '<div class="chat-typing"><span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span></div>';
    messages.appendChild(div);
    messages.scrollTop = messages.scrollHeight;
  }

  function removeTyping() {
    const t = document.getElementById('typing-indicator');
    if (t) t.remove();
  }

  async function sendMessage() {
    const text = input ? input.value.trim() : '';
    if (!text) return;
    input.value = '';
    appendMessage(text, 'user');
    showTyping();
    sendBtn.disabled = true;

    try {
      const res = await fetch('/api/chatbot/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-CSRFToken': getCsrf() },
        body: JSON.stringify({ message: text, session_id: sessionId })
      });
      const data = await res.json();
      removeTyping();
      appendMessage(data.reply || 'Sorry, I could not process that.', 'bot');
    } catch {
      removeTyping();
      appendMessage('Connection error. Please try again.', 'bot');
    } finally {
      sendBtn.disabled = false;
      if (input) input.focus();
    }
  }

  if (sendBtn) sendBtn.addEventListener('click', sendMessage);
  if (input) {
    input.addEventListener('keydown', e => {
      if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); sendMessage(); }
    });
  }
}

// ── Animated Counters ─────────────────────────────────────────────────────────
function initCounters() {
  const counters = document.querySelectorAll('.stat-number[data-target]');
  if (!counters.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const el = entry.target;
        const target = parseInt(el.dataset.target);
        const suffix = el.dataset.suffix || '';
        let current = 0;
        const step = Math.ceil(target / 60);
        const timer = setInterval(() => {
          current = Math.min(current + step, target);
          el.textContent = current + suffix;
          if (current >= target) clearInterval(timer);
        }, 20);
        observer.unobserve(el);
      }
    });
  }, { threshold: 0.5 });

  counters.forEach(c => observer.observe(c));
}

// ── Scroll Animations ─────────────────────────────────────────────────────────
function initAnimations() {
  const els = document.querySelectorAll('.animate-in');
  if (!els.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry, i) => {
      if (entry.isIntersecting) {
        setTimeout(() => entry.target.classList.add('visible'), i * 80);
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1 });

  els.forEach(el => observer.observe(el));
}

// ── Helpers ──────────────────────────────────────────────────────────────────
function getCsrf() {
  const cookie = document.cookie.split(';').find(c => c.trim().startsWith('csrftoken='));
  return cookie ? cookie.split('=')[1].trim() : '';
}

// Confirmation dialogs for delete buttons
document.addEventListener('click', e => {
  const btn = e.target.closest('[data-confirm]');
  if (btn) {
    e.preventDefault();
    if (confirm(btn.dataset.confirm || 'Are you sure?')) {
      const form = btn.closest('form') || document.querySelector(btn.dataset.form);
      if (form) form.submit();
      else if (btn.href) window.location.href = btn.href;
    }
  }
});
