/* Keep contact-form validation usable in this offline snapshot. */
document.addEventListener("submit", function (event) {
  var form = event.target;
  if (!(form instanceof HTMLFormElement) || !form.closest(".w-form")) return;
  event.preventDefault();
  event.stopImmediatePropagation();
  if (!form.reportValidity()) return;
  var wrapper = form.closest(".w-form");
  var done = wrapper.querySelector(".w-form-done");
  var failed = wrapper.querySelector(".w-form-fail");
  if (failed) failed.style.display = "none";
  if (done) {
    done.textContent = "Local test complete. Your message was not sent.";
    done.style.display = "block";
    done.setAttribute("role", "status");
    done.setAttribute("tabindex", "-1");
    form.style.display = "none";
    done.focus();
  }
  window.__localFormResults = window.__localFormResults || [];
  window.__localFormResults.push({ form: form.id, time: new Date().toISOString() });
}, true);
