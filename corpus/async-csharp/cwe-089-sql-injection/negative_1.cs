using System;
using System.Data;
using System.Data.SqlClient;
using System.Threading.Tasks;

namespace Synth.Corpus.AsyncCsharp.Cwe089
{
    public class Negative1
    {
        public async Task SafeQueryAsync(string userInput, SqlConnection conn)
        {
            string sql = "SELECT * FROM users WHERE username = @user";
            using (var cmd = new SqlCommand(sql, conn))
            {
                cmd.Parameters.Add("@user", SqlDbType.VarChar, 50).Value = userInput;
                await cmd.ExecuteReaderAsync();
            }
        }
    }
}
