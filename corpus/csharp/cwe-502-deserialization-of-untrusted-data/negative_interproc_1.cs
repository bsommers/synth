using System;
using System.Text.Json;

namespace Synth.Corpus.Csharp.Cwe502
{
    public class MessageDto
    {
        public string Content { get; set; }
    }

    public class NegativeInterproc1
    {
        private MessageDto ParseTypedMessage(string json)
        {
            return JsonSerializer.Deserialize<MessageDto>(json);
        }

        public MessageDto ProcessIncomingMessage(string jsonPayload)
        {
            return ParseTypedMessage(jsonPayload);
        }
    }
}
