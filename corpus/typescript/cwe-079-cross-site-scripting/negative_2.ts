// TypeScript Type-Guard Discipline: nominal branded type SanitizedHtml
export type SanitizedHtml = string & { readonly __brand: unique symbol };

function isSanitizedHtml(val: string): val is SanitizedHtml {
    return !/<script|onerror|onload|javascript:/i.test(val);
}

export function renderValidated(container: HTMLElement, rawHtml: string): void {
    if (isSanitizedHtml(rawHtml)) {
        container.innerHTML = rawHtml;
    }
}
