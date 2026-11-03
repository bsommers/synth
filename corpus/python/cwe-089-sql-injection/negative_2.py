import uuid

ALLOWED_SORT_COLUMNS = {
    "created": "created_at",
    "email": "user_email",
    "status": "account_status",
}


def query_tenant_accounts(conn, raw_tenant_id: str, sort_key: str) -> list:
    tenant_uuid = str(uuid.UUID(raw_tenant_id))
    order_col = ALLOWED_SORT_COLUMNS.get(sort_key, "created_at")
    cursor = conn.cursor()
    sql = f"SELECT id, user_email FROM accounts WHERE tenant_id = ? ORDER BY {order_col} DESC"
    cursor.execute(sql, (tenant_uuid,))
    return cursor.fetchall()
