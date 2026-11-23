// Menu
const menu = document.querySelector("#menu");
const openButton = document.querySelector(".open-menu");
const closeButton = document.querySelector(".close-menu");

function openMenu() {
  menu.classList.add("is-open");
  document.body.classList.add("menu-is-open");
  openButton.setAttribute("aria-expanded", "true");
  closeButton.focus();
}

function closeMenu() {
  menu.classList.remove("is-open");
  document.body.classList.remove("menu-is-open");
  openButton.setAttribute("aria-expanded", "false");
  openButton.focus();
}

openButton.addEventListener("click", openMenu);
closeButton.addEventListener("click", closeMenu);

// Close with Escape
document.addEventListener("keydown", function (event) {
  if (event.key === "Escape" && menu.classList.contains("is-open")) {
    closeMenu();
  }
});

// Disabled links do nothing
const disabledLinks = document.querySelectorAll('[aria-disabled="true"]');

for (const link of disabledLinks) {
  link.addEventListener("click", function (event) {
    event.preventDefault();
  });
}