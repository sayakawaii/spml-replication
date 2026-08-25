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

### 1. item_id: 9929866a5ed56ff2
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…us** 多线崩溃。**Sharif Hussein bin Ali（الحسين بن علي）** 在 **Mecca** 起事，**T. E. Lawrence** 只是外部催化剂…

### 2. item_id: 7db86c7f2c815a3e
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…发动起义，获得自治。\n- **1821–1832 年**：希腊独立战争（Ελληνική Επανάσταση），在英、法、俄干预下，希腊（Ελλάδα / Yunanistan）独立。\n- **18…

### 3. item_id: 5b36570499834d0a
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…权；阿拉伯人中，侯赛因·本·阿里（Ḥusayn ibn ʿAlī / الحسين بن علي）在麦加发动 1916 年起义（Arab Revolt），费萨尔（Faisal / فيص…

### 4. item_id: 554ecd6349b68e45
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…ti**（犹太米勒特）：包括 1492 年被西班牙驱逐后来到萨洛尼卡（Selanik / Θεσσαλονίκη）的塞法迪犹太人（Sefarad）；\n- 穆斯林（Müslüman）本身包括土耳其人（Tü…

### 5. item_id: bc07dec5abc386ee
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…syny / Українці）、犹太人、德意志人 | Lemberg / Lwów / Львів | 1772 年后的瓜分波兰遗产 |\n| Dalmatien, Küstenland, …

### 6. item_id: 92eb68f12f98db7f
- 片段：`المدينة`
- 文字系统：Arabic
- 上下文：…im I 征服马穆鲁克埃及、取得麦加 Mecca / مكة 与麦地那 Medina / المدينة 保护权之后），使阿拉伯诸省、北非马格里布（Maghreb）与安纳托利亚共享同一套神圣主权…

### 7. item_id: 6d9e3b809cc405ce
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…；\n- 乌克兰/鲁塞尼亚：Mykhailo Hrushevsky 在利沃夫（Lwów / Львів）活动；\n- 犹太复国主义：Theodor Herzl 在维也纳成书《Der Judens…

### 8. item_id: cca4d5c3bdc022c6
- 片段：`српски`
- 文字系统：Cyrillic
- 上下文：…|\n|---|---|---|\n| 1804 / 1815 | Прво / Друго српски устанак（第一、第二次塞尔维亚起义），Karađorđe Petrović、Mil…

### 9. item_id: 4fd9c23fb9ba347c
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…人（Slováci）、波兰人（Polacy）、鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）、罗马尼亚人（Români）、克罗地亚人（Hrvati）、塞尔维亚人、斯洛文尼亚人（Sl…

### 10. item_id: 4c2c843ebee9067e
- 片段：`Ιδέα`
- 文字系统：Greek
- 上下文：…亚（Filiki Eteria）动员，1830年希腊王国独立；“伟大理想”（Μεγάλη Ιδέα / Megali Idea）指向士麦那与小亚细亚西岸。\n- **塞尔维亚人（Srbi）*…

### 11. item_id: 0ac2b015f9efe7b3
- 片段：`Առաքելական`
- 文字系统：Armenian
- 上下文：…e）是关键中介。\n2. **Millet-i Ermeni**：亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）及后来分立的天主教、新教亚美尼亚人。\n3. **Yahudi mille…

### 12. item_id: 6b312d9a8139107f
- 片段：`народ`
- 文字系统：Cyrillic
- 上下文：…：\n\n### 一、缺乏真正的「共同民族认同」\n\n苏联试图用「苏联人民（советский народ）」，南斯拉夫用「南斯拉夫人」，大哥伦比亚用「哥伦比亚公民」来塑造超越性认同，但这些概念都…

### 13. item_id: a11bbc87a955d652
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…现自己在教会上仍受希腊牧首压制，于是推动 1870 年保加利亚主教区（Българска екзархия）；塞尔维亚人、希腊人则把平等理解成「我们也可以有自己的国家」。青年土耳其党人（Jön T…

### 14. item_id: ce682dddf906f9e0
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：… Istrien / Istria）、加利西亚（Galizien / Galicja / Галичина）、布科维纳（Bukowina / Bucovina）、达尔马提亚（Dalmatien /…

### 15. item_id: 2ae1f3584c14f450
- 片段：`Αλέξανδρος`
- 文字系统：Greek
- 上下文：… Ελληνική Επανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρος Υψηλάντης | 米利特制的道德破产：牧首 Γρηγόριος Ε΄ 被处死 |\n…

