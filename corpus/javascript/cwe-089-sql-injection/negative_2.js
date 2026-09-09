function updateBalance(client, accountId, amount) {
    return client.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", [amount, accountId]);
}
