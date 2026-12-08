document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.menu-toggle');
  const mobile = document.querySelector('#mobile-nav');
  if (toggle && mobile) {
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      mobile.hidden = !open;
    });
    mobile.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      mobile.hidden = true;
      toggle.setAttribute('aria-expanded', 'false');
      toggle.setAttribute('aria-label', 'Open menu');
    }));
  }
  const params = new URLSearchParams(window.location.search);
  const interest = params.get('interest');
  const select = document.querySelector('select[name="interest"]');
  if (interest && select) {
    let option = [...select.options].find(item => item.value === interest);
    if (!option) {
      option = new Option(interest, interest);
      select.add(option);
    }
    select.value = interest;
  }
  const form = document.querySelector('#contact-form');
  if (form) form.addEventListener('submit', event => {
    event.preventDefault();
    const data = new FormData(form);
    const subject = `Essell Global project inquiry — ${data.get('interest') || 'General'}`;
    const body = `Name: ${data.get('name')}\nCompany: ${data.get('company')}\nEmail: ${data.get('email')}\nInterest: ${data.get('interest')}\n\nProject details:\n${data.get('message')}`;
    document.querySelector('#form-status').textContent = 'Your email app will open with a prepared message. Please send it there.';
    window.location.href = `mailto:info@essellglobal.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  });
});
document.addEventListener('DOMContentLoaded',()=>{const slides=[...document.querySelectorAll('.v5-hero-image img')],dots=[...document.querySelectorAll('[data-hero-dot]')];if(slides.length<2||dots.length!==slides.length)return;const content=[["Custom product development","Your one-stop partner for all your custom product needs.","Custom development, private label, global sourcing and brand programs — built around your audience.","Explore products","/products/"],["Continuity programs","Products people love. Programs that build loyalty.","Coordinated collections for retail, gifting, incentives and repeat engagement.","Explore continuity programs","/services/#continuity"],["Licensed and exclusive brands","Recognized brands. Exceptional products.","Explore distinctive brand-led collections across everyday categories.","Explore brands","/license-exclusive-brands/"],["Global sourcing","Global sourcing. Seamless execution.","From product development and production coordination to warehousing and delivery planning.","Explore our services","/services/"]];const reduced=matchMedia('(prefers-reduced-motion: reduce)'),pause=document.querySelector('[data-hero-pause]');let index=0,paused=reduced.matches;function show(n){index=(n+slides.length)%slides.length;slides.forEach((s,i)=>{s.classList.toggle('is-active',i===index);s.setAttribute('aria-hidden',String(i!==index))});dots.forEach((d,i)=>d.setAttribute('aria-pressed',String(i===index)));const [k,t,p,l,u]=content[index];document.querySelector('[data-hero-kicker]').textContent=k;document.querySelector('[data-hero-title]').textContent=t;document.querySelector('[data-hero-description]').textContent=p;const link=document.querySelector('[data-hero-link]');link.textContent=l;link.href=u;}function state(){pause.textContent=paused?'Play':'Pause';pause.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow')}dots.forEach((d,i)=>d.addEventListener('click',()=>{paused=true;show(i);state()}));pause.addEventListener('click',()=>{paused=!paused;state()});setInterval(()=>{if(!paused&&!document.hidden&&!document.querySelector('.v5-hero').matches(':focus-within'))show(index+1)},6500);reduced.addEventListener('change',e=>{if(e.matches){paused=true;state()}});show(0);state()});
