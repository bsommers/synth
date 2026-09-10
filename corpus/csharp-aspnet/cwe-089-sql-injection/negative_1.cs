using System;
using System.Data;
using System.Data.SqlClient;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe089
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeUserController : ControllerBase
    {
        [HttpGet("user-safe")]
        public void SafeQuery([FromQuery] string userInput)
        {
            var conn = new SqlConnection("Server=.;Database=AppDb;Integrated Security=true;");
            string sql = "SELECT * FROM users WHERE username = @user";
            using (var cmd = new SqlCommand(sql, conn))
            {
                cmd.Parameters.Add("@user", SqlDbType.VarChar, 50).Value = userInput;
                cmd.ExecuteReader();
            }
        }
    }
}
