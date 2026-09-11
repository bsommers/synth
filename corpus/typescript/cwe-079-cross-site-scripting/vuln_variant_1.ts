export function renderProfile(container: HTMLElement, bio: string): void {
    // GOLD: CWE-079
    container.innerHTML = "<div>" + bio + "</div>";
}
