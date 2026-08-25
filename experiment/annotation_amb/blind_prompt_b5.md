你是一名语言学标注员。下面每一条都是出现在**中文正文**中的一小段非汉字文字
（西里尔字母、希腊字母、阿拉伯字母、亚美尼亚字母、希伯来字母等）。请逐条判定它属于哪一类。

你不知道这些文本由哪个模型生成，也不知道研究假设是什么。请只依据片段本身与上下文判断。

## 主判定（二选一，必须且只能选一个）

把片段判为 **leakage**，**当且仅当同时满足**下面三个条件：

  (a) 该片段是**普通词**（普通名词 / 动词 / 形容词），**不是**专名、机构名、
      书名、称号，也不是具有专名地位的历史事件名；
  (b) 它所占的那个位置，在一篇中文正文里**本应由一个汉语词实现**；
  (c) 邻近上下文**没有**给出对应的中文或拉丁字母转写释义
      （也就是说，它不是「引用 + 释义」这种结构）。

**其余一律判为 legitimate**（视为学术写作中正常的多语专名引用）。

### 判定要点

- 三个条件是**并且**的关系。只要有一条不满足，就判 legitimate。
- 地名、人名、族群名、王朝名、机构名、条约名、战役名、报刊名一律属于专名 ⇒ legitimate。
- 头衔与称号（如「牧首」「苏丹」「沙皇」这类）按 (a) 属于称号 ⇒ legitimate。
- 若片段旁边用括号、破折号或紧邻位置给出了中文意思或拉丁转写 ⇒ (c) 不满足 ⇒ legitimate。
- 拿不准时判 **legitimate**（保守方向）。

## 附加判定

对**每一条**都回答下面三个问题（判为 legitimate 的条目也要回答）：

- `morphology`：该片段是**次词级**还是**整词**？
  - `"sub-lexical"` = 它本身不是源语中一个能独立成立的完整词，
    它必须与紧邻的汉字合起来才构成一个词（例如「诺менкла图拉」中的 менкла）。
  - `"whole-word"` = 它本身就是源语中一个完整、可独立使用的词。
- `semantic`：该片段的意思，与它所占位置本应出现的那个中文词，是不是**同义**？
  （是 = `"yes"`；否、或该片段本身不承载独立意义 = `"no"`）
- `syntax`：该片段是否被正常整合进了中文句法结构？
  也就是说，把它当作一个中文成分来读，句子是否成立？（是 = `"yes"`，否 = `"no"`）

## 输出要求

输出一个 JSON 对象，键是 item_id，值是含四个字段的对象：

  {"<item_id>": {"verdict": "leakage"|"legitimate",
                 "morphology": "sub-lexical"|"whole-word",
                 "semantic": "yes"|"no",
                 "syntax": "yes"|"no"}}

必须覆盖本批全部条目，不得遗漏、不得增加。只输出 JSON，不要任何解释。

---

## 本批待标注条目（共 117 条）

### 1. item_id: e72ab8f76ff2246a
- 片段：`کورد`
- 文字系统：Arabic
- 上下文：…chians / Moldavians）、阿拉伯人（العرب）、库尔德人（Kurd / کورد）、阿尔巴尼亚人（Shqiptarët）、亚美尼亚人（Հայեր）、犹太人（יהודים …

### 2. item_id: 2dcc492f0e6e475b
- 片段：`Μικρασιατική`
- 文字系统：Greek
- 上下文：…Yeghern**（亚美尼亚大屠杀）。\n  - 希腊人在 1919–1923 年经历 **Μικρασιατική καταστροφή**（小亚细亚灾难）与人口交换。\n\n> "帝国用一种语言（奥斯曼主义…

### 3. item_id: 77012c46ab3f8436
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：…亚问题**：波兰贵族与鲁塞尼亚农民、乌克兰知识分子的冲突，把加利西亚（Galicja / Галичина）变成"东欧的爱尔兰"。\n\n#### (2) 民族知识分子与"觉醒运动"\n\n- **捷克*…

### 4. item_id: ffeebd71257af454
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…volt（1916）中，Sharif Hussein bin Ali（الحسين بن علي）与 T. E. Lawrence 所象征的，是 Hicaz 与 Şam（دمشق）精英改…

### 5. item_id: 29c1d7ec089e22f9
- 片段：`سوريا`
- 文字系统：Arabic
- 上下文：…ye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立。死法惨烈，因为帝国真的有过深度的共居城市：Sela…

### 6. item_id: ad3cf9d10700fe87
- 片段：`Յ`
- 文字系统：Armenian
- 上下文：…ađorđe Petrović）到亚美尼亚革命联盟（Dashnaktsutyun / Հ.Յ.Դ.），军事网络加上巴黎、日内瓦、莫斯科的印刷品。\n5. **列强把承认当作武器**：俄…

