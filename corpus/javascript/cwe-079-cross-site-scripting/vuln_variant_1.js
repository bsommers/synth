function renderUserProfile(container, rawBio) {
    // GOLD: CWE-079
    container.innerHTML = "<div class='bio'>" + rawBio + "</div>";
}
