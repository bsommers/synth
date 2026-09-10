using System;
using System.Data;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class Negative1
    {
        public void SafeQuery(string userInput, SqlConnection conn)
        {
            string sql = "SELECT * FROM users WHERE username = @user";
            using (var cmd = new SqlCommand(sql, conn))
            {
                cmd.Parameters.Add("@user", SqlDbType.VarChar, 50).Value = userInput;
                cmd.ExecuteReader();
            }
        }
    }
}
