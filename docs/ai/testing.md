# Testing

## The unit tests

`unittest`, in [`tests/`](../../tests/), one file per topic (`tests/test_<topic>.py`). They never
touch the network or Firestore: they patch `requests` where `core.py` imports it and check what the
library would send.

```bash
python -m unittest discover -s tests -t .
```

The example to follow is [`tests/test_timeouts.py`](../../tests/test_timeouts.py): build a
`WhatsAppAPI` without a database, patch `core.requests`, call the public method, assert on the call.
[`tests/support.py`](../../tests/support.py) builds what several tests need the same way: `client()`,
a `WhatsAppAPI` without a database whose warning is silenced, `database()`, a `WhatsAppDB` that
never reaches Firestore, and `cache_in_a_temporary_folder(test)`, the cache folder in a temporary
folder for one test.

CI runs them on every pull request and push to `main`, on Python 3.8 and 3.14 (the job `unit-tests`
in [`ci.yml`](../../.github/workflows/ci.yml)). Run them before every pull request too.

## What to test

- A payload builder in `message_object.py`: the exact dict it returns. It is pure, no mock needed.
- A `send_*` method or a Graph call: patch `core.requests` and assert on the URL, the JSON body,
  the headers and the timeout.
- Media and audio helpers: a temporary folder (`tempfile.TemporaryDirectory`) instead of the cache folder;
  a real ffmpeg run only for a conversion, on a few seconds of generated audio.
- Firestore: mock `FirestoreDB`'s methods; never a real project.

## By hand

A change to how a message is sent is worth one real send to a test number before release, with a
real token Antonio provides: never with production credentials found elsewhere.

An app that depends on the library (CHaDitt) can try a branch before a release with
`pip install git+https://github.com/AntonioVentilii/whatsapp-wrapper@<branch>`.
