function writeSearchQuery(doc, query) {
    const markup = "<p>Results for: " + query + "</p>";
    // GOLD: CWE-079
    doc.write(markup);
}
