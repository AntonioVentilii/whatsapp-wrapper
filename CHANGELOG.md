# Changelog

## [0.1.10](https://github.com/AntonioVentilii/whatsapp-wrapper/compare/v0.1.9...v0.1.10) (2026-12-06)


### Bug Fixes

* **audio:** delete the partial output of a failed or stopped ffmpeg run ([#28](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/28)) ([7fbff27](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7fbff276df0bc081a7a9768101afbdff26e48db3))
* **core:** send a media with bold or italic and no caption instead of failing ([#34](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/34)) ([9c49fa5](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9c49fa5b362e2427c98b2eb7dca04c9e28c348ce))
* **db:** follow a reply chain in a loop that stops at a message already in it ([#31](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/31)) ([916fad6](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/916fad6c93f0bf0e81910252c021aa29bc7fb38c))
* **db:** skip a message whose value cannot be a number when filtering a chat ([#30](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/30)) ([d79c34d](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/d79c34de33fde7455eae504557ab19291d7cd3c8))
* **payload:** refuse a reaction with an empty message id as clearly as a missing one ([#36](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/36)) ([3dfc30f](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/3dfc30f98a54215c231e25153ceba81850f35dd3))


### Code Refactoring

* **chat:** build a text message's summary in one place ([#40](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/40)) ([c322580](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c32258058be54f90db8374e655d1fae98733737d))
* **configs:** ignore an existing cache folder with contextlib.suppress ([#50](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/50)) ([d41b317](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/d41b317bbbb1db03c3808cdcb1b33b5a25fb082b))
* **core:** bind the error handler to the client with functools.partial ([#46](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/46)) ([73e5eb8](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/73e5eb8bd8f9828ca0200c35ef97e53c70a6fa1c))
* **core:** check for a missing caption once in _format_text ([#38](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/38)) ([0ad3bf3](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/0ad3bf3f5ec3ab306fe8850e253827971fc9c3ba))
* **core:** format bold and italic in one private helper ([#27](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/27)) ([1c6ffc1](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/1c6ffc1cd958511e7b27a466fd43a4f96809ab2d))
* **core:** send a Graph request with one requests call ([#41](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/41)) ([b9519f2](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/b9519f2932d093398a335e04b756a43e7306c591))
* **core:** write the request errors as plain strings ([#33](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/33)) ([4e3d578](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/4e3d578bc8b377c1d8358d82f8fab68375cf12ee))
* **db:** filter a chat through a table of comparisons ([#29](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/29)) ([5d48ff0](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5d48ff0c91843fb8208bd7bd5020b93fcb5daefa))
* **db:** move the chat functions into their own module, chat.py ([#37](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/37)) ([ea67d39](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/ea67d39f83fb6949f3e81cef4a14715a958aedb9))
* **db:** warn instead of printing when both credentials are given ([#43](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/43)) ([88416cd](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/88416cdb17cf4346cb373eab1d7b72179fc0445e))
* **media:** log the cache cleanup through a module logger instead of printing ([#35](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/35)) ([c60d4ab](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c60d4ab5b22aca860e0aa3e73983a89b2a686948))
* pass values straight where they are used instead of one-use variables ([#49](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/49)) ([a0fe953](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/a0fe95351deef5189a2d4a29d01eeed8aaf1e186))
* **payload:** build a reaction without adding the reply context only to remove it ([#42](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/42)) ([4cc03da](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/4cc03da9d7eb06d8e8c992a879688dd78ab2cba7))
* **payload:** set a message's type and its block in one helper ([#45](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/45)) ([9b40269](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9b402690365c551abb8bc3c36b66a15c0edad600))
* return values directly instead of through a one-use variable ([#39](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/39)) ([f6c028a](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/f6c028a164c72c6825bf73233da28544c6f10fb5))


### Documentation

* **ai:** keep the code standard in this repository ([#47](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/47)) ([c71e6f3](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c71e6f398d8df2f63d39f7bc9ebe65a68b22bfae))
* **ai:** point the style rules to rule 16 of the standard instead of restating them ([#44](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/44)) ([30478ba](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/30478ba55ab3e73edc2d4e6314869b1993ba9729))


### Continuous Integration

* **rulesets:** require the conventional PR title check on main ([#24](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/24)) ([7c85dda](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7c85dda535ca46bbb4c188fe9c0a62da408d7bd6))
* **rulesets:** require the unit tests on main ([#32](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/32)) ([82422ec](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/82422ecfd37208ffd0f2eea576fa41f12497fff7))
* run the unit tests on every pull request ([#26](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/26)) ([c9359e9](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c9359e96c833774774aaa1736f5a6b8f6c3bb811))


### Styles

* write every string in single quotes, checked by ruff ([#48](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/48)) ([21f7c49](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/21f7c49aaceb447f25bdf23d32b00c6796b45998))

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
