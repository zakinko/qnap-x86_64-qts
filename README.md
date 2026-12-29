# qnap-x86_64-qts

QTS with Alpine Linux (musl) in place of its base system, for QNAP models with
a 64-bit Intel or AMD CPU. It is not a QNAP product, and QNAP has nothing to do with it.
The architectures are named as Alpine names them.

This is work in progress. There is nothing to install yet.

What all architectures share (the patches for musl and gcompat, the scripts that
put the image together, the tests) is in
[qts-alpine-ci](https://github.com/zakinko/qts-alpine-ci). This repository is for
what only these models need.

No file of QNAP, no image and no key is in here. The tests download the official
firmware from QNAP and throw it away after the run.

## Models

| Model | QTS | What the test does |
|---|---|---|
| TS-x53B | 6.1.0 | build, first setup, https, SMB, NFS, signatures, second start |
| TS-459 family | 4.2.6 | build, first setup, update, https, web server, SMB, FTP, NFS, SSH, second start |

The tests run after a change, and once a week with the newest firmware and the
newest packages of Alpine.

## Licence

BSD, see [LICENSE](LICENSE).
