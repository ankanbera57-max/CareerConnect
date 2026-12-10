
// CareerConnect - Frontend Scripts

document.addEventListener("DOMContentLoaded", () => {

  // SEARCH FORM ANIMATION
  const searchForms = document.querySelectorAll(".search-form");

  searchForms.forEach((form) => {
    form.addEventListener("submit", () => {
      const button = form.querySelector("button");

      if (button) {
        button.textContent = "Searching...";
      }
    });
  });


  // 3D JOB CARD TILT EFFECT
  const cards = document.querySelectorAll(".tilt-card");

  const reduceMotion = window.matchMedia(
    "(prefers-reduced-motion: reduce)"
  ).matches;

  if (reduceMotion) return;

  cards.forEach((card) => {

    card.addEventListener("pointermove", (event) => {

      const rect = card.getBoundingClientRect();

      const mouseX = event.clientX - rect.left;
      const mouseY = event.clientY - rect.top;

      const centerX = rect.width / 2;
      const centerY = rect.height / 2;

      const rotateY = ((mouseX - centerX) / centerX) * 9;
      const rotateX = ((centerY - mouseY) / centerY) * 9;

      const glowX = (mouseX / rect.width) * 100;
      const glowY = (mouseY / rect.height) * 100;

      card.style.setProperty("--rx", `${rotateX}deg`);
      card.style.setProperty("--ry", `${rotateY}deg`);

      card.style.setProperty("--mx", `${glowX}%`);
      card.style.setProperty("--my", `${glowY}%`);

    });


    // RESET CARD POSITION
    card.addEventListener("pointerleave", () => {

      card.style.setProperty("--rx", "0deg");
      card.style.setProperty("--ry", "0deg");

      card.style.setProperty("--mx", "50%");
      card.style.setProperty("--my", "50%");

    });

  });

});
