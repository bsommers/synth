using System;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe352
{
    [ApiController]
    [Route("api/[controller]")]
    public class SafeTransferController : ControllerBase
    {
        [ValidateAntiForgeryToken]
        [HttpPost("transfer-safe")]
        public void TransferFundsSafe([FromQuery] string recipient, [FromQuery] decimal amount)
        {
            AccountService.ExecuteTransfer(recipient, amount);
        }
    }

    internal static class AccountService
    {
        public static void ExecuteTransfer(string recipient, decimal amount) { }
    }
}