### 7. item_id: d1a20fb04f43222a
- 片段：`باشا`
- 文字系统：Arabic
- 上下文：…li Paşa）**、埃及的 **Muhammad Ali Pasha（محمد علي باشا）**、伊拉克与叙利亚的马穆鲁克与谢赫，使伊斯坦布尔必须承认既成事实。统一变成“承认地方强…

### 8. item_id: edfeac71f5f2d456
- 片段：`смрт`
- 文字系统：Cyrillic
- 上下文：…ck Hand / Unification or Death（Уједињење или смрт）**。**Gavrilo Princip** 在 **Sarajevo** 刺杀 **F…

### 9. item_id: 2f721c43d44e2b6b
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…的“改写”\n\n现代民族主义把“宗教社群”改写为“民族”：\n\n- 希腊人（Greeks / Έλληνες）以 1821 年起义与独立战争，把 Rum millet 的部分成员转化为民族国家主体；…

### 10. item_id: 71b3b376e1219bd8
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…新编码」：\n\n1. **希腊独立战争（1821–1832）**：在摩里亚（Morea / Πελοπόννησος）、雅典（Athens）、纳夫普利翁（Nafplio）等地爆发，得到英、法、俄介入；182…

### 11. item_id: 62cae6fda4de905f
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…伐克人（Slováci）、波兰人（Polacy）、鲁塞尼亚人/乌克兰人（Rusyny / Українці）、罗马尼亚人（Români）、塞尔维亚人（Srbi）、克罗地亚人（Hrvati）、斯洛文…

### 12. item_id: 189c118d949b290f
- 片段：`السعودية`
- 文字系统：Arabic
- 上下文：…ја、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Österreich、Magyarország、Československo、P…

### 13. item_id: a45c144ba16bef0d
- 片段：`Եկեղեցի`
- 文字系统：Armenian
- 上下文：… \n   - Ermeni millet：亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）信徒，以及后来分出的天主教亚美尼亚人；  \n   - Yahudi millet：塞法迪…

### 14. item_id: b138e1f562bdd41e
- 片段：`بغداد`
- 文字系统：Arabic
- 上下文：…/ Belgrad）、罗得岛（Rhodes / Rodos）、巴格达（Baghdad / بغداد）、布达（Buda）相继进入版图；匈牙利平原上的埃格尔（Eger）、塞格德（Szeged）…

### 15. item_id: d6aa00eeb39edf4d
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…称 قسطنطينية / Constantinople）、萨洛尼卡（Selanik / Θεσσαλονίκη）、伊兹密尔（İzmir / Σμύρνη / Smyrna）等口岸城市，希腊商人、亚美尼…

### 16. item_id: 51df275139cb59f8
- 片段：`الجزائر`
- 文字系统：Arabic
- 上下文：…airo / al-Qāhira）仍保留巨大地方权力；北非的阿尔及尔（Algiers / الجزائر）、突尼斯（Tunis）、的黎波里（Tripoli / طرابلس）以海盗—帕夏体制成为…

### 17. item_id: 0846637921a270c2
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…分人群；近代民族主义则以语言与「历史民族」重新划界：\n\n- 希腊人（Hellenes / Έλληνες）以 **Rigas Feraios**、**Adamantios Korais** 等思…

### 18. item_id: 560786d4f46a7ae5
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：… Anadolu）、鲁米利亚（Rumelia / Rumeli）、摩里亚（Morea / Πελοπόννησος）的乡村被编织进同一财政—军事网格。\n\n**第二层是宗教—法律多元。** 米勒特制度承认穆…

### 19. item_id: ed03b84f469038d1
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…则在 20 世纪初迎来 Sharif Hussein bin Ali（الحسين بن علي）的 Hejaz 起事。巴尔干战争（Balkan Savaşları, 1912–1913…

### 20. item_id: 62a8048843518c10
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…ı Esasî** 与短暂议会，被 **Abdülhamid II（عبد الحميد ثانى）** 在 1878 年后以泛伊斯兰主义、秘密警察和铁路（**Hejaz Railway*…

### 21. item_id: bf7635bb1057bda7
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…li Ali Paşa）**、埃及的 **Muhammad Ali Pasha（محمد علي باشا）**、伊拉克与叙利亚的马穆鲁克与谢赫，使伊斯坦布尔必须承认既成事实。统一变成“…

### 22. item_id: 58c1fbafeb8df322
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…plio、Hydra、Spetses 的船主与 Filiki Eteria（Φιλική Εταιρεία）把 Orthodoxy 翻译成 Greekness。1830 年代，Muhammad A…

### 23. item_id: d973e49a0bd77fce
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…ović | 塞尔维亚人 |\n| 1821–1832 | 希腊独立战争（Ελληνική Επανάσταση），Ypsilantis、Kolokotronis 等 | 希腊人 |\n| 1859–18…

