using System;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeInterprocSqlController : ControllerBase
    {
        private void ExecuteSafeQuery(int safeId, SqlConnection conn)
        {
            using (var cmd = new SqlCommand("SELECT * FROM profiles WHERE id = @id", conn))
            {
                cmd.Parameters.AddWithValue("@id", safeId);
                cmd.ExecuteReader();
            }
        }

        [HttpGet("interproc_sql-safe")]
        public void HandleUserRequest([FromQuery] string untrustedId)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            if (int.TryParse(untrustedId, out int safeId))
            {
                ExecuteSafeQuery(safeId, conn);
            }
        }
    }
}
