using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class VulnInterproc1
    {
        private void ExecuteRawQuery(string rawQuery, SqlConnection conn)
        {
            // GOLD: CWE-089
            var cmd = new SqlCommand(rawQuery, conn);
            cmd.ExecuteReader();
        }

        // SOURCE: CWE-089
        public void HandleUserRequest(string untrustedName, SqlConnection conn)
        {
            string sql = "SELECT * FROM profiles WHERE name = '" + untrustedName + "'";
            ExecuteRawQuery(sql, conn);
        }
    }
}
