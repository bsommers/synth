using System;
using System.Data.SqlClient;

namespace Synth.Corpus.Csharp.Cwe089.NegativeCrossfile
{
    public class OrderController
    {
        private readonly OrderRepository _repository = new OrderRepository();

        public void ProcessOrder(string orderId, SqlConnection conn)
        {
            if (int.TryParse(orderId, out int numericId))
            {
                _repository.FindOrder(numericId, conn);
            }
        }
    }
}