### 16. item_id: 1b011ef1d9da294f
- 片段：`Θεόδωρος`
- 文字系统：Greek
- 上下文：…λοπόννησος）的科洛科特罗尼斯（Theodoros Kolokotronis / Θεόδωρος Κολοκοτρώνης），也有欧洲 philhellenes。1830 年前后塞尔维亚…

### 17. item_id: d82f34d1f3070d03
- 片段：`دولت`
- 文字系统：Arabic
- 上下文：…国（Ottoman Empire / *Osmanlı İmparatorluğu* / دولت عليه عثمانیه）、哈布斯堡帝国（Habsburgermonarchie，186…

### 18. item_id: cce4b9c64897bc3b
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…iak 以及犹太人（尤其是 Wien、Budapest、Lemberg / Lwów / Львів 的城市犹太人）。\n\n### 2.1 统一起来的机制\n\n**联姻与复合君主制（compos…

### 19. item_id: 08dcf00936c2b555
- 片段：`Հայեր`
- 文字系统：Armenian
- 上下文：…nbul | millet, 商路 | 东正教民政、贸易 |\n| Ermeniler / Հայեր | Doğu Anadolu, Kilikya, İstanbul | millet, …

### 20. item_id: 8e12108ae0112ba7
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…）与短命议会，被阿卜杜勒哈米德二世（Abdülhamid II / عبد الحميد ثانى）中止。哈米德改用泛伊斯兰、电报、汉志铁路（Hicaz Demiryolu）与密探政治来重…

### 21. item_id: 923777875013a7d8
- 片段：`ї`
- 文字系统：Cyrillic
- 上下文：…ováci**（斯洛伐克人）、**Poljaki/Polacy**（波兰人）、**Ukraїnci/Rusini**（乌克兰人/鲁塞尼亚人）、**Slovenci**（斯洛文尼亚人）…

### 22. item_id: ac16f92d2d5b930e
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…phardim）在 1492 年后大量迁入 Selânik（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）。\n4. 穆斯林内部亦非铁板一块：Türk…

### 23. item_id: 5f573065aaca1f8a
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：… 世纪末安纳托利亚西北边疆的加齐（gazi）武装。Osman I（Osman Gazi， عثمان الاول）及其继承人 Orhan、Murad I、Bayezid I（Yıldırım…

### 24. item_id: 7060c203acce2c12
- 片段：`τῆς`
- 文字系统：Greek
- 上下文：…是古希腊人的后裔"为号召，得到英国、法国、俄国干预，最终催生希腊王国（Βασίλειον τῆς Ἑλλάδος）。\n2. **保加利亚人从 Rum Millet 中分离**：1870 …

### 25. item_id: 95100209c875b837
- 片段：`Κύπρος`
- 文字系统：Greek
- 上下文：…尔维亚、黑山、罗马尼亚独立，保加利亚自治，波斯尼亚由奥匈占领，塞浦路斯（Cyprus / Κύπρος / Kıbrıs）转入英国。第一次世界大战的赛克斯—皮科协定（Sykes–Picot）、…

### 26. item_id: 0ee6a1d962993e55
- 片段：`Соколовић`
- 文字系统：Cyrillic
- 上下文：…eylerbeyi、Vizier。Sokollu Mehmed Pasha（Бајица Соколовић / Bajica Sokolović, 出身于今日 Bosnia 附近的 Sokolov…

### 27. item_id: 12c3584dcc4d043c
- 片段：`Брусилов`
- 文字系统：Cyrillic
- 上下文：…  \n前线在加利西亚对抗布鲁西洛夫（Aleksei Brusilov / Алексей Брусилов）攻势，在伊松佐河（Isonzo / Soča）对抗意大利，在塞尔维亚对抗拉多米尔·普特尼…

### 28. item_id: 29b70ed2688cf695
- 片段：`Υψηλάντης`
- 文字系统：Greek
- 上下文：…ιος Κοραῆς）、Alexandros Ypsilantis（Αλέξανδρος Υψηλάντης）、Theodoros Kolokotronis（Θεόδωρος Κολοκοτρώνη…

### 29. item_id: 5ab26e1eafe33d45
- 片段：`Србија`
- 文字系统：Cyrillic
- 上下文：…çülük 与战时驱逐把容器砸碎。继承者是民族国家与委任统治：Türkiye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر…

