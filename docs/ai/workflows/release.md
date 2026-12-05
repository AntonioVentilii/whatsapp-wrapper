# Release a version to PyPI

Only when Antonio says so: a release reaches every app that installs the library. As in 0.1.8
(the pull request that bumped `setup.py`, then the `v0.1.8` tag).

1. Every change to ship is merged on `main`.
2. A pull request of its own, `chore(release): x.y.z`, that changes only `version=` in
   [`setup.py`](../../../setup.py): patch for fixes, minor for new API, major for a break. The body
   lists the merged changes it ships.
3. After Antonio merges it, and with his yes, tag the merge commit and push the tag:
   `git tag vx.y.z <merge commit> && git push origin vx.y.z`.
4. [`publish-to-pypi.yml`](../../../.github/workflows/publish-to-pypi.yml) builds and uploads it;
   check the run is green and the version is on https://pypi.org/project/whatsapp-wrapper/.
5. Apps that pin the library (CHaDitt) bump it in their own repository, in their own pull request.