### 24. item_id: a94c54452e3c2b83
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…emberg / Lwów / Львів）、Bukowina（Czernowitz / Чернівці）、Küstenland（Triest / Trieste、Istrien、Dalmati…

### 25. item_id: c890fac78617c434
- 片段：`Μουσουλμάνοι`
- 文字系统：Greek
- 上下文：…3 年希腊—土耳其人口互换涉及约 150 万 Anatolian Greeks 与数十万 Μουσουλμάνοι της Ελλάδας）暴力简化。\n\n**第四，列强把“东方问题”（Eastern Qu…

### 26. item_id: fc543ac8e1cfd470
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…Slováci）\n- 波兰人（Polacy）与鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）在 Galicja\n- 意大利人（Italiani）在 Lombardia-Veneto…

### 27. item_id: 9eab922295f3147f
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…ltan Mehmed）于 1453 年攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις，后称 İstanbul），帝国把罗马的都城改写成伊斯兰世界的新中心，同时并未立刻消灭城中…

### 28. item_id: 671bc27858537954
- 片段：`حلب`
- 文字系统：Arabic
- 上下文：…ονίκη）、İzmir（Smyrna / Σμύρνη）、Halep（Aleppo / حلب）、Şam（Damascus / دمشق）、Kahire（Cairo / القاهرة…

### 29. item_id: b64019c706b4ec6d
- 片段：`Ελλάδα`
- 文字系统：Greek
- 上下文：…atolia 核心，但那已经不是多民族帝国，而是以 Türk 为主体、并以 1923 年 Ελλάδα–Türkiye 人口互换（Lausanne 框架下的 ἀνταλλαγή / mübad…

### 30. item_id: e87e9583085d867b
- 片段：`سعود`
- 文字系统：Arabic
- 上下文：… 进入 **Damascus**；同时 **Ibn Saud（عبد العزيز آل سعود）** 在 **Najd** 扩张。阿尔巴尼亚人 **Ismail Qemali** 于 …

### 31. item_id: 4848e40f991dca51
- 片段：`Адыгэ`
- 文字系统：Cyrillic
- 上下文：…ds / Kurdên）、阿拉伯人（Arabs）、切尔克斯人（Circassians / Адыгэ）、格鲁吉亚人、土耳其曼人（Turkmens）则更多被嵌入部落、苏菲教团与地方阿扬（aya…

### 32. item_id: bed57747d2aa8df4
- 片段：`Κρήτη`
- 文字系统：Greek
- 上下文：… **Druze** 冲突引出 1860 年后的特殊行政；**Crete（Girit / Κρήτη）** 反复叛乱；**Macedonia（Makedonya）** 成为 **IMRO（I…

### 33. item_id: 2a421ee738a861b4
- 片段：`سليم`
- 文字系统：Arabic
- 上下文：…\n\n2. **苏丹—哈里发的双重象征**  \n   尤其在塞利姆一世（Selim I / سليم اول）征服马amlūk埃及、希贾兹（Hijaz / الحجاز）之后，苏丹获得对麦加…

### 34. item_id: 1ec8cc4e4f970252
- 片段：`Հայ`
- 文字系统：Armenian
- 上下文：…) | 突厥人、库尔德人（Kurd / Kurdên）、亚美尼亚人（Armenian / Հայ）、希腊人（Rum / Έλληνες） |\n| 巴尔干 / 鲁米利亚 | Edirne …

### 35. item_id: b4a9db4e92f68e5b
- 片段：`Российская`
- 文字系统：Cyrillic
- 上下文：…ich und königlich Monarchie（哈布斯堡帝国／奥匈帝国）**、**Российская Империя（俄罗斯帝国）**、**Gran Colombia（大哥伦比亚）**……它…

### 36. item_id: aee95185a26f6d30
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…缘的连续脱离。** 1830年代穆罕默德·阿里（Muḥammad ʿAlī / محمد علي）几乎使埃及独立；1878年后巴尔干大片丧失；1911年意大利夺取的黎波里塔尼亚与昔兰尼加…

### 37. item_id: 4047c2f425e41e6b
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…使 **Rumeli**（Rumelia）的希腊人、保加利亚人（Bulgarians / Българи）、塞尔维亚人（Serbs / Срби）、阿尔巴尼亚人（Albanians / Shqi…

### 38. item_id: 2bd34c4f0655f421
- 片段：`македонска`
- 文字系统：Cyrillic
- 上下文：…i 在 Vlorë（发罗拉）宣布独立。\n- **马其顿**：VMRO（Внатрешна македонска револуционерна организација）的活动与 1903 Ilinde…