### 30. item_id: 98548df7edf28699
- 片段：`الموارنة`
- 文字系统：Arabic
- 上下文：…及（1882年占领）取得据点。法国深耕黎巴嫩（Lubnān）马龙派（Maronite / الموارنة）。奥匈则盯住波斯尼亚—黑塞哥维那（Bosna i Hercegovina）。帝国的边疆变…

### 31. item_id: e0967bcc1f8c66e8
- 片段：`أرطغرل`
- 文字系统：Arabic
- 上下文：…代意义上的“土耳其民族国家”在征服邻居，而是一个以**Osman I（ عثمان بن أرطغرل ）**家族为核心、吸收安纳托利亚（Anatolia / Anadolu）突厥—伊斯兰边疆…

### 32. item_id: e8005e9349e125fb
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…兰（Ruthenen）：Taras Ševčenko 的影响经 Lemberg/Lwów/Львів 传入 Galizien。\n\n> Palacký 1848 年拒绝出席 Frankfurt…

### 33. item_id: 7d4858462caa1b6d
- 片段：`السلطان`
- 文字系统：Arabic
- 上下文：…切里（Yeniçeri，Janissaries）：从巴尔干基督教村庄定期征召男童，转化为 السلطان的奴仆精英。他们的「无根」恰恰是中央集权的条件——他们不属于任何地方贵族世家。\n- **卡…

### 34. item_id: d992c7f9e2332d92
- 片段：`Φανάρι`
- 文字系统：Greek
- 上下文：…amanlı、部分保加利亚人与阿尔巴尼亚人曾被纳入 | İstanbul（Fener / Φανάρι）、Selanik（Θεσσαλονίκη）、İzmir（Σμύρνη）、Trabzon（…

### 35. item_id: 04310f3ff3d08346
- 片段：`Κωνσταντινούπολη`
- 文字系统：Greek
- 上下文：…ltan Mehmet）于 1453 年攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολη，后称 İstanbul），把一座“世界城市”变成帝国的首都与象征中心。此后，塞利姆一世（…

### 36. item_id: cd13d14e99293cc6
- 片段：`Κοραῆς`
- 文字系统：Greek
- 上下文：…（Ρήγας Φεραίος）、Adamantios Korais（Ἀδαμάντιος Κοραῆς）、Alexandros Ypsilantis（Αλέξανδρος Υψηλάντης）…

### 37. item_id: 7a3199c42adae278
- 片段：`партизан`
- 文字系统：Cyrillic
- 上下文：…题、马其顿问题、科索沃的阿族问题。一九四一年轴心国入侵后，国家碎裂，乌斯塔沙、切特尼克、 партизан 之间的残杀，使「共同国家」的道德基础严重受损。\n\n真正把南斯拉夫再次联合起来的，是铁托领…

### 38. item_id: 13f95ef17aee51ca
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…σαλονίκη，土耳其语 Selânik）、伊兹密尔（İzmir / Smyrna / Σμύρνη）。  \n   库尔德人（Kurd / Kurdên）、阿拉伯人（ʿArab / عرب）…

### 39. item_id: 17adf83d527eeb92
- 片段：`آل`
- 文字系统：Arabic
- 上下文：…）** 进入 **Damascus**；同时 **Ibn Saud（عبد العزيز آل سعود）** 在 **Najd** 扩张。阿尔巴尼亚人 **Ismail Qemali…

### 40. item_id: c20cce3d564d82ec
- 片段：`بغداد`
- 文字系统：Arabic
- 上下文：…（iltizam）和世袭艾扬（ayan）。埃及的马穆鲁克残余、巴格达（Baghdad / بغداد）到巴士拉（Basra / البصرة）的伊拉克平原、的黎波里（Trablusgarp）…

### 41. item_id: cde43b16741892ec
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…alicia（Galizien / Galicja，含 Lwów / Lemberg / Львів）**、**Bukovina（Czernowitz / Chernivtsi / Cern…

### 42. item_id: 6f5614b741cdcacc
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…\n| Rum milleti（东正教） | 君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης） | Fener（芬内尔区） | 希腊人、保加利亚人、塞尔维亚人、罗马尼亚人、阿尔巴尼亚…

### 43. item_id: e4a19adc057e582a
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…im I 之后哈里发名号被强调）使奥斯曼统治获得一种跨族群的伊斯兰正当性。宫廷语言长期是 عثمانlı Türkçesi，但行政与外交中希腊语、阿拉伯语、波斯语、塞尔维亚—克罗地亚语、亚美…

