using System;
using System.Data.SqlClient;
using System.Linq;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class VulnVariant1
    {
        public async Task ExecuteUserQueryAsync(string userInput, SqlConnection conn)
        {
            string sql = "SELECT * FROM accounts WHERE owner = '" + userInput + "'";
            // GOLD: CWE-089
            var cmd = new SqlCommand(sql, conn);
            await cmd.ExecuteReaderAsync();
        }

        public async Task RunBatchAsync(string[] inputs, SqlConnection conn)
        {
            var tasks = inputs.Select(input => ExecuteUserQueryAsync(input, conn));
            await Task.WhenAll(tasks);
        }
    }
}
