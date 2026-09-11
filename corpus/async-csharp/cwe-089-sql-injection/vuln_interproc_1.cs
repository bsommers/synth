using System;
using System.Data.SqlClient;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class VulnInterproc1
    {
        private async Task ExecuteDbCommandAsync(string preparedQuery, SqlConnection conn)
        {
            // GOLD: CWE-089
            var cmd = new SqlCommand(preparedQuery, conn);
            await cmd.ExecuteReaderAsync();
        }

        // SOURCE: CWE-089
        public async Task HandleUserSearchAsync(string untrustedInput, SqlConnection conn)
        {
            string query = "SELECT * FROM products WHERE description LIKE '%" + untrustedInput + "%'";
            await ExecuteDbCommandAsync(query, conn);
        }
    }
}
