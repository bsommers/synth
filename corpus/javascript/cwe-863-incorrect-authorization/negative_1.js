function deletePost(req, res, postService) {
    const post = postService.get(req.params.postId);
    if (req.user.role === "admin" || req.user.id === post.authorId) {
        return postService.delete(post.id);
    }
    res.status(403).send("Forbidden");
}
