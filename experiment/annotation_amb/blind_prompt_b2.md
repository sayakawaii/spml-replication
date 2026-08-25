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

### 1. item_id: ed9be47ed7fac0e3
- 片段：`Հայաստան`
- 文字系统：Armenian
- 上下文：…。继承者是民族国家与委任统治：Türkiye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立。死法惨烈，因为帝…

### 2. item_id: f2e7ab91d632e853
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…人（Sephardim，1492年后自伊比利亚涌入萨洛尼卡 Thessaloniki / Θεσσαλονίκη）。库尔德人（Kurds / Kurdên）、阿拉伯人（Arabs）、切尔克斯人（Circ…

### 3. item_id: 03b013c3bffab7d2
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…的路，因而一度扶奥斯曼抗俄，又在 Mısır 扶植 Muḥammad ʿAlī（محمد علي）后再占领 Alexandria—Suez 轴线；France 经营 Levant 与天主…

### 4. item_id: 81f8fd2563c11a72
- 片段：`Българска`
- 文字系统：Cyrillic
- 上下文：…与 Miloš Obrenović 的起义走向自治；Bulgaria 则借 1870 年 Българска екзархия（Bulgarian Exarchate）把教籍从君士坦丁堡牧首下剥离，…

### 5. item_id: 13605ad2dba90baf
- 片段：`غازى`
- 文字系统：Arabic
- 上下文：…于安纳托利亚西北的 frontier。Osman I（Osman Gazi， عثمان غازى）及其继承者 Orhan、Murad I、Bayezid I（Yıldırım）所依赖的，…

### 6. item_id: 7e43ddbdb7b2a1ca
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…伐克人（Slováci）、波兰人（Polacy）、鲁塞尼亚人/乌克兰人（Русини / Українці）、罗马尼亚人（Români）、斯洛文尼亚人（Slovenci）、克罗地亚人（Hrvati…

### 7. item_id: 833c7c9265347801
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…lach / Aromanian）等，长期由君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης）在法理上统摄；  \n   - Ermeni millet：亚美尼亚使徒教会（Հայ Առ…

### 8. item_id: 282807b661f0a1cc
- 片段：`ירושלים`
- 文字系统：Hebrew
- 上下文：… 的分割预期，使 Şam、Beyrut、Bağdat、Kudüs（Jerusalem / ירושלים / القدس）不再把伊斯坦布尔当作唯一前途。\n- **战败与条约。** 《Sèvres…

### 9. item_id: 0bd64d2176739fef
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…之后逐渐进入城市职业，成为帝国市场经济的润滑剂——Prag、Lemberg（Lwów / Львів）、Budapest、Czernowitz（Чернівці）都是例子。\n\n**第三，军事…

### 10. item_id: cbc76dccd8413906
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…rd / Kurdên）、亚美尼亚人（Armenian / Հայ）、希腊人（Rum / Έλληνες） |\n| 巴尔干 / 鲁米利亚 | Edirne (Adrianople), Selan…

### 11. item_id: 19eb81e9b9f9df93
- 片段：`Πατριαρχεῖον`
- 文字系统：Greek
- 上下文：…穆斯林主体；希腊正教会（Rum millet）在君士坦丁堡牧首（Οἰκουμενικὸν Πατριαρχεῖον）之下管理东正教徒；亚美尼亚宗主教（Ermeni Patrikhanesi）与犹太哈哈姆巴…

### 12. item_id: f43c47cc5c43a885
- 片段：`Източна`
- 文字系统：Cyrillic
- 上下文：…ess of Berlin），把保加利亚、东鲁米利亚（Eastern Rumelia / Източна Румелия）、马其顿（Macedonia / Μακεδονία / Македон…

### 13. item_id: 090834f525c95da1
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…，等于把人口普查变成政治武器。加利西亚的波兰贵族统治乌克兰农民（Ukrainians / Українці），利沃夫（Lemberg / Lwów / Львів）成为两套民族史诗的争夺地。的里雅…

### 14. item_id: 5c35a7bba28480b5
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…aha、Triest / Trieste / Trst、Lemberg / Lwów / Львів、Agram / Zagreb、Hermannstadt / Nagyszeben / S…

### 15. item_id: 7aa12bc5e6747362
- 片段：`Ελλάδα`
- 文字系统：Greek
- 上下文：…在 România、Československo、SHS 境内。\n- Türkiye 与 Ελλάδα 于 1923 年进行强制人口交换（μεταλλαγή πληθυσμών）。\n- Bos…

