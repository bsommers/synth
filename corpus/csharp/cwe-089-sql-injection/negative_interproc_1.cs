using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089
{
    public class NegativeInterproc1
    {
        private void ExecuteSafeQuery(int safeId, SqlConnection conn)
        {
            using (var cmd = new SqlCommand("SELECT * FROM profiles WHERE id = @id", conn))
            {
                cmd.Parameters.AddWithValue("@id", safeId);
                cmd.ExecuteReader();
            }
        }

        public void HandleUserRequest(string untrustedId, SqlConnection conn)
        {
            if (int.TryParse(untrustedId, out int safeId))
            {
                ExecuteSafeQuery(safeId, conn);
            }
        }
    }
}
