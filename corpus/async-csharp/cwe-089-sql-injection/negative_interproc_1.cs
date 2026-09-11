using System;
using System.Data;
using System.Data.SqlClient;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class NegativeInterproc1
    {
        private async Task ExecuteSafeDbCommandAsync(string paramValue, SqlConnection conn)
        {
            string query = "SELECT * FROM products WHERE description = @desc";
            using (var cmd = new SqlCommand(query, conn))
            {
                cmd.Parameters.Add("@desc", SqlDbType.VarChar, 100).Value = paramValue;
                await cmd.ExecuteReaderAsync();
            }
        }

        public async Task HandleSafeUserSearchAsync(string untrustedInput, SqlConnection conn)
        {
            await ExecuteSafeDbCommandAsync(untrustedInput, conn);
        }
    }
}
