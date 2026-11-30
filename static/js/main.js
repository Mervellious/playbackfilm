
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


// Hero (only on the Home page)
const frame = document.querySelector(".hero-frame");

if (frame) {
  const video = frame.querySelector(".hero-video");
  const heroButton = frame.querySelector(".hero-button");
  const timecode = frame.querySelector(".hero-timecode");
  const replayButton = frame.querySelector(".replay-button");

  function goLive() {
    frame.dataset.state = "live";
    video.play().catch(function () {});
  }

  function goStandby() {
    frame.dataset.state = "stby";
    video.pause();
  }

  // Click or tap to play / pause
  heroButton.addEventListener("click", function () {
    if (frame.dataset.state === "live") {
      goStandby();
    } else {
      goLive();
    }
  });

  // Timecode HH:MM:SS:FF at 24 fps
  function pad(number) {
    return String(number).padStart(2, "0");
  }

  video.addEventListener("timeupdate", function () {
    const time = video.currentTime;
    const hours = Math.floor(time / 3600);
    const minutes = Math.floor((time % 3600) / 60);
    const seconds = Math.floor(time % 60);
    const frames = Math.floor((time % 1) * 24);
    timecode.textContent = pad(hours) + ":" + pad(minutes) + ":" + pad(seconds) + ":" + pad(frames);
  });

  // End of the clip
  video.addEventListener("ended", function () {
    frame.dataset.state = "end";
  });

  // Replay
  replayButton.addEventListener("click", function () {
    video.currentTime = 0;
    frame.dataset.state = "stby";
  });
}


// Trailer: show the video when the play button is clicked
const trailerButton = document.querySelector(".trailer-play[data-src]");

if (trailerButton) {
  trailerButton.addEventListener("click", function () {
    const iframe = document.createElement("iframe");
    iframe.src = trailerButton.dataset.src;
    iframe.title = "Playback trailer";
    iframe.allow = "autoplay; fullscreen";
    iframe.className = "trailer-iframe";
    document.querySelector(".trailer").replaceChildren(iframe);
  });
}