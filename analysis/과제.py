# -*- coding: utf-8 -*-
"""감성컴퓨팅 과제 — 한국 시 15편 감정 분석 웹앱 생성기.

실행: python 과제.py
브라우저 없이 파일만 생성: python 과제.py --no-open
추가 패키지 없이 Python 표준 라이브러리로 index.html, README.md 등을 생성한다.
웹앱의 감정 계산은 아래 ENGINE_JS의 브라우저 JavaScript가 수행한다.
시 데이터와 해석을 고친 뒤 다시 실행하면 생성된 웹앱과 README가 갱신된다.
"""
from pathlib import Path
import argparse
import json
import os
import shutil
import subprocess
import sys
import webbrowser


DATA = json.loads(r'''{
  "poems": [
    {
      "id": "azalea",
      "title": "진달래꽃",
      "poet": "김소월",
      "year": "1922",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/진달래꽃",
      "text": "나 보기가 역겨워\n가실 때에는\n말없이 고이 보내드리오리다.\n\n영변(寧邊)에 약산(藥山)\n진달래꽃\n아름따다 가실 길에 뿌리오리다.\n\n가시는 걸음 걸음\n놓인 그 꽃을\n사뿐히 즈려밟고 가시옵소서.\n\n나 보기가 역겨워\n가실 때에는\n죽어도 아니 눈물 흘리오리다.",
      "theme": "이별을 앞둔 화자의 절제된 사랑과 상실",
      "interp": "화자는 떠나는 상대를 붙들기보다 꽃을 놓아 보내겠다고 말한다. 그 정중한 말투에는 상대를 배려하는 마음과 버림받는 아픔이 함께 담긴다. 마지막의 눈물을 흘리지 않겠다는 다짐은 슬픔이 없다는 뜻보다 슬픔을 억누르는 자세로 읽을 수 있다.",
      "key": "죽어도 아니 눈물 흘리오리다.",
      "speaker": "떠나는 상대를 배웅하는 화자",
      "devices": "반복, 수미상관, 반어적 진술, 꽃의 상징",
      "literaryDominant": "사랑·상실",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0054623",
      "publicationNote": "1922년 7월 『개벽』에 처음 발표. 본문은 1925년 시집 수록본의 현대어 전사본.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "invocation",
      "title": "초혼",
      "poet": "김소월",
      "year": "1925",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/초혼",
      "text": "산산이 부서진 이름이어!\n허공중(虛空中)에 헤어진 이름이어!\n불러도 주인(主人)없는 이름이어!\n부르다가 내가 죽을 이름이어!\n\n심중(心中)에 남아있는 말 한마디는\n끝끝내 마저하지 못하였구나.\n사랑하던 그 사람이어!\n사랑하던 그 사람이어!\n\n붉은 해는 서산(西山) 마루에 걸리었다.\n사슴이의 무리도 슬피 운다.\n떨어져 나가앉은 산 위에서\n나는 그대의 이름을 부르노라.\n\n설움에 겹도록 부르노라.\n설움에 겹도록 부르노라.\n부르는 소리는 비껴가지만\n하늘과 땅 사이가 너무 넓구나.\n\n선 채로 이 자리에 돌이 되어도\n부르다가 내가 죽을 이름이어!\n사랑하던 그 사람이어!\n사랑하던 그 사람이어!",
      "theme": "돌아오지 않는 이를 향한 애도와 절박한 부름",
      "interp": "화자는 이름을 반복해서 부르지만 그 이름에 응답할 사람이 없다. 목소리가 닿지 않는 넓은 공간은 대상과의 단절을 감각적으로 드러낸다. 돌이 되어서도 부르겠다는 말은 사랑의 지속과 상실의 깊이를 동시에 강조한다.",
      "key": "부르는 소리는 비껴가지만 / 하늘과 땅 사이가 너무 넓구나.",
      "speaker": "상실한 이를 부르는 화자",
      "devices": "영탄, 반복, 호명, 공간적 대비",
      "literaryDominant": "슬픔·애도",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0057085",
      "publicationNote": "1925년 시집 『진달래꽃』에 처음 수록.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "mountainflowers",
      "title": "산유화",
      "poet": "김소월",
      "year": "1924",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/산유화",
      "text": "산에는 꽃 피네\n꽃이 피네\n갈 봄 여름없이\n꽃이 피네\n\n산에\n산에\n피는 꽃은\n저만치 혼자서 피어 있네\n\n산에서 우는 작은 새요\n꽃이 좋아\n산에서\n사노라네\n\n산에는 꽃 지네\n꽃이 지네\n갈 봄 여름없이\n꽃이 지네",
      "theme": "자연의 순환 속에서 바라본 고독과 삶의 거리",
      "interp": "꽃이 피고 지는 모습은 누군가의 의도와 관계없이 이어지는 자연의 움직임이다. 그 가운데 혼자 피어 있는 꽃은 아름다우면서도 다른 존재와 거리를 지닌다. 화자는 자연을 조용히 바라보며 고독을 없애기보다 삶의 한 모습으로 받아들이는 듯하다.",
      "key": "저만치 혼자서 피어 있네",
      "speaker": "산의 꽃과 새를 관찰하는 화자",
      "devices": "반복, 수미상관, 자연 이미지, 거리의 상징",
      "literaryDominant": "고독·관조",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://openarchives.mow.or.kr/collection/1254",
      "publicationNote": "국립세계문자박물관 자료의 1924년 10월 『영대』 3호 발표 설명을 따름. 한국민족문화대백과의 산유화 항목에는 1925년 시집 초출로 기재되어 있어 자료 간 연도 차이가 있음. 본문은 1925년 시집 수록본.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "mother_sister",
      "title": "엄마야 누나야",
      "poet": "김소월",
      "year": "1922",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/엄마야_누나야",
      "text": "엄마야 누나야 강변 살자,\n뜰에는 반짝는 금모래빛,\n뒷문 밖에는 갈잎의 노래\n엄마야 누나야 강변 살자.",
      "theme": "가족과 함께하는 평화로운 삶에 대한 소망",
      "interp": "화자는 가족을 부르며 강변에서 함께 살자고 권한다. 금모래의 빛과 갈잎의 노래는 그 삶을 따뜻한 감각으로 채운다. 반복되는 권유에는 이미 누리는 평화뿐 아니라 아직 이루어지지 않은 안온한 삶에 대한 바람도 담겨 있다.",
      "key": "엄마야 누나야 강변 살자.",
      "speaker": "엄마와 누나를 부르는 화자",
      "devices": "호명, 반복, 시각·청각 이미지",
      "literaryDominant": "평온·소망",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0007953",
      "publicationNote": "1922년 『개벽』 1월호에 「금잔듸」 묶음으로 발표. 본문은 시집 수록본 전사.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "later",
      "title": "먼 후일",
      "poet": "김소월",
      "year": "1922",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/먼_후일",
      "text": "먼 훗날 당신이 찾으시면\n그때에 내 말이 `잊었노라'\n\n당신이 속으로 나무라면\n`무척 그리다가 잊었노라'\n\n그래도 당신이 나무라면\n`믿기지 않아서 잊었노라'\n\n오늘도 어제도 아니 잊고\n먼 훗날 그때에 `잊었노라'",
      "theme": "잊었다는 말에 담긴 지속적인 그리움",
      "interp": "화자는 먼 미래의 만남을 상상하며 잊었다고 대답하겠다고 말한다. 그러나 현재까지 잊지 못했다는 고백이 그 대답을 뒤집는다. 잊음의 반복은 망각의 완료보다 오래 지속되는 기억의 무게를 드러낸다.",
      "key": "오늘도 어제도 아니 잊고",
      "speaker": "미래의 재회를 가정하는 화자",
      "devices": "반어, 가정법, 반복, 시간의 대비",
      "literaryDominant": "그리움",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://www.culture.go.kr/portal/cltKnw/artCont/view.do?cdVal=H&knwldgClsfCd=H231&knwldgSn=7515&menuNo=200022",
      "publicationNote": "1922년 발표. 본문은 『진달래꽃』 현대어 전사본.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "unforgettable",
      "title": "못 잊어",
      "poet": "김소월",
      "year": "1923",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/못_잊어",
      "text": "못잊어 생각이 나겠지요,\n그런대로 한세상 지내시구려,\n사노라면 잊힐 날 있으리다.\n\n못잊어 생각이 나겠지요,\n그런대로 세월만 가라시구려,\n못 잊어도 더러는 잊히오리다.\n\n그러나 또한긋 이렇지요,\n`그립어 살뜰히 못 잊는데,\n어쩌면 생각이 떠지나요?'",
      "theme": "시간으로도 지워지지 않는 기억과 애틋함",
      "interp": "처음 두 연은 시간이 흐르면 잊을 수 있다는 위로처럼 들린다. 마지막 연의 질문은 그 위로가 화자의 실제 마음을 충분히 설명하지 못함을 보여 준다. 반복되는 못 잊음은 감정의 정체와 동시에 기억을 지키려는 마음으로 읽힌다.",
      "key": "그립어 살뜰히 못 잊는데",
      "speaker": "기억을 다독이다 되묻는 화자",
      "devices": "반복, 어조의 전환, 설의",
      "literaryDominant": "그리움",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://monthly.chosun.com/news/articleView.html?idxno=15757",
      "publicationNote": "1923년 『개벽』 5월호 발표. 이후 시집 수록본으로 개작되었으며 이 본문은 위키문헌의 시집 전사본.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "departing",
      "title": "가는 길",
      "poet": "김소월",
      "year": "1923",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/가는_길",
      "text": "그립다\n말을 할까\n하니 그리워\n\n그냥 갈까\n그래도\n다시 더 한 번......\n\n저 산(山)에도 까마귀, 들에 까마귀,\n서산(西山)에는 해 진다고\n지저귑니다.\n\n앞강(江)물 뒷강(江)물,\n흐르는 물은\n어서 따라오라고 따라가지고\n흘러도 연달아 흐릅디다려.",
      "theme": "떠남과 머무름 사이에서 망설이는 그리움",
      "interp": "화자는 마음을 말할지 그대로 떠날지 결정을 미룬다. 짧게 끊긴 행은 그 망설임을 말의 리듬으로 드러낸다. 저무는 해와 흐르는 물은 화자의 머뭇거림과 달리 시간이 계속 흘러간다는 사실을 보여 준다.",
      "key": "그냥 갈까 / 그래도 / 다시 더 한 번......",
      "speaker": "떠나기 전 망설이는 화자",
      "devices": "짧은 행, 반복, 자연의 의인화, 대비",
      "literaryDominant": "그리움·망설임",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "publicationNote": "1923년 『개벽』 발표.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "golden_grass",
      "title": "금잔디",
      "poet": "김소월",
      "year": "1922",
      "poetDeath": 1934,
      "source": "김소월, 『진달래꽃』(매문사, 1925), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/진달래꽃_(시집)/금잔디",
      "text": "잔디,\n잔디,\n금잔디,\n심심산천에 붙는 불은\n가신 님 무덤가에 금잔디\n봄이 왔네, 봄빛이 왔네\n버드나무 끝에도 실가지에.\n봄빛이 왔네, 봄날이 왔네\n심심산천에도 금잔디에.",
      "theme": "봄의 생명과 떠난 임의 기억이 겹치는 애도",
      "interp": "봄빛은 무덤가의 잔디에도 도착한다. 살아나는 자연과 돌아오지 않는 임의 대비 때문에 밝은 풍경 안에 애도의 마음이 남는다. 반복되는 봄의 소식은 슬픔을 지우기보다 기억을 감싸는 움직임으로 느껴진다.",
      "key": "가신 님 무덤가에 금잔디",
      "speaker": "임의 무덤가를 바라보는 화자",
      "devices": "반복, 생명과 죽음의 대비, 색채 이미지",
      "literaryDominant": "슬픔·그리움",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0009535",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0007953",
      "publicationNote": "1922년 『개벽』 1월호 발표. 1925년 시집에서 수정된 본문을 전사.",
      "editionNote": "위키문헌 전사본 표기를 사용. 한국민족문화대백과의 단연 9행 설명에 따라 한 연으로 수록.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "silence",
      "title": "님의 침묵",
      "poet": "한용운",
      "year": "1926",
      "poetDeath": 1944,
      "source": "한용운, 『님의 침묵』(회동서관, 1926), 위키문헌 현대어 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/님의_침묵/님의_침묵",
      "text": "임은 갔습니다. 아아, 사랑하는 나의 임은 갔습니다.\n푸른 산빛을 깨치고 단풍나무 숲을 향하여 난 작은 길을 걸어서 차마 떨치고 갔습니다.\n황금의 꽃같이 굳고 빛나던 옛 맹세는 차디찬 티끌이 되어서 한숨의 미풍에 날아갔습니다.\n날카로운 첫키스의 추억은 나의 운명의 지침을 돌려 놓고 뒷걸음쳐서 사라졌습니다.\n나는 향기로운 임의 말소리에 귀먹고 꽃다운 임의 얼굴에 눈멀었습니다.\n사랑도 사람의 일이라 만날 때에 미리 떠날 것을 염려하고 경계하지 않는 것은 아니지만 이별은 뜻밖의 일이 되고 놀란 가슴은 새로운 슬픔에 터집니다.\n그러나 이별을 쓸데없는 눈물의 원천을 만들고 마는 것은 스스로 사랑을 깨치는 것인줄 아는 까닭에 걷잡을 수 없는 슬픔의 힘을 옮겨서 새 희망의 정수박이에 들이부었습니다.\n우리는 만날 때에 떠날 것을 염려하는 것과 같이 떠날 때에 다시 만날 것을 믿습니다. 아아, 임은 갔지만은 나는 임을 보내지 아니하였습니다.\n제 곡조를 못 이기는 사랑의 노래는 임의 침묵을 휩싸고 돕니다.",
      "theme": "이별의 고통을 재회의 믿음으로 전환하는 사랑",
      "interp": "임의 떠남은 감각과 기억 전체를 흔드는 사건으로 제시된다. 화자는 그 슬픔에 머무르지 않고 다시 만날 가능성을 향해 마음을 돌린다. 임을 보내지 않았다는 말은 현실의 부재와 마음속 관계의 지속을 함께 드러낸다.",
      "key": "임은 갔지만은 나는 임을 보내지 아니하였습니다.",
      "speaker": "떠난 임과의 관계를 지키는 화자",
      "devices": "역설, 감각적 비유, 정서의 전환, 반복",
      "literaryDominant": "사랑·의지",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0061853",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0013398",
      "publicationNote": "1926년 시집 『님의 침묵』 수록.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "unknown",
      "title": "알 수 없어요",
      "poet": "한용운",
      "year": "1926",
      "poetDeath": 1944,
      "source": "한용운, 『님의 침묵』(회동서관, 1926), 위키문헌 현대어 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/님의_침묵/알_수_없어요",
      "text": "바람도 없는 공중에 수직의 파문을 내이며 고요히 떨어지는 오동잎은 누구의 발자취입니까\n지리한 장마 끝에 서풍에 몰려가는 무서운 검은 구름의 터진 틈으로 언뜻언뜻 보이는 푸른 하늘은 누구의 얼굴입니까\n꽃도 없는 깊은 나무에 푸른 이끼를 거쳐서 옛 탑 위의 고요한 하늘을 스치는 알 수 없는 향기는 누구의 입김입니까\n근원은 알지도 못할 곳에서 나서 돌뿌리를 울리고 가늘게 흐르는 작은 시내는 구비구비 누구의 노래입니까\n연꽃 같은 발꿈치로 가이 없는 바다를 밟고 옥 같은 손으로 끝없는 하늘을 만지면서 떨어지는 날을 곱게 단장하는 저녁놀은 누구의 시입니까\n타고 남은 재가 다시 기름이 됩니다 그칠 줄을 모르고 타는 나의 가슴은 누구의 밤을 지키는 약한 등불입니까",
      "theme": "자연의 흔적을 통해 보이지 않는 존재를 찾는 갈망",
      "interp": "화자는 자연의 장면마다 누구의 흔적인지를 묻는다. 대답을 받지 못하는 질문은 불확실함이면서도 관계를 끊지 않는 탐색이다. 마지막의 꺼지지 않는 가슴과 등불은 그 탐색을 지속하려는 내면의 힘을 드러낸다.",
      "key": "타고 남은 재가 다시 기름이 됩니다",
      "speaker": "자연에 질문을 던지는 화자",
      "devices": "의문형 반복, 감각적 비유, 역설",
      "literaryDominant": "그리움·갈망",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0061853",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0013398",
      "publicationNote": "1926년 시집 『님의 침묵』 수록.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "ferry",
      "title": "나룻배와 행인",
      "poet": "한용운",
      "year": "1926",
      "poetDeath": 1944,
      "source": "한용운, 『님의 침묵』(회동서관, 1926), 위키문헌 현대어 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/님의_침묵/나룻배와_행인",
      "text": "나는 나룻배\n당신은 행인(行人)\n\n당신은 흙발로 나를 짓밟습니다\n나는 당신을 안고 물을 건너갑니다\n나는 당신을 안으면 깊으나 옅으나 급한 여울이나 건너갑니다\n만일 당신이 아니 오시면 나는 바람을 쐬고 눈비를 맞으며 밤에서 낮까지 당신을 기다리고 있습니다\n당신은 물만 건너면 나를 돌아보지도 않고 가십니다 그려\n그러나 당신이 언제든지 오실 줄만은 알아요\n나는 당신을 기다리면서 날마다날마다 낡아갑니다\n나는 나룻배\n당신은 행인",
      "theme": "대가를 요구하지 않는 기다림과 헌신",
      "interp": "자신을 나룻배에 빗댄 화자는 상대의 통과를 돕는 존재로 자신을 설명한다. 짓밟힘과 낡아감은 그 헌신이 고통과 소모를 포함함을 보여 준다. 그럼에도 다시 올 것을 믿는 태도에는 관계를 지속하려는 기다림이 드러난다.",
      "key": "나는 당신을 기다리면서 날마다날마다 낡아갑니다",
      "speaker": "자신을 나룻배로 비유한 화자",
      "devices": "은유, 반복, 대조, 상징",
      "literaryDominant": "사랑·헌신",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0061853",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0013398",
      "publicationNote": "1926년 시집 『님의 침묵』 수록.",
      "editionNote": "출처 페이지의 현대어 또는 전사 표기를 따름. 한자 병기와 구두점은 해당 전사본을 기준으로 함.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "prologue",
      "title": "서시",
      "poet": "윤동주",
      "year": "1948",
      "poetDeath": 1945,
      "source": "윤동주, 『하늘과 바람과 별과 시』(정음사, 1948), 위키문헌 초판 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/하늘과_바람과_별과_시_(1948년)/서시",
      "text": "죽는 날까지 하늘을 우르러\n한점 부끄럼이 없기를,\n잎새에 이는 바람에도\n나는 괴로워했다.\n별을 노래하는 마음으로\n모든 죽어가는것을 사랑해야지\n그리고 나한테 주어진 길을\n걸어가야겠다.\n오늘 밤에도 별이 바람에 스치운다.",
      "theme": "자기 성찰을 바탕으로 삶의 길을 걸으려는 다짐",
      "interp": "화자는 작은 바람에도 자신의 마음을 돌아보며 괴로워한다. 그 성찰은 자기 비난에만 머무르지 않고 죽어 가는 것들을 사랑하겠다는 결심으로 이어진다. 마지막의 별과 바람은 결심 이후에도 흔들림과 성찰이 계속됨을 느끼게 한다.",
      "key": "그리고 나한테 주어진 길을 / 걸어가야겠다.",
      "speaker": "자신의 삶을 성찰하는 화자",
      "devices": "상징, 의지적 종결, 시각·촉각 이미지",
      "literaryDominant": "성찰·의지",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "publicationNote": "1941.11.20 창작. 발표·시집 수록은 1948년으로 표기.",
      "editionNote": "1948년 초판 전사본의 표기와 행 구분을 보존함. '우르러', '한점', '죽어가는것'을 임의 현대화하지 않음. 작품 뒤 창작일은 본문에서 제외.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "selfportrait",
      "title": "자화상",
      "poet": "윤동주",
      "year": "1948",
      "poetDeath": 1945,
      "source": "윤동주, 『하늘과 바람과 별과 시』(정음사, 1948), 위키문헌 초판 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/하늘과_바람과_별과_시_(1948년)/자화상",
      "text": "산모퉁이를 돌아 논가 외딴우물을 홀로 찾어가선 가만히 들여다봅니다.\n우물속에는 달이 밝고 구름이 흐르고 하늘이 펼치고 파아란 바람이 불고 가을이 있습니다.\n그리고 한 사나이가 있습니다.\n어쩐지 그 사나이가 미워저 돌아갑니다.\n돌아가다 생각하니 그 사나이가 가엾어집니다. 도로 가 들여다 보니 사나이는 그대로 있습니다.\n다시 그 사나이가 미워져 돌아갑니다.\n돌아가다 생각하니 그 사나이가 그리워집니다.\n\n우물속에는 달이 밝고 구름이 흐르고 하늘이 펼치고 파아란 바람이 불고 가을이 있고 追憶처럼 사나이가 있습니다.",
      "theme": "자신을 미워하고 연민하며 다시 받아들이는 과정",
      "interp": "우물 속 사나이는 화자가 마주한 자기 모습으로 읽을 수 있다. 돌아갔다가 다시 들여다보는 움직임은 미움, 연민, 그리움이 한 사람 안에서 바뀌는 과정을 드러낸다. 마지막에 자연과 추억 속에 놓인 사나이는 처음의 단순한 미움보다 복잡하게 이해된 자아이다.",
      "key": "돌아가다 생각하니 그 사나이가 그리워집니다.",
      "speaker": "우물을 통해 자신을 바라보는 화자",
      "devices": "상징, 반복, 정서의 변화, 산문시",
      "literaryDominant": "성찰·연민",
      "new": false,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "publicationNote": "유고 시집 1948년 수록. 전사본 말미에 창작일 '1939.2'가 기재되어 있어 발표 연도와 구분.",
      "editionNote": "1948년 초판 전사본의 한자·옛 표기·행 구분을 유지함. '찾어가선', '미워저', '追憶' 포함. 말미 창작일은 본문에서 제외.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "stars",
      "title": "별 헤는 밤",
      "poet": "윤동주",
      "year": "1948",
      "poetDeath": 1945,
      "source": "윤동주, 『하늘과 바람과 별과 시』(정음사, 1948), 위키문헌 초판 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/하늘과_바람과_별과_시_(1948년)/별_헤는_밤",
      "text": "季節이 지나가는 하늘에는\n가을로 가득 차있읍니다.\n나는 아무 걱정도 없이\n가을 속의 별들을 다 헤일듯합니다.\n가슴속에 하나 둘 새겨지는 별을\n이제 다 못헤는것은\n쉬이 아츰이 오는 까닭이오,\n來日 밤이 남은 까닭이오,\n아직 나의 靑春이 다하지 않은 까닭입니다.\n별 하나에 追憶과\n별 하나에 사랑과\n\n별 하나에 쓸쓸함과\n별 하나에 憧憬과\n별 하나에 詩와\n별 하나에 어머니, 어머니,\n어머님, 나는 별 하나에 아름다운 말 한마디씩 불러 봅니다. 小學校 때 冊床을 같이 했든 아이들의 이름과, 佩, 鏡, 玉 이런 異國少女들의 이름과 벌써 애기 어머니 된 계집애들의 이름과, 가난한 이웃사람들의 이름과, 비둘기, 강아지, 토끼, 노새, 노루, “푸랑시스 • 쨤”, “라이넬 • 마리아 • 릴케” 이런 詩人의 이름을 불러봅니다.\n이네들은 너무나 멀리 있습니다.\n별이 아슬이 멀듯이,\n어머님,\n\n그리고 당신은 멀리 北間島에 계십니다.\n나는 무엇인지 그리워\n이 많은 별빛이 나린 언덕우에\n내 이름자를 써보고,\n흙으로 덮어 버리었습니다.\n따는 밤을 새워 우는 버레는\n부끄러운 이름을 슬퍼하는 까닭입니다.\n그러나 겨울이 지나고 나의 별에도 봄이 오면\n무덤 우에 파란 잔디가 피어나듯이\n내 이름자 묻힌 언덕우에도\n자랑처럼 풀이 무성할게외다.",
      "theme": "멀리 있는 이들에 대한 그리움과 자기 회복의 소망",
      "interp": "별을 세는 행위는 멀리 있는 사람과 기억을 하나씩 불러오는 일이다. 그리움은 이름을 흙으로 덮는 자기 부끄러움과 만나 더욱 깊어진다. 마지막에 풀이 무성해질 미래를 떠올리는 화자는 현재의 쓸쓸함 속에서도 자기 회복의 가능성을 남긴다.",
      "key": "그러나 겨울이 지나고 나의 별에도 봄이 오면",
      "speaker": "밤하늘을 보며 기억을 부르는 화자",
      "devices": "반복, 호명, 계절의 상징, 정서의 전환",
      "literaryDominant": "그리움·희망",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0042294",
      "publicationNote": "1941.11.5 창작. 발표·시집 수록은 1948년으로 표기.",
      "editionNote": "1948년 초판 전사본 기준. 한자·옛 표기와 웹 전사본 행 구분을 보존함. 페이지 구분 표시와 창작일은 본문에서 제외.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    },
    {
      "id": "spring_cat",
      "title": "봄은 고양이로다",
      "poet": "이장희",
      "year": "1924",
      "poetDeath": 1929,
      "source": "이장희, 「봄은 고양이로다」, 『금성』 제3호(1924.5), 위키문헌 전사본",
      "sourceUrl": "https://ko.wikisource.org/wiki/봄은_고양이로다",
      "text": "꽃가루와 같이 부드러운 고양이의 털에\n고운 봄의 향기가 어리우도다\n\n금방울과 같이 호동그란 고양이의 눈에\n미친 봄의 불길이 흐르도다\n\n고요히 다물은 고양이의 입술에\n포근한 봄의 졸음이 떠돌아라\n\n날카롭게 쭉 뻗은 고양이의 수염에\n푸른 봄의 생기가 뛰놀아라",
      "theme": "고양이의 감각적 이미지로 느끼는 봄의 생명력",
      "interp": "화자는 봄을 추상적으로 설명하는 대신 고양이의 털과 눈, 입술과 수염으로 감각하게 한다. 부드러움과 졸음의 정적인 느낌 옆에 불길과 생기의 움직임이 놓인다. 서로 다른 감각이 함께 나타나며 봄의 포근함과 역동성이 하나의 모습으로 어우러진다.",
      "key": "푸른 봄의 생기가 뛰놀아라",
      "speaker": "고양이와 봄을 겹쳐 보는 관찰자",
      "devices": "비유, 감각 이미지, 병렬, 정적·동적 대비",
      "literaryDominant": "평온·기쁨",
      "new": true,
      "deathSource": "https://encykorea.aks.ac.kr/Article/E0045714",
      "yearSource": "https://encykorea.aks.ac.kr/Article/E0023782",
      "publicationNote": "1924년 『금성』 5월호 발표.",
      "editionNote": "위키문헌의 표기 8행을 사용하며 한국민족문화대백과의 4연 8행 설명에 따라 두 행씩 연을 나눔. 호동그란·어리우도다 유지.",
      "interpretationStatus": "AI 작성 해석 초안 — 제출자가 원문과 대조하고 자신의 말로 검토·수정할 것"
    }
  ],
  "validation": [
    {
      "title": "진달래꽃 — 눈물을 흘리지 않겠다는 진술",
      "observation": "마지막 행의 '죽'과 '눈물'은 슬픔으로 집계됩니다. '아니'는 사전에 없어 부정의 작용을 계산하지 않습니다.",
      "reading": "울지 않겠다는 말은 슬픔을 절제하는 태도와 반어로 읽을 수 있습니다. 상대를 보내는 사랑과 이별의 아픔도 함께 살펴야 합니다.",
      "improvement": "단어 빈도에는 부정 범위와 반어 판단이 없습니다. '아니 눈물 흘리오리다'를 구절 단위로 읽는 문맥 규칙과 독자의 근거 설명을 함께 비교할 수 있습니다."
    },
    {
      "title": "초혼 — 산산이를 자연물 산으로 읽는 오탐",
      "observation": "'산산이'의 두 '산'이 평온 범주의 시어로 각각 일치합니다. 자연물이 아닌 파괴의 표현이 평온 점수를 높입니다.",
      "reading": "이 표현은 부서지고 흩어진 이름을 부르는 절박한 목소리로 읽을 수 있습니다. 평온보다는 상실과 탄식의 문맥을 확인해야 합니다.",
      "improvement": "부분 문자열 사전의 한계입니다. 산의 형태소 경계를 확인하거나 산산이를 예외 표현으로 처리한 뒤 결과를 비교할 수 있습니다."
    },
    {
      "title": "나룻배와 행인 — 짓밟음과 헌신이 함께 있는 문맥",
      "observation": "'짓밟'은 저항·분노, 반복되는 '당신'은 사랑에 집계됩니다. 감지 수에는 화자가 상대의 행동을 받아들이는 태도가 포함되지 않습니다.",
      "reading": "상대가 배를 밟고 건너가도 기다리는 목소리는 헌신과 인내로 읽을 수 있습니다. 거친 행동을 가리키는 말이 곧 화자의 분노를 뜻한다고 단정하기 어렵습니다.",
      "improvement": "행위자·감정 주체를 구분하지 않는 매칭에서 비롯됩니다. 누가 누구에게 하는 행동인지 표시하고 주변 문장을 함께 읽는 규칙을 보완할 수 있습니다."
    },
    {
      "title": "별 헤는 밤 — 그리움의 반복과 마지막 연의 전환",
      "observation": "어머니·추억·동경 계열의 반복은 그리움 감지 수를 늘립니다. 봄 같은 희망 시어는 마지막 부분에 나타납니다.",
      "reading": "전체 빈도의 우세와 별개로 마지막 연의 회복 기대가 중요한 전환을 이룰 수 있습니다. 행별 흐름을 전체 비율과 함께 읽어야 합니다.",
      "improvement": "순서를 무시한 전체 합산의 한계입니다. 연별 비율과 마지막 연의 전환을 따로 비교하되, 가중치 선택 근거를 설명할 필요가 있습니다."
    }
  ],
  "emotions": [
    {
      "k": "longing",
      "name": "그리움",
      "def": "멀어진 사람·장소·시간을 다시 만나고 싶어 하는 마음.",
      "color": "#e3a377"
    },
    {
      "k": "sadness",
      "name": "슬픔",
      "def": "상실과 이별을 겪으며 아프고 서러운 마음.",
      "color": "#80b2ff"
    },
    {
      "k": "loneliness",
      "name": "고독",
      "def": "타인과 떨어져 홀로 남았다고 느끼는 마음.",
      "color": "#bd9dff"
    },
    {
      "k": "love",
      "name": "사랑",
      "def": "대상을 아끼고 보살피며 함께하고 싶은 마음.",
      "color": "#f690bd"
    },
    {
      "k": "hope",
      "name": "희망",
      "def": "다가올 변화와 회복을 기대하는 마음.",
      "color": "#9cdb83"
    },
    {
      "k": "resolve",
      "name": "의지",
      "def": "어려움 속에서도 선택한 삶과 행동을 지키려는 마음.",
      "color": "#ffd279"
    },
    {
      "k": "calm",
      "name": "평온",
      "def": "자연과 일상에서 안정과 고요함을 느끼는 마음.",
      "color": "#5fdec2"
    },
    {
      "k": "anger",
      "name": "저항·분노",
      "def": "억압·부당함·미움의 대상에 맞서거나 거부하는 마음.",
      "color": "#ff827b"
    }
  ],
  "lexicon": {
    "longing": [
      "그리워",
      "그리운",
      "그립",
      "그리움",
      "그리웠",
      "추억",
      "고향",
      "옛날",
      "어머니",
      "어머님",
      "엄마",
      "보고 싶",
      "못 잊",
      "못잊",
      "기다리",
      "기다림",
      "追憶",
      "憧憬"
    ],
    "sadness": [
      "슬프",
      "슬픈",
      "슬퍼",
      "눈물",
      "설움",
      "서러",
      "이별",
      "죽",
      "울음",
      "울고",
      "우는",
      "울며",
      "울리",
      "잃",
      "상처",
      "괴로"
    ],
    "loneliness": [
      "외롭",
      "외로운",
      "외로움",
      "외로워",
      "홀로",
      "혼자",
      "쓸쓸",
      "고독",
      "적막",
      "빈 방",
      "빈집",
      "아무도",
      "떠나",
      "멀리",
      "버려",
      "외딴"
    ],
    "love": [
      "사랑",
      "님",
      "그대",
      "당신",
      "정다운",
      "다정",
      "입맞춤",
      "포옹",
      "품에",
      "껴안",
      "곱게",
      "고이",
      "헌신",
      "애정",
      "연인",
      "진달래꽃",
      "임은",
      "임을",
      "임의",
      "임이",
      "임과",
      "임께",
      "임에게"
    ],
    "hope": [
      "봄",
      "새로운",
      "새날",
      "내일",
      "피어나",
      "피는",
      "새벽",
      "희망",
      "꿈",
      "기쁨",
      "기뻐",
      "웃음",
      "웃는",
      "해방",
      "밝아",
      "꽃피",
      "來日"
    ],
    "resolve": [
      "걸어가",
      "가야",
      "살자",
      "살리",
      "굳게",
      "참아",
      "견디",
      "지키",
      "다짐",
      "하리라",
      "하리",
      "가노라",
      "부끄럼",
      "부끄러",
      "양심",
      "마침내"
    ],
    "calm": [
      "고요",
      "맑",
      "푸른",
      "파란",
      "하늘",
      "바람",
      "달빛",
      "별빛",
      "산",
      "강",
      "물결",
      "햇빛",
      "평화",
      "향기",
      "풀",
      "구름"
    ],
    "anger": [
      "미워",
      "미움",
      "미웠",
      "원망",
      "분노",
      "역겨",
      "빼앗",
      "빼았",
      "짓밟",
      "즈려밟",
      "거부",
      "저항",
      "노여",
      "성난",
      "원수",
      "싸우",
      "미워저"
    ]
  }
}''')

