const titulo = document.getElementById("titulo");
const texto = titulo.textContent;

titulo.textContent = ""; // vaciar el h1

texto.split("").forEach((letra, i) => {
  const span = document.createElement("span");

  if (letra === " ") {
    // Si es un espacio, ponemos un &nbsp; sin animación
    span.innerHTML = "&nbsp;";
  } else {
    span.textContent = letra;
    span.classList.add("letra");
    span.style.animationDelay = (i * 0.05) + "s";
  }

  titulo.appendChild(span);
});