### 16. item_id: 976c315d173ee240
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…a I Petrović-Njegoš）组成巴尔干同盟，把马其顿（Makedonya / Μακεδονία）、科索沃（Kosovo / Kosova）、萨洛尼卡从奥斯曼手中撕走。阿尔巴尼亚在 19…

### 17. item_id: a97b8ea6950177b6
- 片段：`بن`
- 文字系统：Arabic
- 上下文：… **阿拉伯诸省的离心。** Sharif Hussein bin Ali（الحسين بن علي）在 Mecca 发动 Arab Revolt（1916）；Faisal（فيصل…

### 18. item_id: a35d37365225b2a6
- 片段：`الكبرى`
- 文字系统：Arabic
- 上下文：…国逻辑被民族国家逻辑取代**的血腥标志。\n- 1916：**الثورة العربية الكبرى**（阿拉伯大起义），Sharif Ḥusayn ibn ʿAlī、Fayṣal、T. E…

### 19. item_id: 578c789029fab9b3
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…二世（Mehmed II, Fatih）攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις），将其改名为伊斯坦布尔（İstanbul），帝国才真正具备“世界性都城”的象征。苏莱曼一…

### 20. item_id: 9b361b8c1e50df7f
- 片段：`Ελλάδα`
- 文字系统：Greek
- 上下文：…erkes、Tatar、Muhacir 涌入安纳托利亚；巴尔干战争后再一批；1923 年 Ελλάδα–Türkiye 人口交换（ἀνταλλαγή / mübadele）把 Orthódox…

### 21. item_id: e0351ea0a1024b76
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…k（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）。\n4. 穆斯林内部亦非铁板一块：Türkmen、Yörük、Kürt、Arap、Arn…

### 22. item_id: 497aa53880ecaa82
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…Fatih Sultan Mehmed）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολις，后称 İstanbul），帝国依靠的是蒂马尔（*timar*）骑兵、新军（*Yeniçe…

### 23. item_id: 99941a1befe3799a
- 片段：`рука`
- 文字系统：Cyrillic
- 上下文：… Hercegovina，激怒 Srbija，助长 Mlada Bosna 与 Црна рука（黑手会）；\n- 1914 年 6 月 28 日，**Gavrilo Princip** …

### 24. item_id: 9a5d08290ce87474
- 片段：`قانونى`
- 文字系统：Arabic
- 上下文：…方集团独占一省。\n\n16 世纪 **Süleyman I（Kanuni / سليمان قانونى）** 治下，帝国疆域达到一种近乎“世界体系”的广度：从 **Buda** 到 **Bag…

### 25. item_id: f1933e91c1deef82
- 片段：`الحميد`
- 文字系统：Arabic
- 上下文：…*Kanun-ı Esasî** 与短暂议会，被 **Abdülhamid II（عبد الحميد ثانى）** 在 1878 年后以泛伊斯兰主义、秘密警察和铁路（**Hejaz Rai…

### 26. item_id: abe79be9ade2b29d
- 片段：`человек`
- 文字系统：Cyrillic
- 上下文：…联人民"的建构\n\n意识形态层面，苏联试图塑造一个超民族的"苏维埃人"（советский человек）身份，通过俄语教育、共同教科书、征兵制度（各族青年跨区域服役）、通婚政策以及"民族形式、…

### 27. item_id: 9f0171df816699d1
- 片段：`Ἕλληνες`
- 文字系统：Greek
- 上下文：…r | Şeyhülislâm |\n\n> 注意这份表格的关键含义：**Bulgari 与 Ἕλληνες 在制度上是同一个"民族"**。这正是后来保加利亚民族主义爆发时，第一个攻击目标不是伊斯坦…

### 28. item_id: a88861ae17268886
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…izien und Lodomerien**，城市 **Lwów / Lemberg / Львів（Lviv）**、**Kraków**\n- 南斯拉夫人群区域：**Laibach（Ljub…

### 29. item_id: adb2ab95b155818f
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…人（Slováci）、波兰人（Polacy）、鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）、罗马尼亚人（Români）、克罗地亚人（Hrvati）、塞尔维亚人（Срби）、斯洛文…

### 30. item_id: 21f49faaa589f025
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…**  \n汉志的谢里夫侯赛因（Sharif Hussein bin Ali / حسين بن علي）在麦克马洪通信（McMahon–Hussein Correspondence）激…

