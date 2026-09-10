using System;
using System.Text;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class VulnVariant3
    {
        public void FilterRecords(string category, SqlConnection conn)
        {
            var sb = new StringBuilder();
            sb.Append("SELECT * FROM inventory WHERE category = '");
            sb.Append(category);
            sb.Append("'");
            // GOLD: CWE-089
            var cmd = new SqlCommand(sb.ToString(), conn);
            cmd.ExecuteReader();
        }
    }
}
