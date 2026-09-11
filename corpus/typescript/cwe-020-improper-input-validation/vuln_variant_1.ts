interface UserProfile {
    email: string;
    age: number;
}

export function registerUser(rawBody: any): void {
    // Cast without runtime schema validation
    // GOLD: CWE-020
    const profile = rawBody as UserProfile;
    sendConfirmationEmail(profile.email);
}

function sendConfirmationEmail(email: string): void {}