STYLE = r''':root {
  color-scheme: dark;
  --paper:#07111e; --card:#0b1c2c; --ink:#e2f4ff; --muted:#9db9cc;
  --line:#29485d; --accent:#64e0ff; --soft:#102f43; --amber:#ffbd71;
  --mono:"Cascadia Mono",Consolas,monospace;
}
* { box-sizing:border-box; }
body {
  margin:0; color:var(--ink); font:16px/1.65 "Malgun Gothic",system-ui,sans-serif;
  background:radial-gradient(ellipse at 65% 0%,#103047 0,transparent 55%), var(--paper);
}
button,input,textarea { font:inherit; }
button { cursor:pointer; }
:focus-visible { outline:2px solid var(--amber); outline-offset:3px; }
a { color:var(--accent); overflow-wrap:anywhere; }
h1,h2,h3,p { margin-top:0; }
h1 { font-size:clamp(29px,4vw,46px); line-height:1.24; margin-bottom:6px; }
h2 { font-size:19px; line-height:1.45; margin-bottom:15px; }
h3 { font-size:16px; margin-bottom:8px; }
.skip { position:fixed; top:-80px; padding:10px; background:var(--card); z-index:5; }
.skip:focus { top:8px; }
header {
  display:flex; justify-content:space-between; align-items:center; gap:18px;
  padding:16px max(24px,calc((100vw - 1512px)/2));
  background:#071320; border-bottom:1px solid var(--line);
}
.identity { display:flex; align-items:center; gap:14px; }
.brand { font-size:23px; font-weight:800; line-height:1.2; }
.tagline { margin:4px 0 0; font-size:12px; color:var(--muted); }
.brand-core {
  width:43px; height:43px; flex:none; border:1px solid var(--accent); border-radius:50%;
  background:radial-gradient(circle,#e0fbff 0 10%,#52dcff 12% 20%,#0a3047 23% 35%,#52dcff 37% 43%,#081a29 45%);
  box-shadow:0 0 18px #45d9ff40;
}
nav { display:flex; flex-wrap:wrap; gap:5px; }
nav button {
  color:var(--muted); background:transparent; border:1px solid transparent;
  padding:7px 13px; border-radius:3px; font-size:14px;
}
nav button:hover, nav button.active { color:var(--accent); background:var(--soft); border-color:#31596c; }
.layout { width:min(100%,1560px); margin:auto; padding:22px 24px 36px; display:grid; grid-template-columns:211px minmax(0,1fr); gap:23px; align-items:start; }
aside {
  position:sticky; top:15px; min-width:0; padding:15px 11px; border:1px solid var(--line);
  background:#091827; border-top:2px solid #3b8da6;
}
.side-title { display:flex; justify-content:space-between; align-items:center; padding:0 7px 9px; border-bottom:1px solid var(--line); }
.side-title h2 { font-size:15px; margin:0; }
.poem-list { display:flex; flex-direction:column; gap:3px; overflow:auto; max-height:calc(100vh - 235px); margin-top:8px; scrollbar-width:thin; }
.poem-choice { border:1px solid transparent; border-left:2px solid transparent; background:none; text-align:left; color:var(--ink); padding:6px 8px; }
.poem-choice:hover { background:var(--card); }
.poem-choice[aria-current=true] { background:var(--soft); border-color:#2f5369; border-left-color:var(--accent); color:var(--accent); }
.poem-choice strong { display:block; font-size:14px; line-height:1.45; }
.poem-choice span,.small,.meta,.side-note { font-size:13px; color:var(--muted); }
.side-note { border-top:1px solid var(--line); margin:12px 0 0; padding:10px 7px 0; font-size:12px; }
main { min-width:0; scroll-margin-top:12px; }
.intro { display:flex; align-items:center; justify-content:space-between; gap:16px; margin-bottom:18px; }
.scan-intro { padding:5px 0 13px; border-bottom:1px solid var(--line); }
.meta,.eyebrow { margin-bottom:0; }
.eyebrow { font-size:13px; color:var(--accent); font-weight:700; }
.scan-metrics { display:flex; align-items:start; margin:0; gap:12px; flex:none; }
.scan-metrics div { padding:4px 13px; border-left:1px solid var(--line); min-width:85px; }
.scan-metrics dt { font-size:12px; color:var(--muted); }
.scan-metrics dd { margin:0; font:700 24px/1.2 var(--mono); color:var(--accent); }
.top-grid,.comparison-grid { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:16px; align-items:start; }
.scan-grid { grid-template-columns:minmax(0,1.24fr) minmax(0,1fr); align-items:stretch; }
.reading-grid { grid-template-columns:minmax(0,1fr) minmax(0,1.24fr); }
.card {
  position:relative; min-width:0; margin:0 0 16px; padding:19px 21px;
  background:linear-gradient(128deg,#10273a,#0a1929 68%);
  border:1px solid var(--line); border-radius:3px;
}
.card::before,.card::after { content:""; position:absolute; width:14px; height:8px; pointer-events:none; }
.card::before { top:-1px; left:-1px; border-top:2px solid var(--accent); border-left:2px solid var(--accent); }
.card::after { bottom:-1px; right:-1px; border-bottom:2px solid #43849b; border-right:2px solid #43849b; }
.radar-panel {
  background:radial-gradient(ellipse at 50% 46%,#10385088,transparent 63%),
    repeating-linear-gradient(0deg,#3c9ab50b 0 1px,transparent 1px 22px),
    repeating-linear-gradient(90deg,#3c9ab50b 0 1px,transparent 1px 22px),#0a1b2b;
}
.radar-panel h2 { margin-bottom:0; }
.poem-scroll { max-height:460px; overflow:auto; padding-right:10px; }
.poem-body { font-family:"Nanum Myeongjo","Batang",serif; font-size:17px; line-height:2; white-space:pre-wrap; overflow-wrap:anywhere; }
mark { color:inherit; background:transparent; text-decoration:underline 2px var(--tone); text-underline-offset:4px; }
.source { border-top:1px solid var(--line); padding-top:10px; margin-top:13px; color:var(--muted); font-size:12px; }
.dominant-caption { margin:0; }
.dominant { font-size:clamp(20px,2.5vw,30px); color:var(--accent); font-weight:800; line-height:1.4; margin-bottom:5px; }
.muted,.section-description { color:var(--muted); }
.section-description { font-size:14px; margin-bottom:12px; }
.notice { border-left:2px solid var(--accent); background:var(--soft); padding:10px 12px; font-size:14px; }
.ratio-row { display:grid; grid-template-columns:85px minmax(0,1fr) 63px; gap:9px; align-items:center; margin:7px 0; font-size:14px; }
.ratio-row strong { text-align:right; font:600 14px var(--mono); }
.track,.similarity-track { background:#233d51; height:7px; overflow:hidden; border-radius:2px; }
.fill,.similarity-track>span { height:100%; }
.theme { font-weight:800; color:var(--accent); margin:0 0 8px; }
.interpretation { margin-bottom:12px; }
.interpretation-panel { max-width:100%; }
details { border-top:1px solid var(--line); padding-top:10px; margin-top:12px; }
summary { cursor:pointer; font-size:14px; font-weight:700; }
.legend,.compare-key { display:flex; gap:6px 14px; flex-wrap:wrap; margin:10px 0; color:var(--muted); font-size:12px; }
.legend span,.compare-key span,.common-emotions>span { display:inline-flex; gap:6px; align-items:center; }
.dot { display:inline-block; width:7px; height:7px; border-radius:50%; flex:none; }
.chart { display:block; width:100%; height:auto; overflow:visible; }
.chart text { fill:var(--ink); font:12px "Malgun Gothic",sans-serif; }
.radar-chart { max-height:286px; }
.radar-chart .radar-tick,.map-chart text { font:11px var(--mono), "Malgun Gothic",sans-serif; fill:var(--muted); }
.radar-panel .compare-key { margin-top:0; }
.radar-panel .small { margin-bottom:0; }
.sample-line { display:inline-block; width:21px; border-top:2px solid var(--accent); }
.sample-line.dashed { border-color:var(--amber); border-top-style:dashed; }
.table-scroll { overflow:auto; max-width:100%; }
table { border-collapse:collapse; width:100%; font-size:13px; }
th,td { padding:9px 8px; text-align:left; vertical-align:top; border-bottom:1px solid var(--line); }
th { background:#11293b; font-weight:700; }
.n { font-family:var(--mono); }
.line-table td:nth-child(2) { min-width:160px; }
.line-table td:last-child { min-width:138px; }
.hit { white-space:nowrap; display:inline-block; margin:2px 6px 2px 0; font-size:12px; }
.section-heading { display:flex; justify-content:space-between; align-items:flex-start; gap:12px; margin-bottom:12px; }
.section-heading h2 { margin:0; }
.section-heading>.small { flex:none; }
.recommendations { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px; }
.recommendation { display:flex; flex-direction:column; align-items:stretch; border:1px solid var(--line); border-left:2px solid #3186a7; background:#091827; padding:13px; text-align:left; color:var(--ink); min-width:0; }
.recommendation:hover { border-color:var(--accent); background:var(--soft); }
.recommendation strong { font-size:18px; }
.recommendation-rank,.recommendation-theme { font-size:13px; color:var(--muted); }
.recommendation-theme { margin:9px 0; flex:1; }
.similarity { color:var(--accent); font:700 15px var(--mono); margin-bottom:8px; }
.similarity-track>span { display:block; background:var(--accent); }
.common-emotions { display:flex; gap:6px 10px; flex-wrap:wrap; margin-top:10px; color:var(--muted); font-size:12px; }
.comparison-grid { grid-template-columns:1fr; }
.map-chart { max-height:460px; min-width:520px; }
.map-chart a:hover text,.map-chart a:focus text { fill:var(--accent); text-decoration:underline; }
.text-link,.heatmap button { color:var(--accent); background:none; text-align:left; padding:0; border:0; }
.heatmap { min-width:670px; }
.heatmap td { text-align:center; border:2px solid var(--card); font-family:var(--mono); }
.heatmap th:first-child { position:sticky; left:0; z-index:1; min-width:120px; }
.heatmap th { white-space:nowrap; }
.heatmap .selected { outline:1px solid var(--accent); outline-offset:-1px; }
.form { display:grid; gap:10px; }
.form label { font-size:14px; font-weight:700; }
.form input,.form textarea { border:1px solid var(--line); background:#071521; border-radius:3px; padding:9px; width:100%; color:var(--ink); }
.form textarea { min-height:170px; resize:vertical; }
.primary { justify-self:start; border:1px solid var(--accent); background:var(--soft); color:var(--accent); padding:9px 16px; font-weight:700; }
.status { color:var(--amber); font-size:14px; }
.definition { padding:10px 0; border-bottom:1px solid var(--line); }
.term-list { font-size:13px; color:var(--muted); }
footer { border-top:1px solid var(--line); padding:16px 24px; color:var(--muted); font-size:12px; }
blockquote { margin:12px 0; padding-left:10px; border-left:2px solid var(--amber); font-family:"Batang",serif; }
@media(max-width:970px) {
  .layout { grid-template-columns:160px minmax(0,1fr); gap:14px; }
  .card { padding:15px; }
  .reading-grid { grid-template-columns:1fr; gap:0; }
}
@media(max-width:720px) {
  header { display:block; padding:12px 15px; }
  nav { margin-top:10px; gap:3px; }
  nav button { padding:6px 8px; }
  .layout { display:block; padding:12px 12px 22px; }
  aside { position:static; margin-bottom:15px; padding:8px; }
  .poem-list { flex-direction:row; max-height:none; }
  .poem-choice { min-width:116px; flex:none; border:1px solid var(--line); }
  .side-note { display:none; }
  .scan-grid,.recommendations { grid-template-columns:1fr; gap:0; }
  .recommendations { gap:9px; }
  .scan-intro { align-items:flex-start; flex-wrap:wrap; }
  .scan-metrics div { padding-left:8px; }
  .radar-chart { max-height:none; }
}
'''

