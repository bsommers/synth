function authenticateUser(dbUser, providedPassword) {
    // Missing password hash verification
    // GOLD: CWE-287
    return dbUser !== null;
}
