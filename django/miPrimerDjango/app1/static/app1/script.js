document.addEventListener("DOMContentLoaded", () => {


  const loginForm = document.getElementById("login-form");
  const emailInput = document.getElementById("exampleDropdownFormEmail1");
  const passwordInput = document.getElementById("exampleDropdownFormPassword1");
  const feedbackDiv = document.getElementById("form-feedback");
  const spinner = document.getElementById("spinner-login");

  if (loginForm) {
    loginForm.addEventListener("submit", (e) => {
      e.preventDefault();

      const emailVal = emailInput.value.trim();
      const passVal = passwordInput.value.trim();
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;


      feedbackDiv.innerHTML = "";
      feedbackDiv.className = "my-2 p-2 rounded d-block";


      if (emailVal === "" || passVal === "") {
        feedbackDiv.classList.add("bg-danger", "text-white");
        feedbackDiv.textContent = " Por favor, completa todos los campos.";
        return;
      }

      if (!emailRegex.test(emailVal)) {
        feedbackDiv.classList.add("bg-warning", "text-dark");
        feedbackDiv.textContent = " Por favor, ingresa un correo electrónico válido.";
        return;
      }

      if (spinner) {
        spinner.classList.remove("d-none");
      }


      feedbackDiv.classList.add("bg-success", "text-white");
      feedbackDiv.textContent = "¡Inicio de sesión exitoso!";


      setTimeout(() => {
        loginForm.reset();
        feedbackDiv.className = "d-none";
        if (spinner) {
          spinner.classList.add("d-none");
        }
      }, 2500);
    });
  }


  const btnSubir = document.getElementById("btn-subir");

  if (btnSubir) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 300) {
        btnSubir.style.display = "block";
      } else {
        btnSubir.style.display = "none";
      }
    });

    btnSubir.addEventListener("click", (e) => {
      e.preventDefault();
      window.scrollTo({
        top: 0,
        behavior: "smooth"
      });
    });
  }

});


const themeToggle = document.getElementById("theme-toggle");


const temaGuardado = localStorage.getItem("tema");

if (temaGuardado === "claro") {
  document.documentElement.classList.add("modo-claro");
  if (themeToggle) themeToggle.textContent = " Modo Claro";
} else {
  document.documentElement.classList.remove("modo-claro");
  if (themeToggle) themeToggle.textContent = " Modo Oscuro";
}


if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    document.documentElement.classList.toggle("modo-claro");

    if (document.documentElement.classList.contains("modo-claro")) {
      themeToggle.textContent = "Modo Claro";
      localStorage.setItem("tema", "claro");
    } else {
      themeToggle.textContent = "Modo Oscuro";
      localStorage.setItem("tema", "oscuro");
    }
  });
}

