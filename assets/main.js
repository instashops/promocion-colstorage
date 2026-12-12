// Animación suave al hacer scroll. Sin JavaScript, todo el contenido se ve igual.
(function () {
  var root = document.documentElement;
  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  var items = document.querySelectorAll(".reveal");
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!("IntersectionObserver" in window) || reduce) return;

  root.classList.add("js-reveal");
  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
  );
  items.forEach(function (el) {
    observer.observe(el);
  });
})();
