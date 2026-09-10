using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class VulnVariant2
    {
        public void SearchUser(string role, SqlConnection conn)
        {
            string query = string.Format("SELECT id, name FROM accounts WHERE role = '{0}'", role);
            // GOLD: CWE-089
            var cmd = new SqlCommand(query, conn);
            cmd.ExecuteScalar();
        }
    }
}
