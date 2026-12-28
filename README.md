# qnap-x86_64-qts

QNAP の QTS を Alpine Linux の土台で動かす firmware のうち、64 bit の Intel と AMD の機種の分。
系統の名前は Alpine の architecture の名前に合わせている。

どの系統にも使う物 (gcompat と musl へのパッチ、Alpine のプログラムを入れる
スクリプト、試験) は qts-alpine に置く。ここに置くのは、この系統だけの物
(機種ごとの設定、カーネル、起動の手順、試験の結果) に限る。

QNAP の file、できたイメージ、鍵は入れない。

## 対象

- TS-x53B (QTS 6.1.0)。いまは qts-alpine の ci/x53b と build に在る
- TS-459 系 (QTS 4.2.6)。いまは qts-alpine の old/459 に在る
