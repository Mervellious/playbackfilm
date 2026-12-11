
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



// Stills gallery (only on the Press Kit page)
const gallery = document.querySelector(".gallery");

if (gallery) {
  const viewerImage = gallery.querySelector(".viewer-image");
  const thumbs = gallery.querySelectorAll(".thumb");
  const prevButton = gallery.querySelector(".prev-still");
  const nextButton = gallery.querySelector(".next-still");
  let current = 0;

  function showStill(index) {
    current = index;
    const thumb = thumbs[index];

    // Show the still in the big viewer
    viewerImage.src = thumb.dataset.src;
    viewerImage.alt = thumb.dataset.alt;

    // Move the blue frame to the active thumb
    for (const item of thumbs) {
      item.classList.remove("is-active");
      item.removeAttribute("aria-current");
    }
    thumb.classList.add("is-active");
    thumb.setAttribute("aria-current", "true");

    // Keep the active thumb visible in the strip
    thumb.scrollIntoView({ block: "nearest", inline: "nearest" });

    // No wrap-around: disable the arrows at the ends
    prevButton.disabled = index === 0;
    nextButton.disabled = index === thumbs.length - 1;
  }

  // Arrow buttons
  prevButton.addEventListener("click", function () {
    if (current > 0) {
      showStill(current - 1);
    }
  });

  nextButton.addEventListener("click", function () {
    if (current < thumbs.length - 1) {
      showStill(current + 1);
    }
  });

  // Click a thumb
  for (let i = 0; i < thumbs.length; i++) {
    thumbs[i].addEventListener("click", function () {
      showStill(i);
    });
  }

  // Left / right keys
  gallery.addEventListener("keydown", function (event) {
    if (event.key === "ArrowLeft" && current > 0) {
      showStill(current - 1);
    }
    if (event.key === "ArrowRight" && current < thumbs.length - 1) {
      showStill(current + 1);
    }
    
  });
}
  
  

// Press kit popup (only on the Press Kit page)
const presskitDialog = document.querySelector("#presskit-dialog");

if (presskitDialog) {
  const presskitOpen = document.querySelector("#presskit-open");
  const presskitClose = document.querySelector("#presskit-close");

  presskitOpen.addEventListener("click", function () {
    presskitDialog.showModal();
  });

  presskitClose.addEventListener("click", function () {
    presskitDialog.close();
  });
}
// Start the press kit download after the form is sent
const presskitFile = document.querySelector("#presskit-file");

if (presskitFile) {
  presskitFile.click();
}
// Thank-you popup after the form is sent
const thanksDialog = document.querySelector("#presskit-thanks");

if (thanksDialog) {
  thanksDialog.showModal();

  document.querySelector("#presskit-thanks-close").addEventListener("click", function () {
    thanksDialog.close();
  });
}
// Trailer: hide the button and play the video
const trailerStart = document.querySelector(".trailer-start");

if (trailerStart) {
  const trailerVideo = document.querySelector(".trailer-video");
  const trailerOverlay = document.querySelector(".trailer-overlay");

  trailerStart.addEventListener("click", function () {
    trailerOverlay.style.display = "none";
    trailerVideo.controls = true;
    trailerVideo.play();
  });
}