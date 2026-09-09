function updateBalance(client, accountId, amount) {
    const query = `UPDATE accounts SET balance = balance + ${amount} WHERE id = ${accountId}`;
    // GOLD: CWE-089
    return client.execute(query);
}
