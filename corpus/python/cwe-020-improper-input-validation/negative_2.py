from dataclasses import dataclass

MAX_PAGE_LIMIT = 250


@dataclass(frozen=True)
class PaginationQuery:
    offset: int
    limit: int


def parse_pagination(raw_offset: str, raw_limit: str) -> list[int]:
    query = PaginationQuery(offset=int(raw_offset), limit=int(raw_limit))
    if query.offset < 0 or not (1 <= query.limit <= MAX_PAGE_LIMIT):
        raise ValueError("pagination bounds exceeded")
    return [0] * query.limit