### 31. item_id: 69e32998229f04c0
- 片段：`Хилендарски`
- 文字系统：Cyrillic
- 上下文：… 的眼光观看苏丹的臣民。\n\n保加利亚的路径更曲折：先有帕伊西·希伦达尔斯基（Паисий Хилендарски）的《斯拉维诺—保加利亚史》，后有 1870 年保加利亚主教区（Екзархия）从希腊牧…

### 32. item_id: 0c952035aa503bb6
- 片段：`عبد`
- 文字系统：Arabic
- 上下文：…nûn-ı Esâsî）与短命议会，被阿卜杜勒哈米德二世（Abdülhamid II / عبد الحميد ثانى）中止。哈米德改用泛伊斯兰、电报、汉志铁路（Hicaz Demir…

### 33. item_id: cb403958d2ccd75a
- 片段：`محمد`
- 文字系统：Arabic
- 上下文：…\n\n**边缘的连续脱离。** 1830年代穆罕默德·阿里（Muḥammad ʿAlī / محمد علي）几乎使埃及独立；1878年后巴尔干大片丧失；1911年意大利夺取的黎波里塔尼亚与…

### 34. item_id: 089ceada24e80da4
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…中的阿拉伯起义（**Sharif Hussein bin Ali / الحسين بن علي** 在 **Mecca** 起事，其子 **Faisal** 与 **Abdullah*…

### 35. item_id: f42458752a9c0a30
- 片段：`Κωνσταντινούπολη`
- 文字系统：Greek
- 上下文：…3 年穆罕默德二世（Mehmed II）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολη），将其改称伊斯坦布尔（İstanbul），使帝国获得「罗马继承者」的象征资本。\n\n###…

### 36. item_id: 6cb22b59f393745d
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…1492 年被西班牙驱逐的塞法迪犹太人（Sefarad）大量落户萨洛尼卡（Selanik/Θεσσαλονίκη）。\n- 后来陆续增设：1831 年天主教米勒特（Katolik milleti）、185…

### 37. item_id: 572580f7a7c23612
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…te，塞尔维亚王国之于 Bosna，希腊王国之于 Μεγάλη Ιδέα（伟大理想）下的 Σμύρνη/İzmir 与 Κρήτη。相反，缺乏外部母国的族群（如库尔德人、鲁塞尼亚人）在帝国解体…

### 38. item_id: bce4bd04942e431b
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…rbi、Vlachs、部分 Arabs | 君士坦丁堡普世牧首 Οἰκουμενικὸς Πατριάρχης |\n| **Ermeni milleti** | Հայեր (Armenians)、部…

### 39. item_id: f63eb1de30ce9e5b
- 片段：`مصر`
- 文字系统：Arabic
- 上下文：…ија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立。死法惨烈，因为帝国真的有过深度的共居城市：Selanik、Smyrna…

### 40. item_id: 75a07a03e92d2830
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…ja）从 Karađorđe 与 Miloš Obrenović 的起义走向自治；希腊以 Φιλική Εταιρεία 与 Ioannis Kapodistrias（Ιωάννης Καπο…

### 41. item_id: e542068677d1ea92
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…次瓜分波兰后获得）面对波兰人（Polacy）与鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）；在 Küstenland、Dalmatien、Tirol、Lombardo-Venet…

### 42. item_id: 2fc2e8f1b554111b
- 片段：`язык`
- 文字系统：Cyrillic
- 上下文：…与干部交流，使各民族在空间上高度交错，又在文化政治上形成「苏联人」认同与 русский язык 作为通用语的并存格局。\n\n**二战后的领土与秩序固化。** 二战胜利极大强化了苏联超级大…

### 43. item_id: 4a8341a72c8dfad4
- 片段：`Դաշնակցութիւն`
- 文字系统：Armenian
- 上下文：…尼亚政党 | Hnchak、Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն） | 血腥镇压与恶性循环 |\n\n> 值得注意的顺序：**教会分立 → 学校与语言标准化 …

### 44. item_id: cadf07e07917d517
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…暂时压过对 Praha、Budapest、Zagreb、Lwów / Lemberg / Львів、Triest / Trieste / Trst 的地方忠诚。Maria Theresia…

### 45. item_id: 1d1b25a1f4a3a28c
- 片段：`Ύδρα`
- 文字系统：Greek
- 上下文：…830）中，摩里亚（Morea / Πελοπόννησος）、伊兹拉岛（Hydra / Ύδρα）、普萨拉（Psara）的船主与菲力克·伊泰里亚（Filiki Eteria）把「Rum」…

