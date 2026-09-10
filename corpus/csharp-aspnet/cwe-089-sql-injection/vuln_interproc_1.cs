using System;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class InterprocSqlController : ControllerBase
    {
        private void ExecuteRawQuery(string rawQuery, SqlConnection conn)
        {
            // GOLD: CWE-089
            var cmd = new SqlCommand(rawQuery, conn);
            cmd.ExecuteReader();
        }

        // SOURCE: CWE-089
        [HttpGet("interproc_sql")]
        public void HandleUserRequest([FromQuery] string untrustedName)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            string sql = "SELECT * FROM profiles WHERE name = '" + untrustedName + "'";
            ExecuteRawQuery(sql, conn);
        }
    }
}