### 44. item_id: 66670e36345fe2fd
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…腊正教徒被纳入 *Rum millet*，由君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης）管理民政与宗教；亚美尼亚使徒教会有 *Ermeni millet*；犹太人有 *Yahu…

### 45. item_id: 3d5da1c97feccb66
- 片段：`поље`
- 文字系统：Cyrillic
- 上下文：…劫掠）转化成持续扩张。1389 年 Kosovo Polje（Kosovo，Косово поље）之战、1453 年 Mehmed II（Fatih Sultan Mehmet）攻陷 K…

### 46. item_id: 29d1c6d3ce46fb13
- 片段：`корениза́ция`
- 文字系统：Cyrillic
- 上下文：…其命名的共和国，配套本民族的文字、学校、剧院、科学院、干部体系（1920 年代的"本土化/корениза́ция"政策），甚至在护照第五栏登记个人民族成分。这是一种"以民族形式承载社会主义内容"的设计—…

### 47. item_id: d943a5da16a180fd
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…meni 人口。\n- 阿拉伯：Sharif Hussein bin Ali（الحسين بن علي）在 Mekke 的起义、Faisal（فيصل）与 T. E. Lawrence…

### 48. item_id: 1abe1715b2264794
- 片段：`Հայաստան`
- 文字系统：Armenian
- 上下文：…ski、Hristo Botev、1876 Априлско въстание；\n- **Հայաստան**：Հնչակ (Hunchak, 1887)、Դաշնակցություն (Dash…

### 49. item_id: 93ea0da977665021
- 片段：`عليه`
- 文字系统：Arabic
- 上下文：…oman Empire / *Osmanlı İmparatorluğu* / دولت عليه عثمانیه）、哈布斯堡帝国（Habsburgermonarchie，1867年后为奥…

### 50. item_id: 932c127e7de32ab9
- 片段：`анс`
- 文字系统：Cyrillic
- 上下文：…aj 的伊利里亚运动（Ilirski pokret）。\n- 罗马尼亚：Blaj 大会（Trансilvania 的 Avram Iancu）。\n\n### （2）1867 年妥协（Ausg…

### 51. item_id: 1465c35b9b833ab2
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…*Prag / Praha / Prága**\n- **Lemberg / Lwów / Львів / Львов**\n- **Krakau / Kraków**\n- **Preßburg…

### 52. item_id: ac8d313b512e003c
- 片段：`برقة`
- 文字系统：Arabic
- 上下文：…年后巴尔干大片丧失；1911年意大利夺取的黎波里塔尼亚与昔兰尼加（Cyrenaica / برقة）；1912–1913年巴尔干战争使萨洛尼卡落入希腊、科索沃（Kosovo / Kosov…

### 53. item_id: 2c5f7b0d0805b043
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…a）、萨格勒布（Zagreb / Agram）、伦贝格（Lemberg / Lwów / Львів）变成奥地利行省，而是保留各地饮食会议、贵族特权与法律。约瑟夫二世（Joseph II）的…

### 54. item_id: ad2230ef277d1b47
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：… 统一起来的机制\n\n奥斯曼国家起于 13–14 世纪安纳托利亚西北边疆。Osman I（ عثمان غازى）与 Orhan（اورخان）凭借 gazi 圣战边疆逻辑、部落联盟与对拜占庭…

### 55. item_id: 96759b462a8b8a6b
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…ezd）、Zagreb 的 ban Josip Jelačić、Lemberg（Lwów/Львів）的波兰人与鲁塞尼亚人（Rusyny）同时行动。\n- 关键在于：**这些运动彼此冲突**。…

### 56. item_id: dcea87608ed69cba
- 片段：`Φεραίος`
- 文字系统：Greek
- 上下文：…念：民族主义作为"进口技术"\n\n- **希腊**：Rigas Feraios（Ρήγας Φεραίος）在维也纳印制革命宣传品；Odessa 的秘密会社 Filiki Eteria（Φιλικ…

### 57. item_id: ce5ee1556be05859
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…译成 Greekness。1830 年代，Muhammad Ali Pasha（محمد علي باشا, Mehmed Ali）以 Egypt 为基地几乎吞并 Syria，直到 18…

### 58. item_id: 77bb98eef8e9d7a2
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…–1830 年希腊独立，把 Rum millet 中最具商业网络与欧洲同情的部分撕裂出去；Φιλική Εταιρεία、Ypsilantis、Kapodistrias、后来的 Otto 王朝…

### 59. item_id: 68276281261d3b57
- 片段：`المدينة`
- 文字系统：Arabic
- 上下文：…克埃及（Mamlūk），获得麦加（Makkah / مكة）、麦地那（Madīnah / المدينة）的监护权，苏丹兼哈里发（Halife / خليفة）的双重身份为阿拉伯行省提供了宗教正…

### 60. item_id: 369ad93eb8528503
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…，是这种帝国大规模崩解的世纪：奥斯曼帝国、哈布斯堡帝国、俄罗斯帝国（Российская империя）、清帝国相继解体或转型；在美洲，由 Simón Bolívar 建立的大哥伦比亚仅仅存在…

### 61. item_id: 4c9cdfef967fbba4
- 片段：`Հայեր`
- 文字系统：Armenian
- 上下文：…ād）。要把突厥人、阿拉伯人、库尔德人（Kurds）、亚美尼亚人（Armenians / Հայեր）、希腊人（Rūm）、塞尔维亚人（Srbi）、保加利亚人（Българи）、阿尔巴尼亚人（…

### 62. item_id: 40b4074737b40c49
- 片段：`اول`
- 文字系统：Arabic
- 上下文：…**苏丹—哈里发的双重象征**  \n   尤其在塞利姆一世（Selim I / سليم اول）征服马amlūk埃及、希贾兹（Hijaz / الحجاز）之后，苏丹获得对麦加（Mak…

### 63. item_id: 4fbc87cc2e8c5649
- 片段：`فلسطين`
- 文字系统：Arabic
- 上下文：…（Balfour Declaration, 1917）又在巴勒斯坦（Filastin / فلسطين）插入犹太民族家园承诺。阿拉伯统一的梦想刚从奥斯曼躯壳里出来，就被殖民边界切碎——但这恰好…

### 64. item_id: 7ee52d020b7dcc25
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…尔）、**Selanik / Θεσσαλονίκη**（萨洛尼卡）、**İzmir / Σμύρνη**（士麦那 / 伊兹密尔）、**Beyrut**、**Şam**（大马士革）、**Bağ…

### 65. item_id: ba7279bfd267e796
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…（Ukrainians / Українці），利沃夫（Lemberg / Lwów / Львів）成为两套民族史诗的争夺地。的里雅斯特、的里雅斯特腹地的伊斯特拉（Istria / Ist…

### 66. item_id: 27b1b2816ba2fe05
- 片段：`قسطنطينية`
- 文字系统：Arabic
- 上下文：…等「受保护的人民」（dhimmī / zimmi）。在伊斯坦布尔（İstanbul，旧称 قسطنطينية / Constantinople）、萨洛尼卡（Selanik / Θεσσαλονίκη…

### 67. item_id: 29678fa43d644bc4
- 片段：`سوريا`
- 文字系统：Arabic
- 上下文：… 继承实体 | Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Ös…

### 68. item_id: b47adab54ba712cc
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：… / Shqiptarët）、波斯尼亚人（Bosniaks）、塞尔维亚人（Serbs / Срби）、保加利亚人（Bulgarians / Българи）的子弟，反而比安纳托利亚土著更接…

### 69. item_id: dcc13a3a63233f74
- 片段：`малоросійська`
- 文字系统：Cyrillic
- 上下文：…n Bărnuțiu 和 1848 年 Blaj 大会。\n- 乌克兰语 (Rusyn / малоросійська мова) 在加利西亚的塔拉斯·舍甫琴科 (Тарас Шевченко) 传统下逐渐脱…

### 70. item_id: 5a39173fb80e245e
- 片段：`мова`
- 文字系统：Cyrillic
- 上下文：…848 年 Blaj 大会。\n- 乌克兰语 (Rusyn / малоросійська мова) 在加利西亚的塔拉斯·舍甫琴科 (Тарас Шевченко) 传统下逐渐脱离波兰语和…

### 71. item_id: a3afe05b0c0a7549
- 片段：`рада`
- 文字系统：Cyrillic
- 上下文：…马尼亚的 **Andrei Șaguna**、乌克兰的 **Головна руська рада**（鲁塞尼亚最高委员会）。\n- 1848 革命：Franz Joseph 上台，Wind…

### 72. item_id: 4b516c0d459e17f1
- 片段：`دمشق`
- 文字系统：Arabic
- 上下文：…k（Thessaloniki / Θεσσαλονίκη）、Şam（Damascus / دمشق）、Bağdat（Baghdad / بغداد）、Kahire（Cairo / القا…

### 73. item_id: 80f3f5baa506a8ce
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…pest）、布拉格（Praha / Prag）、伦贝格（Lemberg / Lwów / Львів / Львов）、的里雅斯特（Trieste / Trst / Trieszt）之间，没…

### 74. item_id: 001d2fc94b8fd9f1
- 片段：`قانونى`
- 文字系统：Arabic
- 上下文：…利亚侯国变成跨洲帝国。Süleyman I（Kanuni Sultan Süleyman，قانونى سلطان سليمان）时代，疆域从 Buda 延伸到巴格达（Baghdad / بغ…

### 75. item_id: 92ef0c9fd7e25942
- 片段：`مكة`
- 文字系统：Arabic
- 上下文：…lūk埃及、希贾兹（Hijaz / الحجاز）之后，苏丹获得对麦加（Makkah / مكة）、麦地那（Madīnah / المدينة）两圣地的保护权。对阿拉伯语地区的穆斯林而言…

### 76. item_id: 873dfb947c2b95ea
- 片段：`Прво`
- 文字系统：Cyrillic
- 上下文：…年份 | 事件 | 意义 |\n|---|---|---|\n| 1804 / 1815 | Прво / Друго српски устанак（第一、第二次塞尔维亚起义），Karađor…

### 77. item_id: cd5e4baec9e414f9
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…服从同一种民族主义剧本。** **Sharif Hussein bin Ali（حسين بن علي）** 在 **Mecca / Makkah** 与 **Jeddah** 的起义…

### 78. item_id: 21fd70b063bda7a0
- 片段：`народ`
- 文字系统：Cyrillic
- 上下文：…高的技术性相互依赖。意识形态上则以"无产阶级国际主义""苏维埃人民"（советский народ）这一超民族身份，加上卫国战争的共同记忆，作为情感黏合剂。\n\n### 1.2 解体机制：黏…

### 79. item_id: 07f7d2cb77c4f9dc
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：…教育与行政语言之争、Galizien 的 Polnisch 对 Ruthenisch / Українська 的压制、Triest 的 Italiano 与 Slowenisch 冲突、Tirol …

### 80. item_id: fe945b09e19d5b0f
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…\n| 1821 | Ελληνική Επανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρος Υψηλάντης | 米利特制的道德破产：牧首 Γρηγόριο…

### 81. item_id: d7d148ebbfc76ca2
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：… / Львів** 一带的地方主导 | 乌克兰人 / 鲁塞尼亚人（**Rusini / Українці**） |\n\n### 2.2 解体的机制\n\n哈布斯堡的解体常被写成「一战战败所以垮了」。战…

### 82. item_id: 754afd9e500808f0
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…剧场（Národní divadlo）、伦贝格/利沃夫（Lemberg / Lwów / Львів）的波兰贵族与鲁塞尼亚/乌克兰农民、切尔诺维茨（Czernowitz / Chernivt…

### 83. item_id: 87835ee8e334fed7
- 片段：`и`
- 文字系统：Cyrillic
- 上下文：…n-Herzegowina（Bosnia and Herzegovina / Босна и Херцеговина）本为堵住塞尔维亚，却把 Sarajevo 变成火药库。1914 …

### 84. item_id: b30a4b32dacbc491
- 片段：`أمة`
- 文字系统：Arabic
- 上下文：…对阿拉伯语地区的穆斯林而言，伊斯坦布尔的权威至少部分来自**伊斯兰共同体（ümmet / أمة）**，而非「土耳其人统治阿拉伯人」这一后来被民族史改写的公式。\n\n3. **米勒特制度（…

### 85. item_id: 387b11391dca1928
- 片段：`محمد`
- 文字系统：Arabic
- 上下文：…配团结起来。\n\n1453年，Mehmed II（Fatih Sultan Mehmed， محمد ثانى）攻克 Κωνσταντινούπολις（Constantinople，后称 …

### 86. item_id: 9b1674468397a500
- 片段：`рука`
- 文字系统：Cyrillic
- 上下文：…波斯尼亚塞族青年，属 Mlada Bosna / Young Bosnia，与 Црна рука / Black Hand 有联系）在 Sarajevo 刺杀了皇位继承人 **Franz…

### 87. item_id: 6bfc88a07148c404
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…oš Obrenović 领导；\n   - 1821–1832 的 **Ελληνική Επανάσταση**（希腊独立战争），伦敦、巴黎、圣彼得堡以 Navarino 海战（1827）为节点介入…

### 88. item_id: e40a94b8294b0c25
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：…内说着 Deutsch、Magyar、Čeština、Slovenčina、Polski、Українська、Română、Hrvatski、Srpski、Slovenščina、Italiano、…

### 89. item_id: bf0ec1e32267c044
- 片段：`Θράκη`
- 文字系统：Greek
- 上下文：…则把骑兵西帕希（sipahi）绑在土地岁入上，使安纳托利亚高原、色雷斯（Trakya / Θράκη）与马其顿（Makedonya / Μακεδονία）的乡村被纳入财政—军事网络。\n\n*…

### 90. item_id: 2a364cc40cabd393
- 片段：`Υψηλάντης`
- 文字系统：Greek
- 上下文：…i Eteria**、**Alexander Ypsilantis（Αλέξανδρος Υψηλάντης）**、**Theodoros Kolokotronis（Θεόδωρος Κολοκοτ…

### 91. item_id: d7d6fa0b2e7226ca
- 片段：`أرطغرل`
- 文字系统：Arabic
- 上下文：…把差异制度化。\n\n关键人物与制度可列如下：\n\n- **Osman I（ عثمان بن أرطغرل ）** 与其后继者把边疆 **ghazi** 战争转化为王朝；**Mehmed II（F…

### 92. item_id: 0a145ab1f6a2d848
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：…| 波兰人（Polacy）与鲁塞尼亚人（Русини） | 加利西亚（Galicja / Галичина） |\n| 罗马尼亚人（Români） | 特兰西瓦尼亚（Ardeal / Erdély …

### 93. item_id: 61b03cd523b6da8e
- 片段：`יהודים`
- 文字系统：Hebrew
- 上下文：…Români、Hrvati、Srbi、Slovenci、Italiani、Juden / יהודים、Bosniaken / Bošnjaci。\n\n### 二、解体的机制\n\n哈布斯堡的解体常…

### 94. item_id: 8c6f0fcad4987fb8
- 片段：`Առաքելական`
- 文字系统：Armenian
- 上下文：…ριάρχης / Ecumenical Patriarch）；亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）有自己的 millet；犹太人（Yahudiler / Jews）在伊斯…

### 95. item_id: 821c6a074754f019
- 片段：`ملت`
- 文字系统：Arabic
- 上下文：…其人统治阿拉伯人」这一后来被民族史改写的公式。\n\n3. **米勒特制度（millet / ملت）**  \n   这是奥斯曼最常被引用、也最常被误解的统一术。它并非「民族联邦」，而是以*…

### 96. item_id: 4caa341ea9392664
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…去解释。十三世纪末至十四世纪初，**Osman I（Osman Gazi / عثمان بن أرطغرل）** 在安纳托利亚西北的 **Söğüt**、**Bursa** 一带，领…

### 97. item_id: 66121aa9d980969d
- 片段：`Екзархия`
- 文字系统：Cyrillic
- 上下文：…illet → 变成保加利亚、塞尔维亚民族运动的组织骨架（1870 年的保加利亚督主教区 Екзархия 是典型的"以宗教之名行民族之实"）；\n- 哈布斯堡的 Landtage 与相对宽松的出版…

### 98. item_id: 740623a321d9ee7a
- 片段：`народ`
- 文字系统：Cyrillic
- 上下文：…通过计划经济、统一军队、克格勃、俄语作为族际共通语，以及"苏联人民"（советский народ）这一超民族身份的意识形态建构，把不同民族拉入一个共同的经济—安全—意识形态共同体。\n\n#…

### 99. item_id: 5a0ce074bad9194c
- 片段：`Российская`
- 文字系统：Cyrillic
- 上下文：…瓦解，火器与常备军需要现金。与哈布斯堡、俄罗斯（Россійская имперія / Российская империя）、萨法维—卡扎尔波斯的长期战争消耗安纳托利亚人力。埃及在 Muḥamma…

### 100. item_id: d61570f575a3aa5a
- 片段：`Σμύρνη`
- 文字系统：Greek
- 上下文：…le）、萨洛尼卡（Selanik / Θεσσαλονίκη）、伊兹密尔（İzmir / Σμύρνη / Smyrna）等口岸城市，希腊商人、亚美尼亚中间人、犹太银行家族与穆斯林官员可以共存…

### 101. item_id: 3131a862fcce651a
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…完整主权 |\n| 波兰人（Galicia） | 在 **Lwów / Lemberg / Львів** 一带的地方主导 | 乌克兰人 / 鲁塞尼亚人（**Rusini / Українці…

### 102. item_id: 09a95c309df0043d
- 片段：`Србија`
- 文字系统：Cyrillic
- 上下文：…外部战败，纯内生分裂 |\n| 继承实体 | Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية ال…

### 103. item_id: d330a921ebe4755b
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…Hejaz** 的 **Sharif Hussein bin Ali（الحسين بن علي）** 起事、**Faisal** 与 **T. E. Lawrence** 所象征的外部…

### 104. item_id: 26327c567270b3c0
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…伯诸省：** 1916 年 Mekke 的 Hussein bin Ali（الحسين بن علي，Sharif of Mecca）发动 Arab Revolt；Faisal（في…

### 105. item_id: 7a0f76debbb87d70
- 片段：`Ελλάδα`
- 文字系统：Greek
- 上下文：…os Kolokotronis、Ioannis Kapodistrias；最终形成独立的 Ελλάδα（Greece）。\n- **塞尔维亚**：以 Beograd 为中心的自治与独立进程，关联…

### 106. item_id: 44831aed69611417
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…les（Polacy）、Ruthenians / Ukrainians（Русини / Українці）、Romanians（Români）、Croats（Hrvati）、Serbs（Срби…

### 107. item_id: f6394a0dd2410392
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…到 1453 年 Mehmed II（Fatih Sultan Mehmed， محمد ثانى）攻克 Konstantinopolis（قسطنطينية，后称 İstanbul）。它…

### 108. item_id: 79f76a2bdeaea25f
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…糖、斯科达（Škoda）工业 |\n| Galizien | Lemberg（Lwów / Львів） | Polacy、Rusyny/Ukrainci、Żydzi | 石油（Borysła…

### 109. item_id: e545c0f3cb0ed693
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…家式的同质忠诚。\n\n- **巴尔干民族主义连锁**  \n  希腊人（Hellenes / Έλληνες）、塞尔维亚人、保加利亚人（Exarchate 与教会分裂至关重要）、阿尔巴尼亚人（Lea…

### 110. item_id: c1fc28c212afff59
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…ltan Mehmet）于 1453 年攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις），改称伊斯坦布尔（İstanbul），把东正教牧首制度改造成帝国内部的治理接口，而不是简…

### 111. item_id: fd70ca7ab63cce7f
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…3 年穆罕默德二世（Mehmed II）攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις，后称 İstanbul），帝国获得了一个真正的世界城市作为枢纽。此后塞利姆一世（Seli…

### 112. item_id: da0d7a0dc517e78b
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…典希腊的语汇重新想象 Ἑλλάς（Hellas）；Odessa 的秘密社团 Φιλική Εταιρεία（友谊社）在 1814 年成立。\n\n### （二）第一波剥离：巴尔干（1804–1878）…

### 113. item_id: f3bb8812ffbf443f
- 片段：`Առաքելական`
- 文字系统：Armenian
- 上下文：…ης）在法理上统摄；  \n   - Ermeni millet：亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）信徒，以及后来分出的天主教亚美尼亚人；  \n   - Yahudi mi…

### 114. item_id: 9909d7f77d8ee57f
- 片段：`المملكة`
- 文字系统：Arabic
- 上下文：…άς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Österreich、Magyarország…

### 115. item_id: 2e6148802cc29d1b
- 片段：`Յեղափոխական`
- 文字系统：Armenian
- 上下文：…չակ）**，1890 年 Tiflis 成立 **Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն）**。\n- **Macedonian / VMRO**：18…

### 116. item_id: 7ef534710e28be59
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…中，麦加谢里夫侯赛因（Sharif Husayn ibn Ali / الحسين بن علي）发动阿拉伯起义（Arab Revolt）；穆斯塔法·凯末尔（Mustafa Kemal）…

### 117. item_id: 7b6af262f7145632
- 片段：`القانونى`
- 文字系统：Arabic
- 上下文：…双重身份为阿拉伯行省提供了宗教正当性。苏莱曼一世（Süleyman I，Kanuni / القانونى）时期的立法编纂，使帝国看起来既是刀剑国家，也是法的国家。\n\n**行省治理的弹性。** 帝…