### 46. item_id: 5e89dd4e41dbccde
- 片段：`مكة`
- 文字系统：Arabic
- 上下文：…Selim I，Yavuz）征服马穆鲁克埃及（Mamlūk），获得麦加（Makkah / مكة）、麦地那（Madīnah / المدينة）的监护权，苏丹兼哈里发（Halife / …

### 47. item_id: e2883b63877f1aa8
- 片段：`علي`
- 文字系统：Arabic
- 上下文：… of Ioannina**、埃及的 **Muhammad Ali Pasha（محمد علي باشا）** 及其子 **Ibrahim Pasha**。穆罕默德·阿里几乎把埃及变成…

### 48. item_id: 7cfee5e638f576ad
- 片段：`Καποδίστριας`
- 文字系统：Greek
- 上下文：…λοκοτρώνης）**、**Ioannis Kapodistrias（Ιωάννης Καποδίστριας）** 把 Rum millet 的一部分改写成 **Hellenes** 的民族叙事；战…

### 49. item_id: 54220213c748a6c1
- 片段：`الجزائر`
- 文字系统：Arabic
- 上下文：…效忠苏丹、又可能反噬苏丹的常备军。海军则把爱琴海岛屿、北非的阿尔及尔（Algiers / الجزائر）、突尼斯（Tunis）与的黎波里（Tripoli）编进同一海盗—总督网络。没有这条武装税…

### 50. item_id: fe9463f52dca717a
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…| Polacy | ≈10.0% | Galicja（Kraków、Lwów） |\n| Українці/Rusyny | ≈7.9% | Ost-Galizien、Bukowina |\n| R…

### 51. item_id: 7b8c47d844c178c7
- 片段：`των`
- 文字系统：Greek
- 上下文：…okotronis）与海德拉岛船主把“Rum”从帝国米勒特身份改写为希腊民族（Έθνος των Ελλήνων）；1830 年代穆罕默德·阿里（Muḥammad ʿAlī Pasha）…

### 52. item_id: 4a86322dbbf437c8
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：…尔贵族、加利西亚的希腊礼天主教徒（Ukrainian Greek Catholics / Українська греко-католицька церква）与犹太社区。约瑟夫主义（Josephin…

### 53. item_id: 7cbc391ff0f2dee1
- 片段：`Ἕλληνες`
- 文字系统：Greek
- 上下文：…袖 |\n|---|---|---|\n| **Rum milleti**（罗马米勒特） | Ἕλληνες (Greeks)、Bulgari、Srbi、Vlachs、部分 Arabs | 君士坦丁…

### 54. item_id: 9d5aefe80235fe66
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…dz Yeghern）、1916 年由麦加谢里夫侯赛因·本·阿里（الشريف حسين بن علي）领导的阿拉伯大起义（与 T. E. Lawrence、赛克斯—皮科协定纠缠在一起…

### 55. item_id: 91e4cf760e986e71
- 片段：`πληθυσμών`
- 文字系统：Greek
- 上下文：… Türkiye 与 Ελλάδα 于 1923 年进行强制人口交换（μεταλλαγή πληθυσμών）。\n- Bosna、Makedonya、Erdély/Transilvania、Koso…

### 56. item_id: b0cccc29ad6ec55f
- 片段：`България`
- 文字系统：Cyrillic
- 上下文：…时申报独立 | 无外部战败，纯内生分裂 |\n| 继承实体 | Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة الع…

### 57. item_id: 1f4577d4fc3a0844
- 片段：`въстание`
- 文字系统：Cyrillic
- 上下文：…选罗马尼亚君主 | 罗马尼亚人 |\n| 1876 | 保加利亚四月起义（Aprilsko въстание） | 保加利亚人 |\n| 1877–78 | 俄土战争，《圣斯特凡诺条约》与《柏林条约》…

### 58. item_id: 56904cc9d03be4de
- 片段：`греко-католицька`
- 文字系统：Cyrillic
- 上下文：…礼天主教徒（Ukrainian Greek Catholics / Українська греко-католицька церква）与犹太社区。约瑟夫主义（Josephinismus）把教会置于国家之下，用…

