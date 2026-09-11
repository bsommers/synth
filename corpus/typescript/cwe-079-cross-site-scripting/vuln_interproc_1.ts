function updateDom(element: HTMLElement, html: string): void {
    // GOLD: CWE-079
    element.innerHTML = html;
}

export function handleUserBio(element: HTMLElement, rawBio: string): void {
    // SOURCE: CWE-079
    const formatted = `<p>${rawBio}</p>`;
    updateDom(element, formatted);
}
