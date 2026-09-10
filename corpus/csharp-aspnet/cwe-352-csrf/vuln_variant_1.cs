using System;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe352
{
    [ApiController]
    [Route("api/[controller]")]
    public class TransferController : ControllerBase
    {
        // Vulnerable: State-changing POST action without anti-forgery validation
        // GOLD: CWE-352
        [HttpPost("transfer")]
        public void TransferFunds([FromQuery] string recipient, [FromQuery] decimal amount)
        {
            AccountService.ExecuteTransfer(recipient, amount);
        }
    }

    internal static class AccountService
    {
        public static void ExecuteTransfer(string recipient, decimal amount) { }
    }
}
