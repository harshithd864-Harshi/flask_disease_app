// JS for interactivity

console.log("Disease Search App Loaded");

document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");

    form.addEventListener("submit", function () {
        alert("Searching disease information...");
    });
});