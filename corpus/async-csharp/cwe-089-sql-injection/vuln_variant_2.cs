using System;
using System.Collections.Generic;
using System.Data.SqlClient;
using System.IO;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class VulnVariant2
    {
        public async IAsyncEnumerable<string> ReadQueriesAsync(StreamReader reader)
        {
            while (!reader.EndOfStream)
            {
                var line = await reader.ReadLineAsync();
                if (line != null)
                {
                    yield return line;
                }
            }
        }

        public async Task ProcessQueryStreamAsync(StreamReader reader, SqlConnection conn)
        {
            await foreach (var queryItem in ReadQueriesAsync(reader))
            {
                string sql = "SELECT * FROM orders WHERE status = '" + queryItem + "'";
                // GOLD: CWE-089
                var cmd = new SqlCommand(sql, conn);
                await cmd.ExecuteReaderAsync();
            }
        }
    }
}
