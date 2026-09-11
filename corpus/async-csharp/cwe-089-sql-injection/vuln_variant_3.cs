using System;
using System.Collections.Generic;
using System.Data.SqlClient;
using System.Threading;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class VulnVariant3
    {
        public async Task ProcessOrdersParallelAsync(IEnumerable<string> orderIds, SqlConnection conn, CancellationToken ct)
        {
            await Parallel.ForEachAsync(orderIds, ct, async (orderId, token) =>
            {
                string query = "DELETE FROM orders WHERE id = '" + orderId + "'";
                // GOLD: CWE-089
                var cmd = new SqlCommand(query, conn);
                await cmd.ExecuteNonQueryAsync(token);
            });
        }
    }
}
