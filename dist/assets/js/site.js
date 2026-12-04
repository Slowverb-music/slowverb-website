(function () {
  var header = document.querySelector(".site-header");
  if (header) {
    var hero = header.classList.contains("site-header--overlay")
      ? document.querySelector(".hero")
      : null;
    var onScroll = function () {
      if (hero) {
        header.classList.toggle("is-solid", hero.getBoundingClientRect().bottom <= header.offsetHeight + 1);
      } else {
        header.classList.toggle("scrolled", window.scrollY > 10);
      }
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    var toggle = header.querySelector(".menu-toggle");
    if (toggle) {
      toggle.addEventListener("click", function () {
        var open = header.classList.toggle("open");
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
  }

  document.querySelectorAll("[data-quotes]").forEach(function (root) {
    var slides = root.querySelectorAll(".quote-slide");
    var index = 0;
    function show(i) {
      index = (i + slides.length) % slides.length;
      slides.forEach(function (slide, n) {
        slide.classList.toggle("is-active", n === index);
      });
    }
    root.querySelector("[data-prev]").addEventListener("click", function () { show(index - 1); });
    root.querySelector("[data-next]").addEventListener("click", function () { show(index + 1); });
    show(0);
  });

  document.querySelectorAll(".video-band video").forEach(function (video) {
    var show = function () { video.classList.add("is-ready"); };
    if (video.readyState >= 2) show();
    video.addEventListener("loadeddata", show);
  });

  document.querySelectorAll(".acc button").forEach(function (button) {
    button.addEventListener("click", function () {
      var item = button.closest(".acc");
      var open = item.classList.toggle("is-open");
      button.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  document.querySelectorAll("form.sv-form").forEach(function (form) {
    var started = form.querySelector("[data-started]");
    if (started) started.value = Date.now().toString();
    var email = form.querySelector("[data-email]");
    var confirm = form.querySelector("[data-email-confirm]");
    var error = form.querySelector("[data-email-error]");

    function checkEmails() {
      if (!email || !confirm || !error) return;
      var a = email.value.trim().toLowerCase();
      var b = confirm.value.trim().toLowerCase();
      if (!b) {
        error.textContent = "";
        confirm.classList.remove("sv-mismatch");
        return;
      }
      if (a && b && a !== b) {
        error.textContent = "Email addresses do not match yet.";
        confirm.classList.add("sv-mismatch");
      } else {
        error.textContent = "";
        confirm.classList.remove("sv-mismatch");
      }
    }
    if (email && confirm) {
      email.addEventListener("input", checkEmails);
      confirm.addEventListener("input", checkEmails);
      confirm.addEventListener("paste", function (event) {
        event.preventDefault();
        if (error) error.textContent = "Please type the email again to avoid mistakes.";
        confirm.classList.add("sv-mismatch");
      });
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var honeypot = form.querySelector("[data-honeypot]");
      if (honeypot && honeypot.value.trim() !== "") return;
      var start = Number((started && started.value) || 0);
      var seconds = start ? (Date.now() - start) / 1000 : 999;
      if (seconds < 3) {
        window.alert("Please take a moment and try again.");
        return;
      }
      if (email && confirm) {
        var a = email.value.trim().toLowerCase();
        var b = confirm.value.trim().toLowerCase();
        if (!a || !b || a !== b) {
          if (error) error.textContent = a && b ? "Email addresses do not match. Please check and try again." : "Please enter and confirm your email address.";
          confirm.classList.add("sv-mismatch");
          confirm.focus();
          return;
        }
      }
      var data = new FormData(form);
      if (confirm) data.delete(confirm.name);
      if (email) data.set(email.name, email.value.trim().toLowerCase());
      var referred = form.querySelector("[data-referred-email]");
      if (referred && referred.value.trim()) data.set(referred.name, referred.value.trim().toLowerCase());
      fetch(form.action, {
        method: "POST",
        body: data,
        headers: { Accept: "application/json" }
      }).then(function (res) {
        if (res.ok) window.location.href = form.getAttribute("data-redirect");
        else window.alert("Oops — something went wrong sending the form. Please try again.");
      }).catch(function () {
        window.alert("Network error — please try again.");
      });
    });
  });
})();
