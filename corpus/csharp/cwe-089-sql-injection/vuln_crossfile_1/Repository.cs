using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089.Crossfile
{
    public class OrderRepository
    {
        public void FindOrder(string query, SqlConnection conn)
        {
            // GOLD: CWE-089
            var cmd = new SqlCommand(query, conn);
            cmd.ExecuteReader();
        }
    }
}
