document.addEventListener("DOMContentLoaded", () => {
    const deleteLinks = document.querySelectorAll(".delete-task");
    deleteLinks.forEach(link => {
        link.addEventListener("click", function(event) {
            if (!confirm("Voulez-vous vraiment supprimer cette tâche ?")) {
                event.preventDefault();
            }
        });
    });

    const form = document.querySelector("form");
    const input = document.querySelector("input[name='title']");
    form.addEventListener("submit", function(event) {
        if (!input.value.trim()) {
            alert("Le titre de la tâche ne peut pas être vide !");
            event.preventDefault();
        }
    });
});