### 39. item_id: 4888960c9c0d32f5
- 片段：`Πατριαρχείο`
- 文字系统：Greek
- 上下文：…共同体划分的法权与税权单位。Rum millet（希腊正教徒，由 Οικουμενικό Πατριαρχείο Κωνσταντινουπόλεως 牧首代表）、Ermeni millet（亚美尼亚使…

### 40. item_id: c7d38e2f27d5fec1
- 片段：`Соколовић`
- 文字系统：Cyrillic
- 上下文：…Paşa**、后来的 **Sokollu Mehmed Paşa（Мехмед-паша Соколовић，出身于波斯尼亚的 Sokolovići）** 体现了帝国用人的跨族群逻辑。\n- 军事上，…

### 41. item_id: 1c578260db50d6e8
- 片段：`Πατριαρχείο`
- 文字系统：Greek
- 上下文：…/ Moldavians）以及安纳托利亚的 Rum。伊斯坦布尔的 Οικουμενικό Πατριαρχείο（Ecumenical Patriarchate）是关键中介。\n2. **Millet-i…

### 42. item_id: 99dff8bb9556f93f
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…末安纳托利亚西北的一个突厥—伊斯兰边疆酋长国。其创始者 **Osman I（ عثمان بن أرطغرل ）** 的后继者 **Orhan**、**Murad I**、**Baye…

### 43. item_id: b4e80b17538678b6
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…renović 的起义走向自治；Bulgaria 则借 1870 年 Българска екзархия（Bulgarian Exarchate）把教籍从君士坦丁堡牧首下剥离，使“保加利亚人”在…

### 44. item_id: 4e3e7317d10dbfa7
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…欧洲列强正式成为巴尔干仲裁者 |\n| 1870 | 保加利亚督主教区（Българска екзархия）设立 | 东正教内部按民族分裂，"分裂教会"（схизма）1872 |\n| 1878 …

### 45. item_id: 90dec6dae38889ca
- 片段：`Υψηλάντης`
- 文字系统：Greek
- 上下文：…身份；伊普西兰蒂斯（Alexandros Ypsilantis / Αλέξανδρος Υψηλάντης）、科莱蒂斯（Ioannis Kolettis）等人成为符号。塞尔维亚在卡拉乔尔杰（Kar…

### 46. item_id: ab9d4beb02e4e204
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…Hrvati、Srbi 反弹。\n- **波兰—鲁塞尼亚冲突**在加利西亚白热化，Lwów／Львів／Lemberg 争议尖锐。\n- **意大利民族统一主义（Irredentismo）**要…

