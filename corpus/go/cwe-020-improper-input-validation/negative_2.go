package negative_2

import (
	"errors"
	"strconv"
)

const maxPageLimit = 200

func ParseBoundedLimit(rawLimit string) ([]int, error) {
	limit, err := strconv.Atoi(rawLimit)
	if err != nil || limit < 1 || limit > maxPageLimit {
		return nil, errors.New("invalid page limit")
	}
	return make([]int, limit), nil
}
