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
document.addEventListener('DOMContentLoaded',()=>{
 const slides=[...document.querySelectorAll('.v5-hero-image img')];
 if(slides.length<2)return;
 const labels=['Bags','Bedding','Cookware'];let index=0;
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');let paused=reduced.matches;
 const pause=document.querySelector('[data-hero-pause]');
 function show(n){index=(n+slides.length)%slides.length;slides.forEach((s,i)=>{s.classList.toggle('is-active',i===index);s.setAttribute('aria-hidden',String(i!==index))});document.querySelector('[data-hero-label]').textContent=labels[index];}
 function state(){pause.textContent=paused?'Play':'Pause';pause.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');}
 document.querySelector('[data-hero-next]').addEventListener('click',()=>{paused=true;show(index+1);state()});
 document.querySelector('[data-hero-prev]').addEventListener('click',()=>{paused=true;show(index-1);state()});
 pause.addEventListener('click',()=>{paused=!paused;state()});
 setInterval(()=>{if(!paused&&!document.hidden)show(index+1)},6000);
 reduced.addEventListener('change',e=>{if(e.matches){paused=true;state()}});show(0);state();
});
