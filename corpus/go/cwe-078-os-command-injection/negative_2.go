package negative_2

import (
	"errors"
	"net"
	"os/exec"
)

func TraceRouteValidated(rawIP string) ([]byte, error) {
	parsed := net.ParseIP(rawIP)
	if parsed == nil {
		return nil, errors.New("invalid IP address")
	}
	cmd := exec.Command("/usr/bin/traceroute", "-m", "5", "--", parsed.String())
	return cmd.CombinedOutput()
}
