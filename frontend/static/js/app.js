
document.addEventListener("DOMContentLoaded", function () {

    // =================================
    // CSV FILE UPLOAD VALIDATION
    // =================================

    const csvInput = document.getElementById("csvFile");

    if (csvInput) {
        csvInput.addEventListener("change", function () {

            const file = this.files[0];

            if (!file) return;

            if (!file.name.toLowerCase().endsWith(".csv")) {
                alert("Please select a CSV file only.");
                this.value = "";
                return;
            }

            if (file.size > 5 * 1024 * 1024) {
                alert("File size must be less than 5 MB.");
                this.value = "";
                return;
            }

            const label = document.querySelector(
                'label[for="csvFile"]'
            );

            if (label) {
                label.textContent = "Selected: " + file.name;
            }
        });
    }

    // =================================
    // CONFIRMATION FOR FORMS
    // =================================

    const uploadForm = document.querySelector(".upload-form");

    if (uploadForm) {
        uploadForm.addEventListener("submit", function (event) {

            const input = document.getElementById("csvFile");

            if (!input || !input.files.length) {
                event.preventDefault();
                alert("Please select a CSV file first.");
            }
        });
    }

    // =================================
    // AUTOMATIC FLASH MESSAGE DISMISS
    // =================================

    const messages = document.querySelectorAll(".flash-message");

    messages.forEach(function (message) {
        setTimeout(function () {
            message.style.transition = "opacity 0.5s";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 5000);
    });

    // =================================
    // ACTIVE NAVIGATION
    // =================================

    const currentPath = window.location.pathname;

    document.querySelectorAll(".nav-link").forEach(function (link) {
        const linkPath = new URL(link.href, window.location.origin).pathname;

        if (linkPath === currentPath) {
            link.classList.add("active");
        }
    });

});
