using System;
using System.Text.Json;
using Microsoft.AspNetCore.Mvc;

namespace Synth.Corpus.CsharpAspnet.Cwe502
{
    public class MessageDto
    {
        public string Content { get; set; }
    }

    [ApiController]
    [Route("api/[controller]")]
    public class SafeMessageController : ControllerBase
    {
        private MessageDto ParseTypedMessage(string json)
        {
            return JsonSerializer.Deserialize<MessageDto>(json);
        }

        [HttpPost("message-safe")]
        public MessageDto ProcessIncomingMessage([FromBody] string jsonPayload)
        {
            return ParseTypedMessage(jsonPayload);
        }
    }
}
