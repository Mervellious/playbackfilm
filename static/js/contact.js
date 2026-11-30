// Contact form (only on the Contact page)
const form = document.querySelector(".contact-form");

if (form) {
  const EMAIL_PATTERN = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  const FIELDS = ["topic", "name", "email", "message", "consent"];
  let startTime = null;

  // Same rules and messages as app.py. Returns "" when the field is OK.
  function getError(name) {
    if (name === "topic") {
      const chosen = form.querySelector('input[name="topic"]:checked');
      return chosen ? "" : "Choose what your message is about.";
    }

    if (name === "consent") {
      return document.getElementById("consent").checked ? "" : "Tick the box so we can store your message and reply.";
    }

    const value = document.getElementById(name).value.trim();

    if (name === "name") {
      if (value === "") return "Enter your name.";
      if (value.length > 100) return "Keep your name under 100 characters.";
    }

    if (name === "email") {
      if (value === "") return "Enter your email address.";
      if (value.length > 254 || !EMAIL_PATTERN.test(value)) return "Enter a valid email address, like name@example.com.";
    }

    if (name === "message") {
      if (value === "") return "Write your message.";
      if (value.length > 5000) return "Keep your message under 5000 characters.";
    }

    return "";
  }

  // Show or clear the error under one field. Returns true when the field is OK.
  function checkField(name) {
    const error = getError(name);
    document.getElementById(name + "-error").textContent = error;

    if (name !== "topic") {
      const field = document.getElementById(name);
      if (error) {
        field.setAttribute("aria-invalid", "true");
      } else {
        field.removeAttribute("aria-invalid");
      }
    }

    return error === "";
  }

  // Check a field when the visitor leaves it
  for (const name of ["name", "email", "message"]) {
    document.getElementById(name).addEventListener("blur", function () {
      checkField(name);
    });
  }

  document.getElementById("consent").addEventListener("change", function () {
    checkField("consent");
  });

  // Topic chips: click the selected chip again to unselect it
  const radios = form.querySelectorAll('input[name="topic"]');
  let lastChecked = form.querySelector('input[name="topic"]:checked');

  for (const radio of radios) {
    radio.addEventListener("click", function () {
      if (radio === lastChecked) {
        radio.checked = false;
        lastChecked = null;
      } else {
        lastChecked = radio;
        checkField("topic");
      }
    });
  }

  // Start the "recording" on the first interaction with the form
  form.addEventListener("focusin", function () {
    if (startTime === null) {
      startTime = Date.now();
    }
  });

  // On submit: check everything, stop if there are errors
  form.addEventListener("submit", function (event) {
    let firstError = null;

    for (const name of FIELDS) {
      const ok = checkField(name);
      if (!ok && firstError === null) {
        firstError = name;
      }
    }

    if (firstError !== null) {
      event.preventDefault();
      if (firstError === "topic") {
        radios[0].focus();
      } else {
        document.getElementById(firstError).focus();
      }
      return;
    }

    // Send the time spent on the form (in seconds) to the server
    if (startTime !== null) {
      const seconds = (Date.now() - startTime) / 1000;
      form.querySelector('input[name="elapsed"]').value = seconds;
    }
  });
}