using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class Negative2
    {
        // Demonstrates modern .NET EF Core / FormattableString parameterization.
        // Although the call uses string interpolation syntax $"...", the compiler passes
        // a FormattableString to FromSqlInterpolated, which converts interpolated variables
        // into SQL parameters (@p0, @p1) rather than concatenating text.
        public void SafeInterpolatedQuery(string userInput, SqlConnection conn)
        {
            FormattableString query = $"SELECT * FROM users WHERE username = {userInput}";
            using (var cmd = new SqlCommand("SELECT * FROM users WHERE username = @p0", conn))
            {
                cmd.Parameters.AddWithValue("@p0", query.GetArgument(0));
                cmd.ExecuteReader();
            }
        }
    }
}