ENGINE_JS = r'''/* 사전·분석·추천 계산. DOM을 사용하지 않아 Node에서도 검증할 수 있다. */
const EMOTIONS = [
  {k:"longing",name:"그리움",def:"멀어진 사람·장소·시간을 다시 만나고 싶어 하는 마음.",color:"#e3a377"},
  {k:"sadness",name:"슬픔",def:"상실과 이별을 겪으며 아프고 서러운 마음.",color:"#80b2ff"},
  {k:"loneliness",name:"고독",def:"타인과 떨어져 홀로 남았다고 느끼는 마음.",color:"#bd9dff"},
  {k:"love",name:"사랑",def:"대상을 아끼고 보살피며 함께하고 싶은 마음.",color:"#f690bd"},
  {k:"hope",name:"희망",def:"다가올 변화와 회복을 기대하는 마음.",color:"#9cdb83"},
  {k:"resolve",name:"의지",def:"어려움 속에서도 선택한 삶과 행동을 지키려는 마음.",color:"#ffd279"},
  {k:"calm",name:"평온",def:"자연과 일상에서 안정과 고요함을 느끼는 마음.",color:"#5fdec2"},
  {k:"anger",name:"저항·분노",def:"억압·부당함·미움의 대상에 맞서거나 거부하는 마음.",color:"#ff827b"}
];

// 독자적으로 작성한 사전. 범주별 16개 이상과 원문 한자·옛 표기의 별칭을 사용한다.
const LEX = {
  longing:["그리워","그리운","그립","그리움","그리웠","추억","고향","옛날","어머니","어머님","엄마","보고 싶","못 잊","못잊","기다리","기다림","追憶","憧憬"],
  sadness:["슬프","슬픈","슬퍼","눈물","설움","서러","이별","죽","울음","울고","우는","울며","울리","잃","상처","괴로"],
  loneliness:["외롭","외로운","외로움","외로워","홀로","혼자","쓸쓸","고독","적막","빈 방","빈집","아무도","떠나","멀리","버려","외딴"],
  love:["사랑","님","그대","당신","정다운","다정","입맞춤","포옹","품에","껴안","곱게","고이","헌신","애정","연인","진달래꽃","임은","임을","임의","임이","임과","임께","임에게"],
  hope:["봄","새로운","새날","내일","피어나","피는","새벽","희망","꿈","기쁨","기뻐","웃음","웃는","해방","밝아","꽃피","來日"],
  resolve:["걸어가","가야","살자","살리","굳게","참아","견디","지키","다짐","하리라","하리","가노라","부끄럼","부끄러","양심","마침내"],
  calm:["고요","맑","푸른","파란","하늘","바람","달빛","별빛","산","강","물결","햇빛","평화","향기","풀","구름"],
  anger:["미워","미움","미웠","원망","분노","역겨","빼앗","빼았","짓밟","즈려밟","거부","저항","노여","성난","원수","싸우","미워저"]
};
const WORD_EMOTION = new Map();
for (const emotion of EMOTIONS) {
  for (const word of LEX[emotion.k]) WORD_EMOTION.set(word, emotion.k);
}
const escapeRegex = text => text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const pattern = [...WORD_EMOTION.keys()].sort((a,b)=>b.length-a.length).map(escapeRegex).join("|");

function analyzePoem(poem) {
  const totals = EMOTIONS.map(()=>0);
  let no=0;
  const lines = poem.text.split(/\r?\n/).map(raw=>raw.trim()).filter(Boolean).map(text=>{
    const counts=EMOTIONS.map(()=>0);
    const tokens=[];
    const regex=new RegExp(pattern,"gu");
    for (const match of text.matchAll(regex)) {
      const k=WORD_EMOTION.get(match[0]);
      const index=EMOTIONS.findIndex(e=>e.k===k);
      counts[index]++;
      totals[index]++;
      tokens.push({start:match.index,end:match.index+match[0].length,word:match[0],k});
    }
    return {no:++no,text,counts,hits:tokens.map(t=>t.word),tokens};
  });
  const total=totals.reduce((a,b)=>a+b,0);
  const vec=totals.map(n=>total?n/total:0);
  const max=Math.max(...vec);
  const dominant=total?EMOTIONS[vec.indexOf(max)].k:null;
  return {id:poem.id,vec,totals,total,dominant,lines,method:"lexicon"};
}

function percentages(vec) {
  if (!vec.some(Boolean)) return vec.map(()=>0);
  // 0.1% 단위의 나머지를 배분해 표시값도 정확히 100%가 되게 한다.
  const scaled=vec.map(v=>v*1000);
  const units=scaled.map(Math.floor);
  let remainder=1000-units.reduce((a,b)=>a+b,0);
  const order=scaled.map((v,i)=>({i,r:v-units[i]})).sort((a,b)=>b.r-a.r||a.i-b.i);
  for(let n=0;n<remainder;n++) units[order[n%order.length].i]++;
  return units.map(n=>n/10);
}

function cosine(a,b) {
  const normA=Math.hypot(...a), normB=Math.hypot(...b);
  if(!normA||!normB) return 0;
  return Math.max(0,Math.min(1,a.reduce((sum,v,i)=>sum+v*b[i],0)/(normA*normB)));
}

function recommend(result,poems,results) {
  if(!result.total) return [];
  return poems.filter(p=>p.id!==result.id&&results[p.id].total)
    .map(p=>({poem:p,similarity:cosine(result.vec,results[p.id].vec)}))
    .sort((a,b)=>b.similarity-a.similarity||a.poem.id.localeCompare(b.poem.id)).slice(0,3);
}

// 공분산 행렬의 대칭성을 이용한 Jacobi 고유분해로 두 주성분을 구한다.
// 사전 빈도 비율을 평균 중심화하며, 축의 부호는 가장 큰 적재값이 양수가 되게 고정한다.
function principalComponents(vectors) {
  if(!vectors.length) return {points:[],axes:[],explained:[]};
  const dimensions=vectors[0].length;
  const mean=Array.from({length:dimensions},(_,i)=>vectors.reduce((sum,row)=>sum+row[i],0)/vectors.length);
  const centered=vectors.map(row=>row.map((v,i)=>v-mean[i]));
  const matrix=Array.from({length:dimensions},(_,i)=>Array.from({length:dimensions},(_,j)=>
    centered.reduce((sum,row)=>sum+row[i]*row[j],0)/Math.max(1,vectors.length-1)));
  const basis=Array.from({length:dimensions},(_,i)=>Array.from({length:dimensions},(_,j)=>i===j?1:0));
  for(let iteration=0;iteration<dimensions*dimensions*60;iteration++) {
    let p=0,q=1,largest=0;
    for(let i=0;i<dimensions;i++) for(let j=i+1;j<dimensions;j++) {
      if(Math.abs(matrix[i][j])>largest) {largest=Math.abs(matrix[i][j]);p=i;q=j;}
    }
    if(largest<1e-13) break;
    const angle=0.5*Math.atan2(2*matrix[p][q],matrix[q][q]-matrix[p][p]);
    const c=Math.cos(angle),s=Math.sin(angle);
    const pp=matrix[p][p],qq=matrix[q][q],pq=matrix[p][q];
    for(let k=0;k<dimensions;k++) if(k!==p&&k!==q) {
      const kp=matrix[k][p],kq=matrix[k][q];
      matrix[k][p]=matrix[p][k]=c*kp-s*kq;
      matrix[k][q]=matrix[q][k]=s*kp+c*kq;
    }
    matrix[p][p]=c*c*pp-2*s*c*pq+s*s*qq;
    matrix[q][q]=s*s*pp+2*s*c*pq+c*c*qq;
    matrix[p][q]=matrix[q][p]=0;
    for(let k=0;k<dimensions;k++) {
      const kp=basis[k][p],kq=basis[k][q];
      basis[k][p]=c*kp-s*kq;basis[k][q]=s*kp+c*kq;
    }
  }
  const order=Array.from({length:dimensions},(_,i)=>i).sort((a,b)=>matrix[b][b]-matrix[a][a]||a-b);
  const variance=order.reduce((sum,i)=>sum+Math.max(0,matrix[i][i]),0);
  const axes=order.slice(0,2).map(i=>{
    const axis=basis.map(row=>row[i]);
    const largest=axis.reduce((best,v,k)=>Math.abs(v)>Math.abs(axis[best])?k:best,0);
    return axis.map(v=>v*(axis[largest]<0?-1:1));
  });
  return {
    points:centered.map(row=>axes.map(axis=>row.reduce((sum,v,i)=>sum+v*axis[i],0))),
    axes,mean,
    explained:order.slice(0,2).map(i=>variance>1e-13?Math.max(0,matrix[i][i])/variance:0)
  };
}
'''

