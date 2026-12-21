# open-webhook-engine

Plan bounded webhook retries from delivery outcomes.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Call `decision([503,429])` from app.py to schedule a 20-second delay. Replaying the same ordered status history yields the same decision. A successful delivery stops retries.

## Limitations

Offline policy only. Production senders need authenticated endpoints, idempotency, jitter and handling for server retry instructions.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
