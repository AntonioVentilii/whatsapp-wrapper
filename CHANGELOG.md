# Changelog

## [0.1.12](https://github.com/AntonioVentilii/whatsapp-wrapper/compare/v0.1.11...v0.1.12) (2026-12-09)


### Features

* **core:** send interactive messages ([#84](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/84)) ([9d9513f](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9d9513f08a94b3291f2c17b36d0f735ecd6d3ede))
* **payload:** build contacts, interactive and template messages ([#81](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/81)) ([ff0e262](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/ff0e262c6134b91e59511e0b9dcef1183bdc676b))


### Code Refactoring

* move the send_* methods to senders.py, inherited by WhatsAppAPI ([#82](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/82)) ([5f05dac](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5f05dacb7761fa0564afe91b8f5cee794ad6ac79))


### Documentation

* **ai:** allow a keyword-only save_to_db on new senders, as the workflow says ([#88](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/88)) ([6cabbb5](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/6cabbb5ee11f990e364814adf5538404ba7c06fb))
* **ai:** list the package imports as they are ([#89](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/89)) ([3feef97](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/3feef97b055de03c9696c3a1a21dadbcdca378a0))
* say in AGENTS.md what WhatsAppAPI sends now, and where ([#87](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/87)) ([f836cbb](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/f836cbbd0b68972315e04711458e34ef4ec6b7ad))

## [0.1.11](https://github.com/AntonioVentilii/whatsapp-wrapper/compare/v0.1.10...v0.1.11) (2026-12-08)


### Bug Fixes

* **core:** take the default API version from the class when none is given ([#58](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/58)) ([5cf0d2a](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5cf0d2a342e03cc6069f0795efd95d14db38020c))
* **media:** count a cached file's week in real time, not local clock time ([#78](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/78)) ([1b317ae](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/1b317aeeca7bebce1b739eb078a803e16de7e9b1))
* point the library's warnings at the caller's line, checked by ruff's B rules ([#77](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/77)) ([94f36fc](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/94f36fcf09b330a1e5fb36b6510c388926c03b0c))


### Code Refactoring

* **configs:** create the cache folder at first use, not on import ([#65](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/65)) ([2120971](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/2120971f9f72709588f2808d2b05f7a97132d285))
* **core:** ban in memory first and return, then store the bans ([#61](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/61)) ([8ca71c2](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/8ca71c2af32d0070acc8b26dd5c1f0a85f20b2d6))
* **core:** build and send every media message in one private method ([#66](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/66)) ([785903d](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/785903daf95459b79f741e4ecc79fe4ea9926eca))
* **core:** remove the unused _MEDIA_URI ([#52](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/52)) ([7f3f54f](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7f3f54fb3cbd4c309e3a4137950f8329af1212f9))
* **core:** write a sent message's id and time on it directly ([#51](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/51)) ([3d8257b](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/3d8257b4fdb019916e62b1047a429adffe49b005))
* **db:** return a key file's encoding straight from where it is read ([#63](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/63)) ([5de0ee3](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/5de0ee3add12e5d4126f91e781575eaa1094140c))
* **media:** ignore a file race with contextlib.suppress ([#59](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/59)) ([3906e32](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/3906e326de43c36676b85367d2968086570a7331))
* move the text markup helpers to text_markup.py ([#76](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/76)) ([9b1f47b](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9b1f47b7b0161b2e8f77cb29a0040c692d79ec48))
* pass a ban's data and a chat straight where they are used ([#55](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/55)) ([25eb215](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/25eb215d598e0f1b90b12dacd6058d29ce193123))
* write the messaging product once, in configs ([#54](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/54)) ([0df3f46](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/0df3f46b1b46139f5493eae0400a20ac4cacae91))


### Documentation

* **ai:** keep the banned list's fresh read, and say why ([#79](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/79)) ([b9040ef](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/b9040ef8f8d563e2d9175e67b864303a17a82ddd))


### Continuous Integration

* **format:** format every pull request with ruff, committed to its branch ([#68](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/68)) ([f69348a](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/f69348a93d2d974fd157d843c9543eb7b5ca93cb))
* **format:** sort the imports before laying out the code ([#70](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/70)) ([fbef1b2](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/fbef1b2871e4b692e1a12dbe46fe6c5d456ea5ce))
* **lint:** turn on the ruff families the code already meets ([#71](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/71)) ([7627079](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7627079f1fec10a683bf6417cbd2e56b9df059a8))


### Tests

* build the client and the database of the tests in one shared module ([#60](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/60)) ([c0109ff](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c0109ff9742b9ca9e419ce2dd13ffc89af69c126))
* **errors:** build the error handler tests' clients with client() ([#64](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/64)) ([9fc07b7](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/9fc07b7805a7cfc3d820f9add186e178719593a3))
* **errors:** drop the default handler test that a stricter one already covers ([#75](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/75)) ([198fc23](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/198fc230bd52a633a66e2194962e3c376155a737))


### Styles

* compare status codes with HTTPStatus.OK, checked by ruff's PLR2004 ([#74](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/74)) ([7ea4a3c](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7ea4a3ce16f85b9fea237501b8827cfe05531aad))
* **db:** indent add_chat_message's docstring like the others ([#56](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/56)) ([7fbd452](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/7fbd452cd6a7f073ce752671a8aa79d18acbd15d))
* describe WhatsAppAPIWarning in a docstring instead of pass ([#57](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/57)) ([8ffaf02](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/8ffaf027b4c2222ad131611d23b0fd2ce40edd1e))
* lay out the code with ruff format, checked in CI ([#67](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/67)) ([fe6f60e](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/fe6f60ef1989df01b2306c76e7d19f12a544d5c6))
* **payload:** write the reply context on one line ([#62](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/62)) ([c0ad9cd](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/c0ad9cdf1460c48a95f6c629b402e118b37c54cf))
* sort imports as isort does, checked by ruff ([#69](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/69)) ([4c4f137](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/4c4f1376577cd0f5b314f6db8bd6aa53bb4adc5c))
* type every parameter that defaults to None as optional, checked by ruff's RUF013 ([#80](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/80)) ([492d690](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/492d69034f6eae4c86aecd485d3a53eefdec50ea))
* write optional annotations as X | None, checked by ruff's UP rules ([#73](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/73)) ([b3c9923](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/b3c9923e89fe90391f6d031a4186d6d053347bed))
* write the simpler form ruff's SIM rules ask for, checked by ruff ([#72](https://github.com/AntonioVentilii/whatsapp-wrapper/issues/72)) ([df35a09](https://github.com/AntonioVentilii/whatsapp-wrapper/commit/df35a09df1e9029f65e89d65e486027d4a207b6b))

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
