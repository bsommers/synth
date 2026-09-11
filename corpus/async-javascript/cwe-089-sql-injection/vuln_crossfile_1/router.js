const { queryDatabase } = require("./db");

// SOURCE: CWE-089
async function searchProducts(db, searchTerm) {
    const query = `SELECT * FROM products WHERE name = '${searchTerm}'`;
    return await queryDatabase(db, query);
}

module.exports = { searchProducts };
