# Lantern Books

The back end of a small, made-up online bookshop. It relies on eight external APIs, which makes it a good repository to try [Fireplace](https://github.com/Alialx/fireplace) on: Fireplace finds the code that an API change breaks, tests repairs and opens a pull request.

The APIs are fictional and nothing here calls the internet. The tests use stand-ins.

| API | Used for | Next version |
| --- | --- | --- |
| Payments | Charging cards, receipts, revenue | `amount` becomes an object, `failure_reason` becomes `decline_reason` |
| Shipping | Prices and tracking | `tracking_number` moves into `tracking`, `eta` becomes `estimated_date` |
| Customers | Names, emails, countries | `full_name` becomes `display_name` |
| Inventory | Stock levels | `quantity` becomes `available` |
| Exchange rates | Prices in other currencies | `rate` changes from a number to text |
| Catalogue | Titles and prices | Adds `language`, which breaks nothing |
| Tax rates | Tax by country | No change |
| Messages | Sending emails | No change |

Both versions of each API are described in Fireplace's [`examples/bookshop_api`](https://github.com/Alialx/fireplace/tree/main/examples/bookshop_api).

## Layout

- `src/lantern_books/apis/`: one module for each API
- `checkout.py`, `emails.py`, `reports.py`, `support.py`: the shop itself, which combines them

`support.py` builds an address while it runs, so reading the code can't tell which API it calls. Fireplace finds it with a search instead.

## Tests

```sh
uv sync
uv run pytest
```
