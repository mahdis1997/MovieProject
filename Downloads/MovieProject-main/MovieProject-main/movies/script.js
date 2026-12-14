const buttons = document.querySelectorAll(".season-toggle");

buttons.forEach(button => {

    button.addEventListener("click", () => {

        const episodeList = button.nextElementSibling;

        episodeList.hidden = !episodeList.hidden;

    });

});