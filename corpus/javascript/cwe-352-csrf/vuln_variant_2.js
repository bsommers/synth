function changeEmail(req, res, userService) {
    const newEmail = req.query.email;
    // State-changing operation via GET without CSRF token
    // GOLD: CWE-352
    return userService.updateEmail(req.session.userId, newEmail);
}