APP_JS = r'''const DATA=JSON.parse(document.getElementById("dataset").textContent);
const POEMS=DATA.poems;
const RESULTS=Object.fromEntries(POEMS.map(p=>[p.id,analyzePoem(p)]));
const EMO=Object.fromEntries(EMOTIONS.map(e=>[e.k,e]));
const main=document.getElementById("main");
let selected=POEMS[0].id;
let tab="read";
let customPoem=null;

function esc(value) {
  return String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function legend() {
  return '<div class="legend">'+EMOTIONS.map(e=>'<span><i class="dot" style="background:'+e.color+'"></i>'+e.name+'</span>').join("")+'</div>';
}
function renderList() {
  document.getElementById("poem-list").innerHTML=POEMS.map(p=>{
    const result=RESULTS[p.id], tone=EMO[result.dominant];
    return '<button class="poem-choice" data-poem="'+esc(p.id)+'" aria-current="'+(selected===p.id)+'"><strong><i class="dot" style="background:'+(tone?tone.color:"#879489")+'"></i> '+esc(p.title)+'</strong><span>'+esc(p.poet)+' · '+esc(p.year)+'</span></button>';
  }).join("");
}
function highlightLine(text) {
  const result=analyzePoem({id:"line",text});
  let at=0, html="";
  for(const token of result.lines[0]?.tokens||[]) {
    html+=esc(text.slice(at,token.start))+'<mark style="--tone:'+EMO[token.k].color+'" title="'+EMO[token.k].name+'">'+esc(token.word)+'</mark>';
    at=token.end;
  }
  return html+esc(text.slice(at));
}
function ratioBars(result) {
  const per=percentages(result.vec);
  if(!result.total) return '<p class="notice">감지된 시어가 없습니다. 다른 표현을 입력하거나 분석 방법의 사전을 확인해 주세요.</p>';
  return EMOTIONS.map((e,i)=>'<div class="ratio-row"><span>'+e.name+'</span><div class="track"><div class="fill" style="width:'+per[i]+'%;background:'+e.color+'"></div></div><strong>'+per[i].toFixed(1)+'%</strong></div>').join("");
}
function dominantLabel(result) {
  if(!result.total) return "감지 없음";
  const peak=Math.max(...result.vec);
  return EMOTIONS.filter((e,i)=>Math.abs(result.vec[i]-peak)<1e-12).map(e=>e.name).join(" · ");
}
function sourceBlock(p) {
  return '<div class="source">'+esc(p.source)+'<br><a href="'+esc(p.sourceUrl)+'" target="_blank" rel="noopener noreferrer">본문 출처 열기</a> · <a href="'+esc(p.deathSource)+'" target="_blank" rel="noopener noreferrer">시인 사망 연도 확인</a><br>'+esc(p.editionNote||"")+'</div>';
}

function radar(result) {
  const first=recommend(result,POEMS,RESULTS)[0];
  const other=first?RESULTS[first.poem.id]:null;
  const maximum=Math.max(0.25,Math.ceil(Math.max(...result.vec,...(other?other.vec:[]))*4)/4);
  const cx=210,cy=155,r=102;
  const point=(i,ratio)=>[cx+Math.sin(i*Math.PI/4)*r*ratio,cy-Math.cos(i*Math.PI/4)*r*ratio];
  let svg='<svg class="chart radar-chart" viewBox="0 0 420 310" role="img" aria-label="선택한 시와 추천 1위 시의 감정 비율을 비교한 레이더 차트">'+
    '<defs><radialGradient id="radar-glow"><stop stop-color="#2acbf0" stop-opacity=".16"/><stop offset="1" stop-color="#2acbf0" stop-opacity="0"/></radialGradient></defs>'+
    '<circle cx="210" cy="155" r="125" fill="url(#radar-glow)"/><circle cx="210" cy="155" r="115" fill="none" stroke="var(--line)" stroke-dasharray="1 5"/>'+
    '<circle cx="210" cy="155" r="110" fill="none" stroke="var(--accent)" stroke-opacity=".55" stroke-width="2" stroke-dasharray="56 117" transform="rotate(-15 210 155)"/>';
  for(const level of [0.25,0.5,0.75,1]) {
    svg+='<circle cx="'+cx+'" cy="'+cy+'" r="'+(r*level)+'" fill="none" stroke="var(--line)"/><text class="radar-tick" x="218" y="'+(cy-r*level+10)+'">'+(level*maximum*100).toFixed(1)+'%</text>';
  }
  EMOTIONS.forEach((e,i)=>{
    const p=point(i,1),label=point(i,1.35);
    svg+='<line x1="'+cx+'" y1="'+cy+'" x2="'+p[0]+'" y2="'+p[1]+'" stroke="var(--line)"/><circle cx="'+p[0]+'" cy="'+p[1]+'" r="3" fill="'+e.color+'"/><text x="'+label[0]+'" y="'+label[1]+'" text-anchor="middle" dominant-baseline="middle">'+e.name+'</text>';
  });
  if(other) svg+='<polygon points="'+other.vec.map((v,i)=>point(i,v/maximum).join(",")).join(" ")+'" fill="none" stroke="var(--amber)" stroke-width="2" stroke-dasharray="5 4"/>';
  svg+='<polygon points="'+result.vec.map((v,i)=>point(i,v/maximum).join(",")).join(" ")+'" fill="#64e0ff26" stroke="var(--accent)" stroke-width="2.5"/>';
  result.vec.forEach((v,i)=>{
    const p=point(i,v/maximum);
    svg+='<circle cx="'+p[0]+'" cy="'+p[1]+'" r="3" fill="var(--accent)"><title>'+EMOTIONS[i].name+' '+(v*100).toFixed(1)+'%</title></circle>';
  });
  return svg+'</svg><div class="compare-key"><span><i class="sample-line"></i>선택 작품</span>'+(first?'<span><i class="sample-line dashed"></i>추천 1위 · '+esc(first.poem.title)+'</span>':"")+'</div><p class="small">바깥 눈금 '+(maximum*100).toFixed(0)+'% · 두 작품에 같은 눈금을 적용합니다.</p>';
}
function flowChart(result) {
  const max=Math.max(1,...result.lines.map(l=>l.counts.reduce((a,b)=>a+b,0)));
  const plotWidth=Math.max(310,result.lines.length*29);
  const width=plotWidth+56,height=205,top=18,base=164;
  let svg='<div class="table-scroll"><svg class="chart" style="min-width:'+width+'px" viewBox="0 0 '+width+' '+height+'" role="img" aria-label="가로축은 행 번호, 세로축은 감지된 시어 개수인 누적 막대 그래프">';
  for(let n=0;n<=max;n++) {
    const y=base-(base-top)*n/max;
    svg+='<line x1="35" x2="'+(width-10)+'" y1="'+y+'" y2="'+y+'" stroke="var(--line)"/><text x="25" y="'+(y+4)+'" text-anchor="end">'+n+'</text>';
  }
  const step=plotWidth/Math.max(1,result.lines.length);
  result.lines.forEach((line,i)=>{
    let y=base;
    line.counts.forEach((count,j)=>{
      const h=(base-top)*count/max;
      y-=h;
      svg+='<rect x="'+(40+i*step)+'" y="'+y+'" width="'+Math.max(3,step-5)+'" height="'+h+'" fill="'+EMOTIONS[j].color+'"><title>'+esc(line.no+'행 '+line.text+' / '+EMOTIONS[j].name+' '+count+'개 / '+line.hits.join(", "))+'</title></rect>';
    });
    if(result.lines.length<=25||i%5===0) svg+='<text x="'+(40+i*step+step/2-2)+'" y="181" text-anchor="middle">'+line.no+'</text>';
  });
  return svg+'<text x="5" y="11">개</text><text x="'+(width-20)+'" y="199">행</text></svg></div>';
}
function lineTable(result) {
  return '<details><summary>행별 원문과 감지 근거 '+result.lines.length+'행</summary><div class="table-scroll"><table class="line-table"><thead><tr><th scope="col">행</th><th scope="col">원문</th><th scope="col">감정 · 근거</th></tr></thead><tbody>'+result.lines.map(line=>'<tr><td class="n">'+line.no+'</td><td>'+highlightLine(line.text)+'</td><td>'+(line.tokens.map(t=>'<span class="hit" style="color:'+EMO[t.k].color+'">'+esc(t.word)+' → '+EMO[t.k].name+'</span>').join("")||'<span class="muted">감지 없음</span>')+'</td></tr>').join("")+'</tbody></table></div></details>';
}

function recommendations(result) {
  const items=recommend(result,POEMS,RESULTS);
  return '<section class="card recommendation-section"><div class="section-heading"><div><p class="eyebrow">정서로 이어 읽기</p><h2>비슷한 감성의 시</h2></div><span class="small">코사인 유사도 기준</span></div>'+
    (items.length?'<div class="recommendations">'+items.map((item,rank)=>{
      const other=RESULTS[item.poem.id];
      const common=EMOTIONS.map((e,i)=>({name:e.name,color:e.color,shared:Math.min(result.vec[i],other.vec[i])}))
        .filter(e=>e.shared>0).sort((a,b)=>b.shared-a.shared).slice(0,2);
      return '<button class="recommendation" data-poem="'+esc(item.poem.id)+'"><span class="recommendation-rank">함께 읽을 작품 '+(rank+1)+'</span><strong>'+esc(item.poem.title)+'</strong><span class="small">'+esc(item.poem.poet)+'</span><p class="recommendation-theme">'+esc(item.poem.theme)+'</p><span class="similarity">유사도 '+(item.similarity*100).toFixed(1)+'%</span><span class="similarity-track"><span style="width:'+(item.similarity*100)+'%"></span></span><span class="common-emotions">'+common.map(e=>'<span><i class="dot" style="background:'+e.color+'"></i>'+e.name+'</span>').join("")+'</span></button>';
    }).join("")+'</div>':'<p class="notice">감정 표현이 감지되면 유사한 시를 추천합니다.</p>')+'</section>';
}

const PCA=principalComponents(POEMS.map(p=>RESULTS[p.id].vec));
function axisDescription(axis) {
  const ordered=axis.map((value,i)=>({name:EMOTIONS[i].name,value})).sort((a,b)=>a.value-b.value);
  const negative=ordered.filter(x=>x.value< -0.05).slice(0,2).map(x=>x.name).join("·")||"약한 대비";
  const positive=ordered.filter(x=>x.value>0.05).slice(-2).reverse().map(x=>x.name).join("·")||"약한 대비";
  return {negative,positive};
}
function emotionMap() {
  const current=POEMS.findIndex(p=>p.id===selected);
  const result=RESULTS[selected];
  const recs=recommend(result,POEMS,RESULTS);
  const names=[axisDescription(PCA.axes[0]),axisDescription(PCA.axes[1])];
  const extent=[0,1].map(d=>Math.max(0.01,...PCA.points.map(p=>Math.abs(p[d])))*1.2);
  const xy=point=>[285+point[0]/extent[0]*220,190-point[1]/extent[1]*125];
  let svg='<svg class="chart map-chart" viewBox="0 0 570 395" role="img" aria-label="15편의 감정 비율을 두 주성분으로 투영한 감성 지도">';
  svg+='<rect x="54" y="56" width="462" height="270" rx="9" fill="#0b2133" stroke="var(--line)"/><path d="M54 190H516M285 56V326" stroke="#43677d" stroke-dasharray="4 4"/>';
  for(const item of recs) {
    const index=POEMS.findIndex(p=>p.id===item.poem.id);
    const a=xy(PCA.points[current]),b=xy(PCA.points[index]);
    svg+='<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+b[0]+'" y2="'+b[1]+'" stroke="var(--accent)" stroke-opacity=".35" stroke-width="2"/>';
  }
  // 밀집된 좌표의 작품명은 양쪽 여백에 정렬하고 연결선으로 대응시킨다.
  const labelPositions=new Map();
  const ordered=POEMS.map((p,i)=>({i,point:xy(PCA.points[i])})).sort((a,b)=>a.point[0]-b.point[0]);
  [ordered.slice(0,8),ordered.slice(8)].forEach((group,side)=>{
    group.sort((a,b)=>a.point[1]-b.point[1]);
    group.forEach((item,j)=>labelPositions.set(item.i,{x:side?550:20,y:72+j*30,side}));
  });
  POEMS.forEach((p,i)=>{
    const point=xy(PCA.points[i]),tone=EMO[RESULTS[p.id].dominant].color,active=p.id===selected;
    const label=labelPositions.get(i),edge=label.side?440:130;
    svg+='<a href="#main" data-poem="'+esc(p.id)+'" aria-label="'+esc(p.title)+' 분석 보기"><path d="M'+point[0]+' '+point[1]+' L'+edge+' '+(label.y-4)+'" fill="none" stroke="'+tone+'" stroke-opacity=".3"/><circle cx="'+point[0]+'" cy="'+point[1]+'" r="'+(active?9:6)+'" fill="'+tone+'" stroke="'+(active?'#bdf3ff':'#0b1c2c')+'" stroke-width="'+(active?2.5:1.5)+'"><title>'+esc(p.title+' · '+p.poet)+'</title></circle><text x="'+label.x+'" y="'+label.y+'" text-anchor="'+(label.side?'end':'start')+'" style="font-weight:'+(active?800:400)+'">'+esc(p.title)+'</text></a>';
  });
  svg+='<text x="54" y="351">← '+esc(names[0].negative)+'</text><text x="516" y="351" text-anchor="end">'+esc(names[0].positive)+' →</text><text x="285" y="26" text-anchor="middle">↑ '+esc(names[1].positive)+'</text><text x="285" y="379" text-anchor="middle">↓ '+esc(names[1].negative)+'</text></svg>';
    return '<section class="card"><div class="section-heading"><div><p class="eyebrow">15편의 감정 좌표</p><h2>감성 지도</h2></div><span class="small">PCA</span></div><div class="table-scroll">'+svg+'</div>'+
    '<p class="small">첫째 축 '+(PCA.explained[0]*100).toFixed(1)+'% · 둘째 축 '+(PCA.explained[1]*100).toFixed(1)+'% 설명력. 선은 선택 작품과 추천 3편을 잇습니다.</p><p class="small">가까운 점은 두 축에서 정서 구성이 비슷합니다. 추천 순위는 원래 8차원 벡터에서 계산합니다.</p><details><summary>축의 적재값과 작품 좌표 보기</summary><div class="table-scroll"><table><thead><tr><th>감정</th><th>첫째 축</th><th>둘째 축</th></tr></thead><tbody>'+EMOTIONS.map((e,i)=>'<tr><th>'+e.name+'</th><td>'+PCA.axes[0][i].toFixed(3)+'</td><td>'+PCA.axes[1][i].toFixed(3)+'</td></tr>').join("")+'</tbody></table><table><thead><tr><th>작품</th><th>첫째 좌표</th><th>둘째 좌표</th></tr></thead><tbody>'+POEMS.map((p,i)=>'<tr><th><button class="text-link" data-poem="'+esc(p.id)+'">'+esc(p.title)+'</button></th><td>'+PCA.points[i][0].toFixed(3)+'</td><td>'+PCA.points[i][1].toFixed(3)+'</td></tr>').join("")+'</tbody></table></div></details></section>';
}
function heatmap() {
  return '<section class="card"><div class="section-heading"><div><p class="eyebrow">작품별 정서 비율</p><h2>전체 비교</h2></div><span class="small">단위 %</span></div><p class="section-description">밝은 칸일수록 해당 감정의 비중이 큽니다. 작품명을 누르면 상세 분석으로 이동합니다.</p><div class="table-scroll"><table class="heatmap"><thead><tr><th scope="col">작품 · 시인</th>'+EMOTIONS.map(e=>'<th scope="col"><i class="dot" style="background:'+e.color+'"></i> '+e.name+'</th>').join("")+'</tr></thead><tbody>'+POEMS.map(p=>{
    const per=percentages(RESULTS[p.id].vec);
    return '<tr class="'+(selected===p.id?'selected':'')+'"><th scope="row"><button data-poem="'+esc(p.id)+'">'+esc(p.title)+'<br><span class="small">'+esc(p.poet)+'</span></button></th>'+per.map(v=>'<td style="background:rgba(59,186,221,'+(0.03+0.88*v/100)+');color:'+(v>=55?'#061624':'#e2f4ff')+'">'+v.toFixed(1)+'</td>').join("")+'</tr>';
  }).join("")+'</tbody></table></div></section>';
}
function comparisonSections() {
  return '<div class="comparison-grid">'+emotionMap()+heatmap()+'</div>';
}
function diagram(p,result) {
  const words=new Map();
  for(const line of result.lines) for(const token of line.tokens) {
    const id=token.word+"|"+token.k;
    const old=words.get(id)||{word:token.word,k:token.k,count:0};
    old.count++;words.set(id,old);
  }
  const top=[...words.values()].sort((a,b)=>b.count-a.count).slice(0,8);
  const active=EMOTIONS.filter((e,i)=>result.totals[i]);
  const height=Math.max(220,top.length*36+50);
  const pos=new Map(active.map((e,i)=>[e.k,55+i*(height-75)/Math.max(1,active.length-1)]));
  let svg='<svg class="chart" style="min-width:660px" viewBox="0 0 720 '+height+'" role="img" aria-label="근거 시어에서 감정으로, 감정에서 해석 주제로 이어지는 연결도"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#75aac2"/></marker></defs><text x="12" y="17">시어와 빈도</text><text x="270" y="17">감정과 감지 수</text><text x="535" y="17">해석 주제</text>';
  top.forEach((word,i)=>{
    const y=43+i*36,ey=pos.get(word.k);
    svg+='<path d="M160 '+(y+11)+' C210 '+(y+11)+' 210 '+ey+' 260 '+ey+'" fill="none" stroke="'+EMO[word.k].color+'" stroke-opacity=".55" marker-end="url(#arrow)"/><rect x="10" y="'+y+'" width="150" height="25" rx="4" fill="#173449"/><text x="20" y="'+(y+17)+'">'+esc(word.word)+' × '+word.count+'</text>';
  });
  active.forEach(e=>{
    const y=pos.get(e.k),index=EMOTIONS.findIndex(x=>x.k===e.k);
    svg+='<path d="M405 '+y+' C470 '+y+' 465 '+height/2+' 530 '+height/2+'" fill="none" stroke="'+e.color+'" stroke-opacity=".5" marker-end="url(#arrow)"/><rect x="265" y="'+(y-13)+'" width="140" height="26" rx="4" fill="'+e.color+'22"/><text x="277" y="'+(y+4)+'">'+e.name+' · '+result.totals[index]+'개</text>';
  });
  svg+='<rect x="535" y="'+(height/2-46)+'" width="175" height="92" rx="8" fill="#173449"/>';
  const themeLines=p.theme.match(/.{1,11}/gu)||[];
  themeLines.slice(0,4).forEach((line,i)=>{svg+='<text x="548" y="'+(height/2-20+i*17)+'">'+esc(line)+'</text>';});
  return '<section class="card"><h2>시어에서 주제까지</h2><div class="table-scroll">'+svg+'</svg></div><p class="small">최빈 시어 최대 8개를 연결합니다. 시어·감정은 사전으로 계산하고, 주제는 작품을 읽고 작성한 해석입니다.</p></section>';
}
function analysisSections(p,result,custom=false) {
  const poemHtml=p.text.split(/\r?\n/).map(line=>highlightLine(line.trim())).join("\n");
  const per=percentages(result.vec), peak=Math.max(...per);
  return '<div class="intro scan-intro"><div><h1>'+esc(p.title)+'</h1><p class="meta">'+esc(p.poet)+(custom?'':' · 발표 '+esc(p.year)+' · 시인 사망 '+p.poetDeath+'년')+'</p></div>'+
    '<dl class="scan-metrics"><div><dt>분석 행</dt><dd>'+result.lines.length+'</dd></div><div><dt>감지 시어</dt><dd>'+result.total+'</dd></div></dl></div>'+
    '<div class="top-grid scan-grid"><section class="card radar-panel"><h2>감정 레이더</h2>'+radar(result)+'</section>'+
    '<section class="card ratios-panel"><h2>감정 비율</h2><p class="small dominant-caption">지배 정서</p><div class="dominant">'+dominantLabel(result)+'</div><p class="small">'+(result.total?'최다 감지 비율 '+peak.toFixed(1)+'%':'사전과 일치하는 표현이 없습니다.')+'</p>'+ratioBars(result)+'</section></div>'+
    '<div class="top-grid reading-grid"><section class="card"><h2>시 전문</h2><div class="poem-scroll"><div class="poem-body">'+poemHtml+'</div></div>'+legend()+(custom?'':sourceBlock(p))+'</section>'+
    '<section class="card"><h2>행별 감정 흐름</h2><p class="section-description">막대를 가리키거나 아래 표를 펼쳐 감지된 시어를 확인하세요.</p>'+flowChart(result)+legend()+lineTable(result)+'</section></div>'+
    '<section class="card interpretation-panel"><h2>작품 해석</h2>'+
    '<p class="theme">'+esc(p.theme)+'</p><p class="interpretation">'+esc(p.interp)+'</p>'+(p.key?'<blockquote>'+esc(p.key)+'</blockquote>':"")+
    '<p class="small">'+esc(p.speaker||"")+'<br>'+esc(p.devices||"")+'</p><p class="small">'+(custom?'입력한 시의 해석을 직접 작성해 보세요.':'해석은 AI 도움으로 작성한 초안이며, 제출자가 직접 검토하고 수정해야 합니다.')+'</p></section>'+
    (custom?'':diagram(p,result))+recommendations(result)+(custom?'':comparisonSections());
}
function renderRead() {
  const p=POEMS.find(p=>p.id===selected);
  main.innerHTML=analysisSections(p,RESULTS[p.id]);
}
function renderCompare() {
  main.innerHTML='<div class="intro"><div><p class="eyebrow">감정으로 나란히 읽기</p><h1>열다섯 편의 거리</h1><p class="meta">감성 지도에서 위치를, 비교표에서 정확한 비율을 확인하세요.</p></div></div>'+comparisonSections();
}
function renderCustom() {
  main.innerHTML='<div class="intro"><div><p class="eyebrow">같은 사전으로 분석하기</p><h1>내 시 분석</h1><p class="meta">제목과 본문을 입력하면 감정 비율, 행별 분석, 유사 작품을 보여 줍니다.</p></div></div><section class="card"><form class="form" id="custom-form"><label for="custom-title">제목</label><input id="custom-title" maxlength="80" placeholder="제목 없는 시"><label for="custom-text">시 본문</label><textarea id="custom-text" maxlength="12000" placeholder="분석할 시를 입력하세요. 행과 연은 줄바꿈으로 구분합니다."></textarea><button class="primary" type="submit">분석하기</button><div class="status" role="status" id="form-status"></div></form></section><div id="custom-output"></div>';
  if(customPoem) {
    document.getElementById("custom-title").value=customPoem.title;
    document.getElementById("custom-text").value=customPoem.text;
    document.getElementById("custom-output").innerHTML=analysisSections(customPoem,analyzePoem(customPoem),true);
  }
  document.getElementById("custom-form").addEventListener("submit",event=>{
    event.preventDefault();
    const text=document.getElementById("custom-text").value.trim();
    const status=document.getElementById("form-status");
    if(!text) {status.textContent="시 본문을 입력해 주세요.";document.getElementById("custom-text").focus();return;}
    status.textContent="";
    customPoem={id:"custom",title:document.getElementById("custom-title").value.trim()||"제목 없는 시",poet:"직접 입력",text,theme:"감지 표현을 근거로 살펴보기",interp:"같은 감정 사전으로 계산한 결과입니다. 상징·반어·화자의 태도를 함께 읽고 해석을 덧붙여 보세요."};
    document.getElementById("custom-output").innerHTML=analysisSections(customPoem,analyzePoem(customPoem),true);
  });
}
function renderMethod() {
  main.innerHTML='<div class="intro"><div><p class="eyebrow">계산과 해석 사이</p><h1>분석 방법</h1></div></div><section class="card"><h2>8개 감정과 시어 사전</h2><p class="section-description">각 범주에 16개 이상의 시어·어간과 원문 표기 별칭을 독자적으로 작성했습니다. 표현이 길게 겹치면 긴 표현을 먼저 세고, 같은 글자 위치를 중복 집계하지 않습니다.</p>'+EMOTIONS.map(e=>'<div class="definition"><h3 style="color:'+e.color+'">'+e.name+'</h3><p>'+e.def+'</p><div class="term-list">'+LEX[e.k].map(esc).join(" · ")+'</div></div>').join("")+'</section>'+
    '<section class="card"><h2>계산 규칙</h2><p>행별로 감지된 시어를 범주별로 합산합니다. 범주별 감지 수를 전체 감지 수로 나누어 비율을 구합니다. 표시 비율은 0.1% 단위로 나머지를 배분해 합계를 100%로 맞춥니다.</p><p>지배 정서는 비율이 가장 높은 범주이며 동점이면 함께 표시합니다. 감지 시어가 없으면 비율은 모두 0이고 감지 없음으로 안내합니다. 추천은 8개 비율 벡터의 코사인 유사도 순으로 3편을 보여 줍니다.</p><p>감성 지도는 15개 감정 벡터를 평균 중심화한 뒤 공분산 행렬의 고유분해로 상위 두 주성분에 투영합니다. 각 축의 설명력과 감정별 적재값을 함께 공개합니다.</p><p>같은 정규식과 감지 위치를 본문 강조, 행별 표, 차트에 공유합니다. 해석문과 주제는 별도로 작성한 읽기 초안입니다.</p></section>'+
    '<section class="card"><h2>검증과 한계</h2>'+DATA.validation.map(v=>'<div class="definition"><h3>'+esc(v.title)+'</h3><p><strong>계산 관찰</strong> '+esc(v.observation)+'</p><p><strong>다른 읽기</strong> '+esc(v.reading)+'</p><p><strong>원인과 개선</strong> '+esc(v.improvement)+'</p></div>').join("")+'<p class="small">AI 도움으로 작성한 검토용 분석입니다. 학습자가 원문과 결과를 직접 대조한 뒤 해석과 검증 내용을 수정해야 합니다.</p></section>';
}
function render() {
  renderList();
  document.querySelectorAll("nav button").forEach(button=>{
    const active=button.dataset.tab===tab;
    button.classList.toggle("active",active);
    if(active) button.setAttribute("aria-current","page"); else button.removeAttribute("aria-current");
  });
  ({read:renderRead,compare:renderCompare,custom:renderCustom,method:renderMethod}[tab])();
}
document.addEventListener("click",event=>{
  const poemButton=event.target.closest("[data-poem]");
  if(poemButton) {
    event.preventDefault?.();
    selected=poemButton.dataset.poem;tab="read";render();
    main.focus({preventScroll:true});
    if(window.innerWidth<=768 || window.scrollY>240) main.scrollIntoView({block:"start"});
    return;
  }
  const tabButton=event.target.closest("[data-tab]");
  if(tabButton) {tab=tabButton.dataset.tab;render();}
});
render();
'''

