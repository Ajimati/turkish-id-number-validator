# Turkish ID number (TC Kimlik No) validator

Check a TC Kimlik No locally before sending it to a verification service.

## The problem

A Turkish identity number is eleven digits where the last two are derived from the first nine and ten. Most KYC providers in the country will reject a number that fails this test, so running it first keeps bad requests off the wire. It takes a handful of lines and no network.

## The rules it applies

- Requires 11 digits and a first digit that is not zero.
- The tenth digit equals ((sum of digits 1,3,5,7,9) x 7 minus (sum of digits 2,4,6,8)) mod 10.
- The eleventh digit equals the sum of the first ten digits mod 10.
- Returns the digit it expected when a check fails.

## Getting started

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd turkish-id-number-validator
python -m unittest discover -s tests
```

## Example

```python
from tckn import validate_tckn

result = validate_tckn('10000000146')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null
}
```

Or from the command line:

```bash
python -m tckn '10000000146'
```

## Limits

- Format only. Confirming that the number, name and birth year belong together needs the national identity service.
- Keep these numbers out of logs and analytics.

---

## When you outgrow this

If you need to match the card holder to a selfie, FaceOnLive's face recognition and liveness detection SDKs are built for that step.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## Tests

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## License

MIT, see [LICENSE](LICENSE).
