using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089.NegativeCrossfile
{
    public class OrderRepository
    {
        public void FindOrder(int orderId, SqlConnection conn)
        {
            string sql = "SELECT * FROM orders WHERE id = @id";
            using (var cmd = new SqlCommand(sql, conn))
            {
                cmd.Parameters.AddWithValue("@id", orderId);
                cmd.ExecuteReader();
            }
        }
    }
}
