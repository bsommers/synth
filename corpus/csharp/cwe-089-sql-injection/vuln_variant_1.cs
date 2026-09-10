using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class VulnVariant1
    {
        public void RunQuery(string userInput, SqlConnection conn)
        {
            string sql = "SELECT * FROM users WHERE username = '" + userInput + "'";
            // GOLD: CWE-089
            var cmd = new SqlCommand(sql, conn);
            cmd.ExecuteReader();
        }
    }
}
