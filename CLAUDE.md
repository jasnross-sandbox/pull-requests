# pull-requests

- Run `python3 -m unittest` before work ships. It has to pass.
- Work lands through pull requests, opened ready for review and squashed into `main`. GitHub does not delete a merged branch.
- `review-bot` reviews a pull request that changes a file under `reviewed/` when it opens, and again when someone comments `/review`. It also reviews one that changes a file under `owed/` when it opens.
