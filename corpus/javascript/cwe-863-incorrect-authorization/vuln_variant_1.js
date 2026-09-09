function deletePost(req, res, postService) {
    const post = postService.get(req.params.postId);
    // Flawed logic: allows deletion if user is regular member instead of admin/author
    // GOLD: CWE-863
    if (req.user.role === "guest" || req.user.id !== post.authorId) {
        return postService.delete(post.id);
    }
}
