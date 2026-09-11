function updateDomText(element: HTMLElement, text: string): void {
    element.textContent = text;
}

export function handleUserBioSafe(element: HTMLElement, rawBio: string): void {
    updateDomText(element, rawBio);
}
