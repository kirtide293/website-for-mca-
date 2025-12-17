console.log("admin.js loaded");

/* SHOW / HIDE PASSWORD (USED IN ALL LOGIN PAGES) */
function togglePassword(inputId) {
    const input = document.getElementById(inputId);
    if (!input) return;

    if (input.type === "password") {
        input.type = "text";
    } else {
        input.type = "password";
    }
}
