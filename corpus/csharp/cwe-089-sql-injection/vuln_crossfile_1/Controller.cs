using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089.Crossfile
{
    public class OrderController
    {
        private readonly OrderRepository _repository = new OrderRepository();

        // SOURCE: CWE-089
        public void ProcessOrder(string orderId, SqlConnection conn)
        {
            string sql = "SELECT * FROM orders WHERE id = '" + orderId + "'";
            _repository.FindOrder(sql, conn);
        }
    }
}
