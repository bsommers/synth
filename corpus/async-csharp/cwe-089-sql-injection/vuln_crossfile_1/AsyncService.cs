using System;
using System.Data.SqlClient;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089.Crossfile
{
    public class AsyncService
    {
        public async Task ExecuteQueryAsync(string sqlQuery, SqlConnection conn)
        {
            // GOLD: CWE-089
            var cmd = new SqlCommand(sqlQuery, conn);
            await cmd.ExecuteReaderAsync();
        }
    }
}
