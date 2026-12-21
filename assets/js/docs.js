/* Sonar docs: theme toggle, mobile nav, accessible lightbox, docs search, copy. */
(function () {
  "use strict";
  var root = document.documentElement;
  var themeButton = document.querySelector("[data-theme-toggle]");
  function applyTheme(theme) {
    root.setAttribute("data-theme", theme);
    try { localStorage.setItem("sonar-docs-theme", theme); } catch (error) {}
    if (themeButton) themeButton.innerHTML = theme === "dark" ? '<i class="bi bi-sun"></i>' : '<i class="bi bi-moon-stars"></i>';
  }
  var stored = null;
  try { stored = localStorage.getItem("sonar-docs-theme"); } catch (error) {}
  applyTheme(stored || (window.matchMedia && matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
  if (themeButton) themeButton.addEventListener("click", function () {
    applyTheme(root.getAttribute("data-theme") === "dark" ? "light" : "dark");
  });

  var navToggle = document.querySelector("[data-nav-toggle]");
  var nav = document.querySelector(".docs-nav");
  if (navToggle && nav) navToggle.addEventListener("click", function () {
    var open = nav.classList.toggle("is-open");
    navToggle.setAttribute("aria-expanded", open ? "true" : "false");
  });

  /* Lightbox: collects every [data-lightbox] in the document, supports
     keyboard arrows/escape, close button and backdrop clicks. */
  var triggers = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
  var dialog = document.getElementById("lightbox");
  if (dialog && triggers.length) {
    var image = dialog.querySelector("[data-lightbox-image]");
    var caption = dialog.querySelector("[data-lightbox-caption]");
    var counter = dialog.querySelector("[data-lightbox-counter]");
    var current = 0;
    function show(index) {
      current = (index + triggers.length) % triggers.length;
      var trigger = triggers[current];
      image.src = trigger.getAttribute("data-lightbox");
      image.alt = trigger.getAttribute("data-caption") || "Screenshot";
      caption.textContent = trigger.getAttribute("data-caption") || "";
      counter.textContent = (current + 1) + " / " + triggers.length;
    }
    triggers.forEach(function (trigger, index) {
      trigger.addEventListener("click", function (event) {
        event.preventDefault();
        show(index);
        if (typeof dialog.showModal === "function") dialog.showModal(); else dialog.setAttribute("open", "");
      });
    });
    dialog.querySelector("[data-lightbox-prev]").addEventListener("click", function () { show(current - 1); });
    dialog.querySelector("[data-lightbox-next]").addEventListener("click", function () { show(current + 1); });
    dialog.querySelector("[data-lightbox-close]").addEventListener("click", function () { dialog.close ? dialog.close() : dialog.removeAttribute("open"); });
    dialog.addEventListener("keydown", function (event) {
      if (event.key === "ArrowLeft") { event.preventDefault(); show(current - 1); }
      if (event.key === "ArrowRight") { event.preventDefault(); show(current + 1); }
    });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close ? dialog.close() : dialog.removeAttribute("open");
    });
  }

  /* Docs search filters sections by their visible text. */
  var search = document.querySelector("[data-doc-search]");
  if (search) {
    var sections = Array.prototype.slice.call(document.querySelectorAll("[data-doc-section]"));
    var empty = document.querySelector("[data-doc-empty]");
    search.addEventListener("input", function () {
      var query = search.value.trim().toLowerCase();
      var visible = 0;
      sections.forEach(function (section) {
        var match = !query || section.textContent.toLowerCase().indexOf(query) !== -1;
        section.style.display = match ? "" : "none";
        if (match) visible += 1;
      });
      if (empty) empty.style.display = visible ? "none" : "block";
    });
  }


  /* Close the mobile nav after navigating. */
  if (nav) nav.querySelectorAll("a").forEach(function (link) {
    link.addEventListener("click", function () {
      nav.classList.remove("is-open");
      if (navToggle) navToggle.setAttribute("aria-expanded", "false");
    });
  });

  /* Highlight the current guide section in the docs sidebar. */
  var sideLinks = Array.prototype.slice.call(document.querySelectorAll(".docs-sidebar a[href^='#']"));
  if (sideLinks.length && "IntersectionObserver" in window) {
    var byId = {};
    sideLinks.forEach(function (link) { byId[link.getAttribute("href").slice(1)] = link; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        sideLinks.forEach(function (link) { link.classList.remove("is-current"); });
        var active = byId[entry.target.id];
        if (active) active.classList.add("is-current");
      });
    }, { rootMargin: "-96px 0px -70% 0px", threshold: 0 });
    Object.keys(byId).forEach(function (id) {
      var section = document.getElementById(id);
      if (section) spy.observe(section);
    });
  }

  /* Press / to jump to the guide search from anywhere on the docs page. */
  var searchInput = document.querySelector("[data-doc-search]");
  if (searchInput) {
    document.addEventListener("keydown", function (event) {
      if (event.key !== "/" || event.metaKey || event.ctrlKey || event.altKey) return;
      var tag = (document.activeElement && document.activeElement.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select") return;
      event.preventDefault();
      searchInput.focus();
    });
  }

  /* Copy buttons for code blocks. */
  document.querySelectorAll(".code-block").forEach(function (block) {
    var button = document.createElement("button");
    button.type = "button";
    button.className = "copy-code";
    button.textContent = "Copy";
    button.addEventListener("click", function () {
      var text = block.querySelector("pre") ? block.querySelector("pre").innerText : block.innerText;
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(function () {
        button.textContent = "Copied";
        setTimeout(function () { button.textContent = "Copy"; }, 1600);
      });
    });
    block.appendChild(button);
  });
})();