### 59. item_id: 9a0be364c588fac4
- 片段：`Հնչակ`
- 文字系统：Armenian
- 上下文：…Botev、1876 Априлско въстание；\n- **Հայաստան**：Հնչակ (Hunchak, 1887)、Դաշնակցություն (Dashnaktsuty…

### 60. item_id: d3bbd41fd2ef6153
- 片段：`Մեծ`
- 文字系统：Armenian
- 上下文：…  \n1915 年对亚美尼亚人的强制迁徙与大屠杀（Armenian Genocide / Մեծ Եղեռն），以及随后对亚述人（Āthorāyē / ܐܬܘܪܝܐ）、希腊东正教徒的驱逐…

### 61. item_id: e677da2241928196
- 片段：`بغداد`
- 文字系统：Arabic
- 上下文：…نى سلطان سليمان）时代，疆域从 Buda 延伸到巴格达（Baghdad / بغداد）、从阿尔及尔（Cezayir / Alger）延伸到也门（Yemen）。\n\n统一首先靠*…

### 62. item_id: 9b73bc08d31ca96e
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…Obrenović | 首个事实自治的巴尔干实体 |\n| 1821 | Ελληνική Επανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρος Υψηλάντης…

### 63. item_id: 17c0e003f8dd846c
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…纳印刷革命歌谣与地图，设想一个包含多族群的"希腊共和国"；\n- **友谊社（Φιλική Εταιρεία / Filiki Eteria）** 1814 年成立于**敖德萨（Odessa）**—…

### 64. item_id: 9019a755a6460abc
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…ter（官员）**在 Wien、Prag、Budapest、Lemberg（Lwów / Львів）、Krakau、Zagreb、Triest 使用不同语言，但公文最终以德语上报。**k.…

### 65. item_id: 1339e0289b47e14b
- 片段：`Οικουμενικός`
- 文字系统：Greek
- 上下文：…所有臣民成为穆斯林。米勒特制度承认希腊正教会（Rum Millet，由君士坦丁堡普世牧首 Οικουμενικός Πατριάρχης 领导）、亚美尼亚使徒教会（Ermeni Millet）、犹太社群（…

### 66. item_id: eced121456fafa23
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…n）——遍布 Vienna、Prague、Budapest、Lemberg（Lwów / Львів）\n\n其统一机制主要有：\n\n#### 2.1.1 王朝忠诚（Kaisertreue）\n\n哈…

### 67. item_id: 1360b7fdccaefc38
- 片段：`Скопје`
- 文字系统：Cyrillic
- 上下文：…ya）一线。埃迪尔内（Edirne / Adrianople）、斯科普里（Üsküp / Скопје）、比托拉（Manastır / Битола）易手，意味着帝国失去了其最重要的基督教人口…

### 68. item_id: b2d626ffd0ce6b8c
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…层作为黏合剂**。Wien、Budapest、Prag、Lemberg / Lwów / Львів、Czernowitz / Cernăuți / Чернівці 的犹太德语或犹太马扎尔…

### 69. item_id: 07a891c82079f565
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：… Stjepan Radić；在 Lwów 有波兰贵族与乌克兰民族运动（Руська / Українська）的对峙；在 Innsbruck、Bozen / Bolzano / Bulsan 有 D…

### 70. item_id: f216620676ea2dc0
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：… Lodomerien（1772 瓜分波兰后并入，首府 Lemberg / Lwów / Львів）、Bukowina（Czernowitz / Cernăuți / Чернівці）、…

### 71. item_id: 1e435e65983fed3c
- 片段：`Априлско`
- 文字系统：Cyrillic
- 上下文：…**先有教会，后有国家**；Vasil Levski、Hristo Botev、1876 Априлско въстание；\n- **Հայաստան**：Հնչակ (Hunchak, 188…

### 72. item_id: fe3761172fa6f4b8
- 片段：`باشا`
- 文字系统：Arabic
- 上下文：…reekness。1830 年代，Muhammad Ali Pasha（محمد علي باشا, Mehmed Ali）以 Egypt 为基地几乎吞并 Syria，直到 1840 年伦…

### 73. item_id: ab70a90ba7eb15fe
- 片段：`Αλέξανδρος`
- 文字系统：Greek
- 上下文：…Hellenic」民族身份；伊普西兰蒂斯（Alexandros Ypsilantis / Αλέξανδρος Υψηλάντης）、科莱蒂斯（Ioannis Kolettis）等人成为符号。塞尔维亚…

### 74. item_id: a9cf8660b25843dc
- 片段：`Ανταλλαγή`
- 文字系统：Greek
- 上下文：…最终边界由伦敦、巴黎和安卡拉共同划定。\n- 1923 希土人口交换（Mübadele / Ανταλλαγή）：约 120 万东正教徒与 40 万穆斯林被按**宗教标准**强制迁移，用以制造**民族…

### 75. item_id: c3567f42a1a49ef9
- 片段：`Κολοκοτρώνης`
- 文字系统：Greek
- 上下文：…/ Одесса）密谋， Theodoros Kolokotronis（Θεόδωρος Κολοκοτρώνης）在伯罗奔尼撒（Peloponnese / Πελοπόννησος）作战，而爱奥尼亚群岛…

### 76. item_id: 4cc975711faf0d1a
- 片段：`יהודים`
- 文字系统：Hebrew
- 上下文：…ische szlachta、Croatian velikaši。犹太人（Juden / יהודים）在 Joseph II 的 Toleranzpatent 之后逐渐进入城市职业，成为帝国…

### 77. item_id: 35828e153ddcb394
- 片段：`Μεσολόγγι`
- 文字系统：Greek
- 上下文：…n Islands）、纳夫普利翁（Nafplio）、米索隆吉（Missolonghi / Μεσολόγγι）成为欧洲浪漫主义投射的舞台。拜伦（George Gordon Byron）死在 Miss…

### 78. item_id: 9bca3960f29031cb
- 片段：`Хилендарски`
- 文字系统：Cyrillic
- 上下文：…š Obrenović）领导下形成自治公国；保加利亚在帕伊西·希伦达尔斯基（Паисий Хилендарски）的史书传统与后来的四月起义（Априлско въстание, 1876）中建构民族叙…

### 79. item_id: 3cd9593a9bc96352
- 片段：`Битола`
- 文字系统：Cyrillic
- 上下文：…ianople）、斯科普里（Üsküp / Скопје）、比托拉（Manastır / Битола）易手，意味着帝国失去了其最重要的基督教人口实验室。\n\n**4. 阿拉伯省份：从乌玛到“阿…

### 80. item_id: 4a10c4163b729402
- 片段：`Ρωμιοί`
- 文字系统：Greek
- 上下文：…-|\n| Rum milleti（东正教） | 君士坦丁堡普世牧首（Fener 区） | Ρωμιοί/Greeks、Bulgari、Srbi、Vlachs/Aromanians、部分 Ara…

### 81. item_id: ccb39a99929acae0
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…力 |\n| 1875–1878 | 波黑起义、保加利亚四月起义 | Bošnjaci / Българи | Hristo Botev、Vasil Levski（前驱） | Rusya；柏林会议…

### 82. item_id: a2eaa7d2a7a4bbb5
- 片段：`Յեղափոխական`
- 文字系统：Armenian
- 上下文：…家」。** 1908 年革命曾让 Armenian Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն）、Arabists、Albanian notables 产生…

### 83. item_id: acaf241fb170191e
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…接统治。\n\n**第五，城市与商路把族群编织进同一市场。** 萨洛尼卡（Selanik / Θεσσαλονίκη / Thessaloniki）、士麦那（İzmir / Smyrna）、阿勒颇（Hale…

### 84. item_id: 884a4498f3b62669
- 片段：`поље`
- 文字系统：Cyrillic
- 上下文：…eylik 的持续战争。1389 年科索沃战役（Kosovo, 塞尔维亚语 Косово поље / Kosovo Polje）与 1453 年穆罕默德二世（Mehmed II, Fat…

### 85. item_id: 350f74aef0b92054
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…界大战中的阿拉伯起义（**Sharif Hussein bin Ali / الحسين بن علي** 在 **Mecca** 起事，其子 **Faisal** 与 **Abdul…

### 86. item_id: 1042577de47067f6
- 片段：`Հայեր`
- 文字系统：Armenian
- 上下文：…美尼亚使徒教会米勒特（Ermeni millet）涵盖亚美尼亚人（Armenians / Հայեր）及部分东方基督徒；犹太米勒特（Yahudi millet）容纳塞法迪犹太人（Sephar…

### 87. item_id: 069fa46a40e4821e
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…伐克人（Slováci）、波兰人（Polacy）、鲁塞尼亚人/乌克兰人（Rusyny / Українці）、罗马尼亚人（Români）、斯洛文尼亚人（Slovenci）、克罗地亚人（Hrvati…

### 88. item_id: 11f75fe8a5ec1f5d
- 片段：`България`
- 文字系统：Cyrillic
- 上下文：…战时驱逐把容器砸碎。继承者是民族国家与委任统治：Türkiye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立…

### 89. item_id: d4a84ec58e7afe5b
- 片段：`Борислав`
- 文字系统：Cyrillic
- 上下文：…港口到 Prag（Praha）的工业、到 Galizien 的石油（Borysław / Борислав），存在真实的物质相互依赖。\n\n这不是民族融合，而是**把民族问题程序化**：你可以通过议…

### 90. item_id: c590fe3a08dd6531
- 片段：`Шевченко`
- 文字系统：Cyrillic
- 上下文：… / малоросійська мова) 在加利西亚的塔拉斯·舍甫琴科 (Тарас Шевченко) 传统下逐渐脱离波兰语和俄语。\n\n> **一旦农民和市民都开始用一种"自己的高级语言"来…

### 91. item_id: 05ad9de6d50165f6
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…n Rumelia / Източна Румелия）、马其顿（Macedonia / Μακεδονία / Македонија）变成相互争夺的民族地图。\n\n**第二层：改革本身的悖论（Tan…

### 92. item_id: addfa33db6d78e39
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…p）；两次巴尔干战争（Balkan Savaşları）使马其顿（Makedonya / Μακεδονία）、萨洛尼卡、约阿尼纳（Ioannina / Yanya）、科索沃、斯库台（Shkodër…

### 93. item_id: 5efdaf522852c743
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…的转化：\n\n- 希腊：Rigas Feraios 的《Θούριος》战歌、敖德萨成立的 Φιλική Εταιρεία（友谊社），1821 年起义，1830 年独立。\n- 塞尔维亚：Kara…

### 94. item_id: f109a2f8101ca8a1
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…族一国家的外部模板与战争催化剂。**  \n1821 年起的希腊独立战争（Ελληνική Επανάσταση），有爱琴海岛民、摩里亚（Morea / Πελοπόννησος）的科洛科特罗尼斯（Th…

### 95. item_id: f011109c8135b97d
- 片段：`کورد`
- 文字系统：Arabic
- 上下文：…人（Bošnjaci）；\n- 阿拉伯世界的阿拉伯人（العرب）、库尔德人（Kurd / کورد）、德鲁兹（Druze）、马龙派（Maronites）等；\n- 安纳托利亚东部与高加索边缘…

### 96. item_id: 12062189b7ee1b1a
- 片段：`Κύπρος`
- 文字系统：Greek
- 上下文：…ngress, 1878）上割让。英国先扶奥斯曼以堵俄国，后在塞浦路斯（Kıbrıs / Κύπρος）、埃及（1882年占领）取得据点。法国深耕黎巴嫩（Lubnān）马龙派（Maronite…

### 97. item_id: fe600a9a3417bd24
- 片段：`Κωνσταντινουπόλεως`
- 文字系统：Greek
- 上下文：…位。Rum millet（希腊正教徒，由 Οικουμενικό Πατριαρχείο Κωνσταντινουπόλεως 牧首代表）、Ermeni millet（亚美尼亚使徒教会）、Yahudi millet（…

### 98. item_id: daa1e6fc3d6d34a0
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…k（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）、Halep（Aleppo / حلب）、Şam（Damascus / دمشق）、Ka…

### 99. item_id: ed41d2c741c585f8
- 片段：`Соколовић`
- 文字系统：Cyrillic
- 上下文：…vşirme 出身者可以成为 Sokollu Mehmed Paşa（Sokollu / Соколовић）；一个克里米亚的 Tatar 可以成为边防盟邦。这种「去民族化的仕途」推迟了现代民族精英…

### 100. item_id: 5d6c10bcb53438e6
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…witz, 1699）失去匈牙利大部。18–19 世纪与俄罗斯帝国（Российская империя）反复开战：库楚克—凯纳尔吉（Küçük Kaynarca, 1774）使俄国获得对“希腊…

### 101. item_id: 9a0430128234dc68
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…nnsbruck、Graz、Triest（Trieste）、Lemberg（Lwów / Львів / Lwów）编进同一套财政与兵役行政。\n\n**第二，贵族等级会议（Stände / D…

### 102. item_id: a10a96545a4e9816
- 片段：`Ἑλλάδος`
- 文字系统：Greek
- 上下文：…（Πελοπόννησος）为节点，最终在欧洲列强干预下诞生 Βασίλειον τῆς Ἑλλάδος。此后不是“希腊例外”，而是模板：Serbiya / Србија 在 Karađorđe…

### 103. item_id: 40fe44575e41eac8
- 片段：`البصرة`
- 文字系统：Arabic
- 上下文：…）。埃及的马穆鲁克残余、巴格达（Baghdad / بغداد）到巴士拉（Basra / البصرة）的伊拉克平原、的黎波里（Trablusgarp）、阿尔及尔（Cezayir / Alge…

### 104. item_id: 15d8642640d94fce
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…亚人、克罗地亚人纳入帝国，却没有给他们在双元结构中的位置。萨拉热窝（Sarajevo / Сарајево）成为南斯拉夫主义、塞尔维亚民族主义与帝国警察国家的对撞点。1914年6月28日 Gavr…

### 105. item_id: 2613badd169d415c
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…享波希米亚王冠地；波兰人与乌克兰人/鲁塞尼亚人在利沃夫（Lemberg / Lwów / Львів）争夺大学与街头；匈牙利境内除马扎尔人外，有特兰西瓦尼亚萨克森人（Siebenbürger…

### 106. item_id: e1e447108aaccb4d
- 片段：`Ἑλλάς`
- 文字系统：Greek
- 上下文：…815 Miloš Obrenović → 1830 自治 → 1878 独立；\n- **Ἑλλάς**：Filiki Eteria（敖德萨，1814）、Rigas Feraios 的理念、…

### 107. item_id: 6aba1a16a09316d4
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…(Praha)、布达佩斯、克拉科夫 (Kraków)、伦贝格 (Lemberg/Lwów/Львів)、萨拉热窝 (Sarajevo)、里雅斯特 (Trieste) 通过铁路、多瑙河航运与关…

### 108. item_id: f82398e5998df26b
- 片段：`ירושלים`
- 文字系统：Hebrew
- 上下文：…| Selim I、Makkah、Madīnah、al-Quds（Jerusalem / ירושלים） | 阿拉伯穆斯林 | 宗教正当性 |\n| 行省契约 | ayan 地方显贵、埃及 Ma…

### 109. item_id: 1aa77860709c0b7c
- 片段：`Πατριαρχεῖον`
- 文字系统：Greek
- 上下文：…um milleti**（东正教米勒特）：由君士坦丁堡普世牧首（Οἰκουμενικὸν Πατριαρχεῖον）统辖，实际包含希腊人、保加利亚人、塞尔维亚人、罗马尼亚人、阿尔巴尼亚东正教徒——**注意…

### 110. item_id: 1fe003341fb1e7f0
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…第一次塞尔维亚起义。\n- **1821–1829 年**：希腊独立战争（Ελληνική Επανάσταση），Alexandros Ypsilantis、Theodoros Kolokotroni…

### 111. item_id: 4b2fb75c6cc5a41d
- 片段：`Народна`
- 文字系统：Cyrillic
- 上下文：…II Rzeczpospolita），东部经短命的 Західно-Українська Народна Республіка 后并入波兰。\n- Cisleithanien 剩下的德语核心成为 …

### 112. item_id: 7b10d77c3a82df5d
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…ria\n- Jews：在 Wien、Budapest、Prag、Czernowitz / Чернівці 的德语或意第绪公共空间中极为重要\n\n> 哈布斯堡的统一术是“承认多元、但不承认各民族平等…

### 113. item_id: 40aafa27098ce7e3
- 片段：`Α`
- 文字系统：Greek
- 上下文：…ević）、希腊的康斯坦丁一世（Constantine I / Κωνσταντίνος Αʹ）、黑山的尼古拉一世（Nikola I Petrović-Njegoš）组成巴尔干同盟，…

### 114. item_id: a0728a746ce0a3de
- 片段：`рука`
- 文字系统：Cyrillic
- 上下文：…维亚王国（Kraljevina Srbija）；\n- 塞尔维亚民族主义组织 **Црна рука**（黑手会）活跃；\n- 1914 年 6 月 28 日，19 岁的波斯尼亚塞族青年 **…

### 115. item_id: 4e71982c9df4e8c9
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…casus** 多线崩溃。**Sharif Hussein bin Ali（الحسين بن علي）** 在 **Mecca** 起事，**T. E. Lawrence** 只是外…

### 116. item_id: e2d45b48b3728258
- 片段：`народ`
- 文字系统：Cyrillic
- 上下文：…它试图把俄罗斯人、乌克兰人、格鲁吉亚人、塔吉克人重新塑造成"苏联人民（советский народ）"这一新的政治身份。学校教育、军队服役、俄语普及、共青团—少先队体系，都在制造一个跨民族…

### 117. item_id: b8c7246a5d5484a3
- 片段：`القدس`
- 文字系统：Arabic
- 上下文：…am、Beyrut、Bağdat、Kudüs（Jerusalem / ירושלים / القدس）不再把伊斯坦布尔当作唯一前途。\n- **战败与条约。** 《Sèvres》（1920）几…
