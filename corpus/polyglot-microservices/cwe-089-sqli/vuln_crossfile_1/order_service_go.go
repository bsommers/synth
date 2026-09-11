// Intermediate RPC Router (Go)
package main

func RouteOrder(incomingOrderId string, pythonWorkerClient WorkerClient) {
    pythonWorkerClient.ExecuteSearch(incomingOrderId)
}

type WorkerClient interface {
    ExecuteSearch(id string)
}