PAGE = r'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="한국 시 15편의 감정 표현과 문학적 해석을 함께 읽는 감성컴퓨팅 실습 웹앱">
<title>시의 결 · 감정 분석 콘솔</title>
<style>/*__STYLE__*/</style>
</head>
<body>
<a class="skip" href="#main">본문으로 이동</a>
<header>
  <div class="identity"><span class="brand-core" aria-hidden="true"></span><div><div class="brand">시의 결</div><p class="tagline">한국 시 감정 분석 콘솔</p></div></div>
  <nav aria-label="주요 메뉴">
    <button data-tab="read" class="active" aria-current="page">작품 분석</button>
    <button data-tab="compare">전체 비교</button>
    <button data-tab="custom">내 시 분석</button>
    <button data-tab="method">분석 방법</button>
  </nav>
</header>
<div class="layout">
<aside aria-label="작품 선택">
  <div class="side-title"><h2>수록 작품</h2><span class="small">15편</span></div>
  <div class="poem-list" id="poem-list"></div>
  <p class="side-note">표현의 빈도로 감정을 계산합니다. 같은 시어도 문맥에 따라 다르게 읽힐 수 있습니다.</p>
</aside>
<main id="main" tabindex="-1"></main>
</div>
<footer>윤동주·김소월·한용운·이장희의 시를 읽는 감성컴퓨팅 과제. 본문 출처와 발표 기준은 각 작품 및 README에 표시했습니다. 해석은 AI 도움으로 작성한 검토용 초안입니다.</footer>
<script id="dataset" type="application/json">__DATA__</script>
<script>
/*__ENGINE__*/
/*__APP__*/
</script>
</body>
</html>
'''


def validate_data():
    poems = DATA["poems"]
    if len(poems) != 15 or len({p["id"] for p in poems}) != 15:
        raise ValueError("중복되지 않는 작품 15편이 필요합니다.")
    if sum(p["new"] for p in poems) < 5:
        raise ValueError("예시 앱에 없는 작품이 5편 이상 필요합니다.")
    for poem in poems:
        for field in ("id", "title", "poet", "year", "source", "sourceUrl", "text", "theme", "interp", "deathSource"):
            if not str(poem.get(field, "")).strip():
                raise ValueError(f"{poem.get('id')}의 {field} 정보가 비어 있습니다.")
        if poem["poetDeath"] > 1962:
            raise ValueError(f"{poem['title']}의 시인 사망 연도를 확인하세요.")
        if poem["interp"].count(".") < 3:
            raise ValueError(f"{poem['title']}의 해석은 3문장 이상이어야 합니다.")


def make_readme():
    rows = []
    for poem in DATA["poems"]:
        rows.append(
            f"| {poem['title']} | {poem['poet']} | {poem['year']} | {poem['poetDeath']} | "
            f"{'신규' if poem['new'] else '예시와 중복'} | [{poem['source']}]({poem['sourceUrl']}) |"
        )
    publication = "\n".join(
        f"- **{p['title']}** {p.get('publicationNote', '')} "
        f"[연도 확인]({p['yearSource']}) · [시인 사망 연도 확인]({p['deathSource']})"
        for p in DATA["poems"]
    )
    cases = "\n\n".join(
        f"### {case['title']}\n\n"
        f"- 계산 관찰: {case['observation']}\n"
        f"- 문학적 읽기: {case['reading']}\n"
        f"- 원인과 개선: {case['improvement']}"
        for case in DATA["validation"]
    )
    definitions = "\n".join(
        f"| {e['name']} | {e['def']} |"
        for e in DATA["emotions"]
    )
    dictionary = "\n".join(
        f"- {e['name']} ({len(DATA['lexicon'][e['k']])}개): "
        + ", ".join(DATA["lexicon"][e["k"]])
        for e in DATA["emotions"]
    )
    return """# 시의 결 — 한국 시 15편 감정 분석

## 웹앱 주소와 실행

**현재 배포 상태 — 로컬 생성 완료, GitHub Pages 미배포.**
아래 절차로 본인 계정에 올린 후 실제 웹앱 주소와 저장소 주소를 여기에 기록하세요.
주소 형식은 https://계정이름.github.io/저장소이름/ 입니다.

- 로컬에서는 index.html을 브라우저로 열면 됩니다.
- Python 원본은 analysis/과제.py에 있습니다. Python 표준 라이브러리만 사용합니다.
- 작품 선택, 본문 감지 시어 강조, 비율, 해석, 행별 표·차트가 함께 바뀝니다.
- 전체 비교 메뉴에서 15편의 히트맵을 볼 수 있습니다.
- 내 시 분석에서는 제목과 본문을 넣고 같은 사전으로 분석합니다.
- 감지 시어가 없으면 0%와 안내 문구가 표시됩니다.
- 해석 및 검증은 AI 도움으로 작성한 초안입니다. 과제지시서에 따라 제출자가
  원문·계산 결과를 확인하고 자신의 말로 검토·수정한 뒤 제출해야 합니다.

## 수록 작품

예시 앱 10편의 목록과 대조해 신규 작품은 """ + str(sum(p["new"] for p in DATA["poems"])) + """편입니다.
발표 연도는 창작일과 구분합니다. 한자·옛 표기는 출처의 전사본을 따릅니다.

| 제목 | 시인 | 발표 연도 | 시인 사망 | 예시 앱과 비교 | 본문 출처 |
| --- | --- | --- | --- | --- | --- |
""" + "\n".join(rows) + """

### 연도 확인 근거

""" + publication + """

## 감정 범주와 분석 방법

| 감정 범주 | 정의 |
| --- | --- |
""" + definitions + """

### 직접 작성한 감정 사전

""" + dictionary + """

전체 사전은 웹앱의 '분석 방법' 메뉴 및 과제.py의 EMOTIONS, LEX에도 공개했습니다.
범주별 16개 이상을 독자적으로 작성했습니다.
감정 사전은 예시 앱의 사전을 복사하지 않고 새로 구성했습니다.

1. 원문을 행으로 나누고 빈 행을 연 구분으로만 사용합니다.
2. 전체 시어를 길이 내림차순으로 정렬해 하나의 정규식을 만듭니다.
3. 각 위치에서 먼저 일치한 긴 시어만 세어 중복 계산을 피합니다.
4. 범주 비율 = 해당 범주의 감지 수 / 전체 감지 수입니다.
5. 동점인 지배 정서는 함께 표시합니다. 비율 표시의 합계는 100%입니다.
6. 유사도는 8차원 감정 비율의 코사인 유사도이며, 자신을 제외한 3편을 추천합니다.

한자 표기 追憶·憧憬·來日과 옛 표기 미워저 등을 별칭으로 등록했습니다.
해석 기반 가중치를 섞지 않는 사전 방식(method=lexicon)입니다.
기계 계산의 지배 정서와 작품의 해석상 중심 정서는 다를 수 있습니다.

## 구현 기능

- F-01~05 필수 기능 — 15편 목록, 전문, 비율, 행별 감정, 지배 정서와 해석
- F-06 감정 프로필 레이더 차트
- F-07 행별 감지 수 누적 막대와 근거 표
- F-08 시어 → 감정 → 주제 연결도
- F-09 코사인 유사도 추천 3편과 작품 이동
- F-10 전체 작품 비교 히트맵
- F-11 직접 입력한 시의 비율·행별 분석·추천
- F-12 PCA 감성 지도 — 8차원 비율을 평균 중심화하고 공분산 행렬의 상위
  두 고유벡터에 투영합니다. 축별 설명력·적재값·작품 좌표를 공개합니다.
- 감정 프로필에는 선택 작품과 추천 1위 작품을 같은 눈금의 실선·점선으로 비교합니다.
- 추천 카드에는 유사도 막대와 두 작품에 공통으로 감지된 상위 두 정서를 표시합니다.

### 참고 화면과의 차별성

짙은 남색 바탕, 청록 계기판, 원형 레이더와 주황색 비교선을 사용했습니다.
작품을 선택하면 화면 상단에서 행 수와 감지된 시어 수, 감정 비율을 먼저 확인할 수 있습니다.
감성 지도와 수치 비교표를 함께 배치해 위치와 실제 비율을 왕복하며 읽도록 구성했습니다.
추천에서는 유사도뿐 아니라 공통 정서와 작품 주제도 함께 확인할 수 있습니다.
지도는 2차원 투영이고 추천은 8차원 계산이므로, 지도상의 거리와 추천 순위가
완전히 일치하지 않을 수 있다는 점도 화면에 밝혔습니다.

## 검증 사례와 개선

""" + cases + """

## 한계와 개선 방향

- 사전의 단어 빈도는 인간이 읽는 정서의 강도를 직접 측정하지 못합니다.
- 자연물의 상징, 반어, 부정, 화자의 거리감에 따라 다른 해석이 가능합니다.
- 부분 문자열 매칭은 산산이 속 산, 임이 속 다른 단어 등에서 오탐할 수 있습니다.
- 시의 길이에 따른 감지 수 차이는 정규화하지만, 긴 시가 더 정확하다고 할 수 없습니다.
- 형태소·문맥 규칙, 시대별 어휘 사전, 독립적인 독자 평가로 검증을 확장할 수 있습니다.

## 실행 검증 상태

- 15편의 데이터 필드, 감지 수, 비율 합계, 추천 제외·정렬 규칙을 자동 점검했습니다.
- 생성된 페이지의 작품 변경, 메뉴별 출력, 빈 입력·미감지 입력 안내,
  사용자 입력 HTML 이스케이프를 실행 점검했습니다.
- 인앱 브라우저의 PC 화면과 390px 화면을 확인했습니다. 지도 작품명·비교표에서
  작품 분석으로 이동하는 동작, 작은 화면의 가로 넘침 방지, 지도 내부 가로 스크롤을 점검했습니다.
- PCA 결과를 NumPy 고유분해와 대조했습니다. Chrome·Edge·Safari별 호환성 점검은 남아 있습니다.
- 원문 대조 사례로 엄마야 누나야의 4행을 출처 전사본과 비교했습니다.
- GitHub Pages URL은 아직 없으며 실제 배포·접속 검증은 남아 있습니다.

## GitHub Pages 배포

1. 본인 GitHub 계정에 Public 저장소를 만듭니다.
2. 이 폴더 안의 index.html, README.md, .nojekyll, data, analysis를 저장소 루트에 올립니다.
3. Settings → Pages → Deploy from a branch → main / (root)를 선택합니다.
4. 생성된 https 주소를 PC와 휴대폰에서 열고 확인합니다.
5. 위의 미배포 문구를 실제 웹앱·저장소 주소로 바꾸고 LMS에 두 주소를 제출합니다.

## AI 도구 사용 내역

- OpenAI Codex / ChatGPT — 요구사항 정리, 시 선정 보조, 사전·분석 엔진,
  웹 화면과 Python 생성기 구현, 해석·검증 초안 작성, 실행 점검에 사용했습니다.
- 시 본문은 출처가 표시된 전사본을 확인해 사용했습니다.
- 해석과 검증의 제출자 검토 상태 — **아직 본인 검토 필요**.
- 코드는 새로 작성했고, 수업 예시는 작품 중복 여부와 요구 기능 대조에 참고했습니다.
"""


def open_webapp(index_path):
    """Windows에서는 설치된 브라우저에 HTML 파일 경로를 직접 전달한다."""
    index_path = index_path.resolve()
    url = index_path.as_uri()
    if sys.platform == "win32":
        candidates = [
            Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Google/Chrome/Application/chrome.exe",
            Path(os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData/Local"))) / "Google/Chrome/Application/chrome.exe",
            Path(os.environ.get("ProgramFiles(x86)", "C:/Program Files (x86)")) / "Microsoft/Edge/Application/msedge.exe",
            Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Microsoft/Edge/Application/msedge.exe",
        ]
        for browser in candidates:
            if browser.is_file():
                try:
                    subprocess.Popen([str(browser), str(index_path)])
                    return
                except OSError:
                    continue
        try:
            os.startfile(str(index_path))
            return
        except OSError:
            pass
    if not webbrowser.open(url):
        print("브라우저에서 다음 파일을 직접 열어 주세요:", index_path)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="한국 시 15편 감정 분석 정적 웹앱 생성")
    parser.add_argument("--no-open", action="store_true", help="생성 후 브라우저를 열지 않음")
    parser.add_argument("--output-dir", type=Path, help="생성할 웹앱 폴더")
    args = parser.parse_args()
    validate_data()
    source = Path(__file__).resolve()
    default_dir = source.parent / "과제_웹앱"
    if source.parent.name == "analysis" and (source.parent.parent / "data/poems.json").is_file():
        default_dir = source.parent.parent
    destination = args.output_dir or default_dir
    destination.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(DATA, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    page = PAGE.replace("/*__STYLE__*/", STYLE).replace("__DATA__", payload)
    page = page.replace("/*__ENGINE__*/", ENGINE_JS).replace("/*__APP__*/", APP_JS)
    for name, content in {"index.html": page, "README.md": make_readme(), ".nojekyll": ""}.items():
        target = destination / name
        temporary = target.with_name(target.name + ".tmp")
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(target)
    (destination / "data").mkdir(exist_ok=True)
    (destination / "data/poems.json").write_text(
        json.dumps(DATA["poems"], ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (destination / "analysis").mkdir(exist_ok=True)
    copy = destination / "analysis/과제.py"
    if source != copy.resolve():
        shutil.copy2(source, copy)
    print("웹앱 파일 생성 완료")
    print(destination.resolve() / "index.html")
    print("GitHub Pages에 올릴 폴더:", destination.resolve())
    print("해석·검증을 본인 말로 검토하고 실제 Pages 주소를 README에 기록해 주세요.")
    if not args.no_open:
        open_webapp(destination / "index.html")


if __name__ == "__main__":
    main()
