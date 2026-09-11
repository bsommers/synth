using System;
using System.Data.SqlClient;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089.Crossfile
{
    public class ApiController
    {
        private readonly AsyncService _service = new AsyncService();

        // SOURCE: CWE-089
        public async Task SearchAccountsAsync(string untrustedUser, SqlConnection conn)
        {
            string query = "SELECT * FROM accounts WHERE username = '" + untrustedUser + "'";
            await _service.ExecuteQueryAsync(query, conn);
        }
    }
}
