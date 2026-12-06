# Changelog

## [0.1.9](https://github.com/AntonioVentilii/whatsapp-wrapper/compare/v0.1.8...v0.1.9) (2026-12-06)


### Bug Fixes

* **audio:** stop an ffmpeg conversion that runs over five minutes ([#8](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/8)) ([ad4220d](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/ad4220dc34a9efa138e8e32c9b02a122238278f3))
* **core:** return Meta's answer when the error handler does not raise ([#14](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/14)) ([5ea7e7e](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5ea7e7e6faba65ecc7d29cab58ed50f450a1e85e))
* **db:** return a banned user's data instead of a field they never have ([#9](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/9)) ([5ac3349](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5ac3349a2fd8c2062f484ee723c87246a5ab459e))
* **media:** let two cache cleanups cross without failing a download ([#6](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/6)) ([15bff22](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/15bff22f6cf042d19ac2bb1aab28ce00571a8349))
* **payload:** put a document's or a video's caption and filename under its own type ([#7](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/7)) ([6e24653](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/6e24653b8ea7c1484f7a082adf6e4ec4e7a419bd))
* **payload:** tell a media link from an id by its scheme ([#11](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/11)) ([2ee0efb](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/2ee0efb5ca8e690eddce5a117e3789e244cbeb81))


### Code Refactoring

* **core:** raise WhatsAppAPIError instead of a bare Exception ([#15](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/15)) ([541c759](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/541c75984add822bbc66bd887ae41c1f5e76149e))
* **core:** read the banned list once when banning many users ([#12](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/12)) ([2c96cd1](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/2c96cd15832fc614700ba85bdebf7e721c8f9d54))
* **db:** drop find_message_chain's check that can never fire ([#13](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/13)) ([9705f26](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9705f260ff914df0c27c98bd17ec129211d05768))


### Documentation

* **ai:** add AGENTS.md, a thin CLAUDE.md and docs/ai ([#4](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/4)) ([8648a94](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/8648a943ad632bc9ac2ce003f500c948b15eeb26))
* **ai:** document the quality gate ([#5](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/5)) ([01d1eb7](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/01d1eb7f940e8163386300a51534364f5ea53649))
* **ai:** list the rulesets among the protected paths ([#20](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/20)) ([c37cd02](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c37cd0253badedfd697931991c4a075f5aa426b0))
* **readme:** install the package by its PyPI name, whatsapp-wrapper ([#10](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/10)) ([b7530b5](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/b7530b5a70057c3558d53551e5197ec1360308cd))


### Continuous Integration

* **lint:** add a quality gate at today's code: ruff limits, duplicates, file length ([#19](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/19)) ([d662eff](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/d662eff40a2f6dfb254d9320d43326568492efaa))
* **release:** release with release-please, as in bitcoin-utxo-lp ([#22](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/22)) ([fbc2e99](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/fbc2e992a0eda7283767410585f727eb7de66227))
* **rulesets:** let admins bypass main's rules always, as on CHaDitt ([#21](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/21)) ([94d4528](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/94d45286667da0a4b38bf33d4c773493103aa80e))
* **rulesets:** write main's and the release tags' rules as files ([#18](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/18)) ([30a1c76](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/30a1c76e34ad634c47e9fc9287cf2e5046b4b988))


### Miscellaneous Chores

* **build:** list the runtime dependencies once, in setup.py ([#17](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/17)) ([d311d05](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/d311d057657513f9a7a1750377bbebfd63d48a6e))
