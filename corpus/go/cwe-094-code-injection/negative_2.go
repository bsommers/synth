package negative_2

import (
	"errors"
	"strconv"
)

func EvaluateSafeBinaryOp(op, leftStr, rightStr string) (int64, error) {
	left, err := strconv.ParseInt(leftStr, 10, 64)
	if err != nil {
		return 0, err
	}
	right, err := strconv.ParseInt(rightStr, 10, 64)
	if err != nil {
		return 0, err
	}
	switch op {
	case "add":
		return left + right, nil
	case "sub":
		return left - right, nil
	default:
		return 0, errors.New("unsupported operation")
	}
}