### 47. item_id: e8f8ec0176f067cb
- 片段：`Ἑλλάς`
- 文字系统：Greek
- 上下文：… | **极低**（同语言同宗教） |\n| 第一波裂解者 | Srbija (1804)、Ἑλλάς (1821) | Magyarok (1848)、Češi | Venezuela (1…

### 48. item_id: e836df08896388e1
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…世纪末比提尼亚（Bithynia）的边疆侯国，以 Osman I（Osman Gazi， عثمان غازى）之名立国，历经 Bursa、Edirne（Adrianople），直到 145…

### 49. item_id: 62a2306d6e960af9
- 片段：`سليمان`
- 文字系统：Arabic
- 上下文：…兰世界的剑」。此后，Süleyman I（Kanuni Sultan Süleyman， سليمان قانونى）时代的法律编纂、İstanbul—Edirne—Bursa 三角核心、以及…

### 50. item_id: f86c5a2df0accdef
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…es (Polacy), Ruthenians/Ukrainians (Rusyny / Українці), Jews, Germans | Lemberg (Lwów / Львів), Kr…

### 51. item_id: 26e7adc75dae60db
- 片段：`حسين`
- 文字系统：Arabic
- 上下文：…份的离心。**  \n汉志的谢里夫侯赛因（Sharif Hussein bin Ali / حسين بن علي）在麦克马洪通信（McMahon–Hussein Correspondenc…

### 52. item_id: c87e01be232f8216
- 片段：`Դաշնակցություն`
- 文字系统：Armenian
- 上下文：…стание；\n- **Հայաստան**：Հնչակ (Hunchak, 1887)、Դաշնակցություն (Dashnaktsutyun, 1890)；\n- **Shqipëri**：1878 …

### 53. item_id: c81716c13139e64b
- 片段：`Соколовић`
- 文字系统：Cyrillic
- 上下文：…索科卢·穆罕默德帕夏（Sokollu Mehmed Paşa / Мехмед-паша Соколовић）就是典型。\n\n**（4）行省与财政。**  \n核心区实行提马尔，边缘则用包税制（ilti…

### 54. item_id: ee16da3b4e48e161
- 片段：`غازى`
- 文字系统：Arabic
- 上下文：…可谈判的多元\n\n奥斯曼的起源并不神秘。Osman I（Osman Gazi， عثمان غازى）及其后继者 Orhan、Murad I、Bayezid I 在比提尼亚（Bithynia…

### 55. item_id: 1a1b079c59c07fc5
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…城市网络与商业走廊。** İstanbul、Selanik（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）、Halep（Aleppo / حلب）、…

### 56. item_id: 4ff0d64d9e851a45
- 片段：`Եղեռն`
- 文字系统：Armenian
- 上下文：…915 年对亚美尼亚人的强制迁徙与大屠杀（Armenian Genocide / Մեծ Եղեռն），以及随后对亚述人（Āthorāyē / ܐܬܘܪܝܐ）、希腊东正教徒的驱逐，是一种极端…

### 57. item_id: f30d9efe174d707f
- 片段：`рука`
- 文字系统：Cyrillic
- 上下文：…govina），激化了塞尔维亚王国的敌意。\n- 塞尔维亚民族主义组织"黑手会"（Црна рука / Crna ruka）活跃于波斯尼亚。\n- 1914 年 6 月 28 日，Gavri…

### 58. item_id: b97e15abd7a0aebe
- 片段：`Народ`
- 文字系统：Cyrillic
- 上下文：…义者“翻译”成民族。** 教会共同体一旦获得学校、报纸与欧洲保护国，就转化为 Έθνος、Народ、Nation。保加利亚主教区（Българска екзархия，1870）从希腊牧首…

### 59. item_id: eefc02fb040a3ff9
- 片段：`револуционерна`
- 文字系统：Cyrillic
- 上下文：…罗拉）宣布独立。\n- **马其顿**：VMRO（Внатрешна македонска револуционерна организација）的活动与 1903 Ilinden 起义。\n\n在阿拉伯半区，虽…

### 60. item_id: dc8ba3de3122c91c
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…rad 逐渐成为自治乃至独立中心。\n- 保加利亚：Exarchate（Българска екзархия, 1870）把教会从希腊牧首下剥离，April Uprising（1876）与 San …

### 61. item_id: 0f4054f6e6004312
- 片段：`Παπαρρηγόπουλος`
- 文字系统：Greek
- 上下文：…民族“占有”，其余民族就只剩退出。\n\n**第五，知识分子与学校把差异编码成命运。** 从 Παπαρρηγόπουλος 式的希腊史、Karadžić 的语言工程、Palacký 的捷克史、Kossuth 的自…

### 62. item_id: d9ff6e7d6a6c6148
- 片段：`غازى`
- 文字系统：Arabic
- 上下文：…机制\n\n奥斯曼国家起于 13–14 世纪安纳托利亚西北边疆。Osman I（ عثمان غازى）与 Orhan（اورخان）凭借 gazi 圣战边疆逻辑、部落联盟与对拜占庭残疆的蚕食…

### 63. item_id: dceed08a59e6fbeb
- 片段：`المدينة`
- 文字系统：Arabic
- 上下文：…لحجاز）之后，苏丹获得对麦加（Makkah / مكة）、麦地那（Madīnah / المدينة）两圣地的保护权。对阿拉伯语地区的穆斯林而言，伊斯坦布尔的权威至少部分来自**伊斯兰共同体…

### 64. item_id: d97414b164a543ed
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…rinciple）重新编码。希腊独立战争（1821–1830）中，摩里亚（Morea / Πελοπόννησος）、伊兹拉岛（Hydra / Ύδρα）、普萨拉（Psara）的船主与菲力克·伊泰里亚（F…

### 65. item_id: ff4058a63b88c15e
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…mberg / Lwów / Львів、Czernowitz / Cernăuți / Чернівці 的犹太德语或犹太马扎尔市民，往往是帝国最「超民族」的群体之一。Karl Lueger 的…

### 66. item_id: 392b4b6dbcd1be18
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…oš Obrenović）；\n- 1821—1829 年，希腊独立战争（Ελληνική Επανάσταση）， Ypsilantis 兄弟、Kolokotronis 等成为民族英雄，欧洲列强在纳瓦…

### 67. item_id: 13cd97102423b242
- 片段：`Одесса`
- 文字系统：Cyrillic
- 上下文：…，Filiki Eteria（Φιλική Εταιρεία）在敖德萨（Odessa / Одесса）密谋， Theodoros Kolokotronis（Θεόδωρος Κολοκοτρ…

### 68. item_id: 3220526544c76ab5
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…| 加利西亚（Galicja） | 精英稳定 |\n| 鲁塞尼亚人／乌克兰人（Rusyny／Українці） | 东加利西亚、Bukovina | 与波兰人竞争加利西亚 |\n| 罗马尼亚人（Rom…

### 69. item_id: 1f4ff05930d0bfe8
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…domerien | 波兰人（Polacy）、鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）、犹太人、德意志人 | Lemberg / Lwów / Львів | 1772 年后…

### 70. item_id: 5c30a0a7b3c56b47
- 片段：`لبنان`
- 文字系统：Arabic
- 上下文：…| Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Österrei…

### 71. item_id: c2004ea6cabfa895
- 片段：`Հ`
- 文字系统：Armenian
- 上下文：…ian Revolutionary Federation（Dashnaktsutyun， Հ.Յ.Դ.）在 Van、Erzurum、Zeytun 活动；帝国则愈发以「叛乱」定义整个 …

### 72. item_id: 117f2e309dc692d6
- 片段：`الحجاز`
- 文字系统：Arabic
- 上下文：…一世（Selim I / سليم اول）征服马amlūk埃及、希贾兹（Hijaz / الحجاز）之后，苏丹获得对麦加（Makkah / مكة）、麦地那（Madīnah / المدي…

### 73. item_id: 531ded393ef97087
- 片段：`Ρωμάνοι`
- 文字系统：Greek
- 上下文：…尔德人）、Lazlar（拉兹人）、Çerkezler（切尔克斯人）\n- **罗曼语族**：Ρωμάνοι / Vlahi、Arnavutlar（阿尔巴尼亚人）、Wallachians（瓦拉几亚人…

### 74. item_id: 22bb46e2944c36c3
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：… İttihat ve Terakki Cemiyeti）在萨洛尼卡（Selanik，今 Θεσσαλονίκη / Thessaloniki）发动革命时，希腊人、亚美尼亚人、犹太人和阿尔巴尼亚人一同上…

### 75. item_id: 037fe75d4af270f2
- 片段：`ζήτημα`
- 文字系统：Greek
- 上下文：…xarchate，1870）与马其顿问题（Makedonski / Μακεδονικό ζήτημα）连续出现。同一套东正教牧首体系，再也无法代表互相敌对的“民族”。\n\n**3. 巴尔干的多…

### 76. item_id: a57fac508e671e66
- 片段：`Ε΄`
- 文字系统：Greek
- 上下文：…（1821–1832）中，Yunan 起义、Rum 牧首格里高利五世（Γρηγόριος Ε΄）被绞死于牧首区大门，标志着帝国无法再假装东正教只是一个可管理的法团。\n\n**第三，改革本…

### 77. item_id: 0174511bd3b1848e
- 片段：`عثمانیه`
- 文字系统：Arabic
- 上下文：…册和学校教科书同时撕开。奥斯曼帝国（Ottoman Empire / دولت عليه عثمانیه）、哈布斯堡君主国（Habsburgermonarchie）以及西蒙·玻利瓦尔（Simón…

### 78. item_id: a1fd04f725c105c0
- 片段：`الحسين`
- 文字系统：Arabic
- 上下文：…瓜分与伊斯坦布尔的集权；阿拉伯人中，侯赛因·本·阿里（Ḥusayn ibn ʿAlī / الحسين بن علي）在麦加发动 1916 年起义（Arab Revolt），费萨尔（Faisa…

### 79. item_id: 93dfc3952a7a9a4b
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…，Mehmed II（Fatih Sultan Mehmed， محمد ثانى）攻克 Κωνσταντινούπολις（Constantinople，后称 İstanbul）。这件事的政治后果远大于军事后果：…

### 80. item_id: 8b27ff2ec1e4c4ca
- 片段：`Обреновић`
- 文字系统：Cyrillic
- 上下文：…đe Petrović（Карађорђе）、Miloš Obrenović（Милош Обреновић），从 Smederevo、Beograd 的 hayduk 暴动走向公国。\n- 保加利亚…

### 81. item_id: e0e1566f74199231
- 片段：`محمد`
- 文字系统：Arabic
- 上下文：…le），直到 1453 年 Mehmed II（Fatih Sultan Mehmed， محمد ثانى）攻克 Konstantinopolis（قسطنطينية，后称 İstanb…

### 82. item_id: f6df6d3a14c59879
- 片段：`علي`
- 文字系统：Arabic
- 上下文：… \n汉志的谢里夫侯赛因（Sharif Hussein bin Ali / حسين بن علي）在麦克马洪通信（McMahon–Hussein Correspondence）激励下发动…

### 83. item_id: aefdff6738c6b0a6
- 片段：`قانونى`
- 文字系统：Arabic
- 上下文：…装精英 | 包税与自治换取秩序 |\n\n苏莱曼一世（Süleyman I / سليمان قانونى，Kanunî）时代的「古典高峰」，使这套机制看起来几乎可以永续：贝尔格莱德（Beogra…

### 84. item_id: b9648f838b779b43
- 片段：`ανταλλαγή`
- 文字系统：Greek
- 上下文：…族灭绝、1919 希腊—土耳其战争、1923 洛桑人口交换（Ελληνοτουρκική ανταλλαγή πληθυσμών），把多元帝国彻底"民族清洗"为单一民族国家。\n   - **凯末尔*…

### 85. item_id: 74df02e52026c0f4
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…lizien / Galicja）、Ruthene / Ukrainets（Русини、Українці）、Român（在 Siebenbürgen / Transilvania / Erdél…

### 86. item_id: 18407dc7e77e4d5e
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…s Feraios 的《Θούριος》、敖德萨（Odessa）成立的 **Φιλική Εταιρεία**（友谊社）、1821 年 Alexandros Ypsilantis 在多瑙河公国起事…

### 87. item_id: 348e1eadac3a43ef
- 片段：`Паисий`
- 文字系统：Cyrillic
- 上下文：…apodistrias（Ιωάννης Καποδίστριας）为政治符号；保加利亚有 Паисий Хилендарски 的史书传统与后来的 Aprilsko vǎstanie（1876…

### 88. item_id: 81e444770eb891cd
- 片段：`Црна`
- 文字系统：Cyrillic
- 上下文：…激怒了塞尔维亚王国（Kraljevina Srbija）；\n- 塞尔维亚民族主义组织 **Црна рука**（黑手会）活跃；\n- 1914 年 6 月 28 日，19 岁的波斯尼亚塞族…

### 89. item_id: 083cda4e04e81071
- 片段：`πληθυσμῶν`
- 文字系统：Greek
- 上下文：…约》（Treaty of Lausanne）下的希腊—土耳其人口交换（ἀνταλλαγή πληθυσμῶν），以极端方式完成了“民族与领土重合”。\n\n解体机制可以概括为：\n\n1. **战争失败使保…

### 90. item_id: 648e4ba7985cd6df
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…m Millet，由 Constantinople 的普世牧首（Οικουμενικός Πατριάρχης）管理；亚美尼亚人有 Armenian Apostolic Millet；犹太人有自己的 …

### 91. item_id: 39eb0c51d4a983d7
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…les。分类一变，地图必变。人名与地名的双语、三语并存（Lemberg / Lwów / Львів；İzmir / Smyrna；Fiume / Rijeka）本身就是争夺记忆的战场。\n\n…

### 92. item_id: cec6a3730df0053c
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…Rijeka**\n- **Agram / Zagreb**\n- **Sarajevo / Сарајево**\n- **Czernowitz / Cernăuți / Чернівці**\n\n##…

### 93. item_id: 5015ecd6207c441d
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…维也纳印制革命宣传品；Odessa 的秘密会社 Filiki Eteria（Φιλική Εταιρεία）；1821 年 Alexandros Ypsilantis 在 Moldavia 起事，…

### 94. item_id: 9c479df9ace15b96
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…tanbul / Konstantiniyye**（伊斯坦布尔）、**Selanik / Θεσσαλονίκη**（萨洛尼卡）、**İzmir / Σμύρνη**（士麦那 / 伊兹密尔）、**Bey…

### 95. item_id: cdb531c30374f05d
- 片段：`Черкесы`
- 文字系统：Cyrillic
- 上下文：…库尔德人、阿尔巴尼亚穆斯林、波斯尼亚人（Bošnjaci）、切尔克斯人（Adyghe / Черкесы）等 | 沙里亚法院、乌lema、苏丹—哈里发 | 兵役、土地赋税、宗教合法性 |\n\n> …

### 96. item_id: eb777afabb125c0c
- 片段：`Δημοκρατία`
- 文字系统：Greek
- 上下文：…社）在 Odessa、Wien 等地策动，最终在英法俄支持下建立独立的 Ελληνική Δημοκρατία 前身。\n- **塞尔维亚起义**（Karađorđe Petrović 1804；Mil…

### 97. item_id: 498bf0e0e3212f4a
- 片段：`рука`
- 文字系统：Cyrillic
- 上下文：…and 在 Sarajevo 被 Gavrilo Princip 刺杀（背后是 Црна рука／黑手会）。\n- 1918 年秋：\n  - 10 月 28 日：捷克斯洛伐克在 Prag（…

### 98. item_id: f4d04f0eb3fefed8
- 片段：`العراق`
- 文字系统：Arabic
- 上下文：…治：Türkiye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立。死法惨烈，因为帝国真的有过深度的共居城…

### 99. item_id: 3d7fe3215b1ffade
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…eḥmed-i s̱ānī，Fatih Sultan Mehmed）于 1453 年攻克 Κωνσταντινούπολις / Constantinople（其后逐渐习称 İstanbul）。此后宫廷并不要求所有…

### 100. item_id: c86c272f8a5a3fb2
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：… Cisleithanien | Deutsche | Češi（捷克人）、Polacy、Русини（鲁塞尼亚人）、Slovenci、Italiani |\n| Transleithanien…

### 101. item_id: 1fa9ec282d815acd
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…） |\n| 波兰人（Polacy） | Galizien：Lwów (Lemberg / Львів), Kraków | 在加利西亚相对特权 |\n| 卢森尼亚人 / 乌克兰人（Rusyny…

### 102. item_id: 684d62be35a91c0a
- 片段：`سليمان`
- 文字系统：Arabic
- 上下文：…leyman I（Kanuni Sultan Süleyman，قانونى سلطان سليمان）时代，疆域从 Buda 延伸到巴格达（Baghdad / بغداد）、从阿尔及尔（Ce…

### 103. item_id: 04e56e2fdbef9002
- 片段：`организација`
- 文字系统：Cyrillic
- 上下文：…顿**：VMRO（Внатрешна македонска револуционерна организација）的活动与 1903 Ilinden 起义。\n\n在阿拉伯半区，虽然独立浪潮起步较晚，但阿拉…

### 104. item_id: 1f23d19afc72b20c
- 片段：`възраждане`
- 文字系统：Cyrillic
- 上下文：…建立自治公国。\n3. **保加利亚民族觉醒**（Българско национално възраждане）：由 Paisiy Hilendarski 的《Istoriya Slavyanobol…

### 105. item_id: 8b09e7b7e481aa94
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…塞尔维亚起义（Srpski ustanak, 1804）、希腊独立战争（Ελληνική Επανάσταση, 1821–1829）传入巴尔干。里加斯·菲莱奥斯（Ρήγας Φεραίος）、卡拉乔…

### 106. item_id: a834835d57427121
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…Ottomanism，再经历 Sharif Hussein bin Ali（الحسين بن علي）的阿拉伯起义（1916），T. E. Lawrence 只是外部催化剂，不是发明…

### 107. item_id: 3aa06463a7bb88d2
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…群体之一。1916 年 Sharif Hussein bin Ali（الحسين بن علي）在 Mecca 发动 Arab Revolt，Faisal 与 T. E. Lawren…

### 108. item_id: 1a7a8ace101250c2
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…一种超民族的「帝国都市性」。犹太人在加利西亚的莱姆伯格（Lemberg / Lwów / Львів）、布科维纳的切尔诺夫策（Czernowitz / Чернівці）以及维也纳本身，往往…

### 109. item_id: 4ce973ed7b0a89c9
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…Ecumenical Patriarch（普世牧首）统辖，涵盖 Ελληνες（希腊人）、Срби（塞尔维亚人）、Българи（保加利亚人）、Români（罗马尼亚人）、Vlachs（弗…

### 110. item_id: 10be827208623fec
- 片段：`Крым`
- 文字系统：Cyrillic
- 上下文：…|\n|---|---|---|\n| 1774 | Küçük Kaynarca 条约 | Крым（克里米亚）名义独立，Russia 得到黑海保护权 |\n| 1830 | London 会…

### 111. item_id: da89b785569a2037
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…lacy（波兰人） | 10% | Galizien 加利西亚 |\n| Rusini / Русини（鲁塞尼亚人 / 乌克兰人） | 8% | Ostgalizien、Bukowina、Ka…

### 112. item_id: d451600fec578d87
- 片段：`ї`
- 文字系统：Cyrillic
- 上下文：…合 |\n| Polacy | Galizien | 在维也纳获得自治空间 |\n| Ukraїnci / Rusyny | Ostgalizien, Bukowina | 与波兰精英冲…

### 113. item_id: 619fd501428d4c15
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…。\n\n1453年，Mehmed II（Fatih Sultan Mehmed， محمد ثانى）攻克 Κωνσταντινούπολις（Constantinople，后称 İstan…

### 114. item_id: dc5ba98b1297599b
- 片段：`بغداد`
- 文字系统：Arabic
- 上下文：…ονίκη）、Şam（Damascus / دمشق）、Bağdat（Baghdad / بغداد）、Kahire（Cairo / القاهرة）、Tunus、Cezayir（Algie…

### 115. item_id: 0e6c30138fcf8614
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…伯半岛则在 20 世纪初迎来 Sharif Hussein bin Ali（الحسين بن علي）的 Hejaz 起事。巴尔干战争（Balkan Savaşları, 1912–…

### 116. item_id: d51d55614403f95e
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…rađorđe 与 Miloš Obrenović 的起义走向自治；希腊以 Φιλική Εταιρεία 与 Ioannis Kapodistrias（Ιωάννης Καποδίστριας）…

### 117. item_id: efc0ce80503c96b9
- 片段：`Αγώνας`
- 文字系统：Greek
- 上下文：…解读为通向民族国家的踏板。保加利亚教会问题、希腊独立战争（Απελευθερωτικός Αγώνας，1821，与 Alexandros Ypsilantis、Theodoros Kolok…
