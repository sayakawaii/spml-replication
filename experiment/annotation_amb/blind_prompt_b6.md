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

## 本批待标注条目（共 113 条）

### 1. item_id: 05e26cf08266d075
- 片段：`Ελληνες`
- 文字系统：Greek
- 上下文：…由 İstanbul 的 Ecumenical Patriarch（普世牧首）统辖，涵盖 Ελληνες（希腊人）、Срби（塞尔维亚人）、Българи（保加利亚人）、Români（罗马尼亚人…

### 2. item_id: 02fd6495722ab8ea
- 片段：`Ελλάδας`
- 文字系统：Greek
- 上下文：…150 万 Anatolian Greeks 与数十万 Μουσουλμάνοι της Ελλάδας）暴力简化。\n\n**第四，列强把“东方问题”（Eastern Question）做成解体加…

### 3. item_id: f453f5c93a3ba237
- 片段：`Φεραίος`
- 文字系统：Greek
- 上下文：…公国地位。\n- **Έλληνες**：思想上有 Rigas Feraios（Ρήγας Φεραίος）的《希腊共和国宪法草案》与 Adamantios Korais（Αδαμάντιος Κ…

### 4. item_id: 21cc958f71793f44
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…i 人口。\n- 阿拉伯：Sharif Hussein bin Ali（الحسين بن علي）在 Mekke 的起义、Faisal（فيصل）与 T. E. Lawrence 的战时…

### 5. item_id: c9bca30f221a843e
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…i 内部同时包含了后来彼此血战的 Ελληνες（希腊人）、Българи（保加利亚人）、Срби（塞尔维亚人）。也就是说，帝国的分类法**根本看不见「民族」**。这是它长期稳定的原因，也…

### 6. item_id: 5c9b82197a953376
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…杀。** 1908 年吞并 Bosnien-Herzegowina（Sarajevo / Сарајево）直接冲撞 Serbia 与 Russia。Gavrilo Princip 所属的 You…

### 7. item_id: f3c96db454a3b9a4
- 片段：`Екзархат`
- 文字系统：Cyrillic
- 上下文：…下合并；\n- **България**：1870 年素丹敕令设立 **Български Екзархат**（保加利亚督主教区）——**先有教会，后有国家**；Vasil Levski、Hris…

### 8. item_id: 92e0e45dbee2a1a2
- 片段：`الأول`
- 文字系统：Arabic
- 上下文：…亚西北的边疆（uç / frontier）。奥斯曼一世（Osman I，亦作 عثمان الأول）及其继承者奥尔汗（Orhan）、穆拉德一世（Murad I）、巴耶济德一世（Bayezi…

### 9. item_id: 16a92f3dd5638b51
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…/ Bratislava）、Triest（Trieste）、Lemberg（Lwów / Львів）、Agram（Zagreb）放进同一个王朝名下。各领地保留自己的等级会议（*Stände…

### 10. item_id: 8c2085aa602fdaef
- 片段：`Обреновић`
- 文字系统：Cyrillic
- 上下文：…e Petrović（Карађорђе）与 Miloš Obrenović（Милош Обреновић）两家族的起义，使 Beograd 逐渐成为自治乃至独立中心。\n- 保加利亚：Exarch…

### 11. item_id: 61f16cc598225ce0
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…尔的集权；阿拉伯人中，侯赛因·本·阿里（Ḥusayn ibn ʿAlī / الحسين بن علي）在麦加发动 1916 年起义（Arab Revolt），费萨尔（Faisal /…

### 12. item_id: 050883c87c0d7700
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…教自治把差异制度化。\n\n关键人物与制度可列如下：\n\n- **Osman I（ عثمان بن أرطغرل ）** 与其后继者把边疆 **ghazi** 战争转化为王朝；**Mehm…

### 13. item_id: e1a522bb07910db9
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…界大战中，麦加谢里夫侯赛因（Sharif Husayn ibn Ali / الحسين بن علي）发动阿拉伯起义（Arab Revolt）；穆斯塔法·凯末尔（Mustafa Ke…

### 14. item_id: 5bef1ee33b1c828c
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…己的国家”。保加利亚人在 1870 年争取到独立的保加利亚总督区教会（Българска екзархия），与希腊牧首争夺马其顿的村庄归属——民族冲突有时先在教堂日历和学校课本里打响，然后才上战…

### 15. item_id: 1a3359cc71a6ca1e
- 片段：`العرب`
- 文字系统：Arabic
- 上下文：…İstanbul, İzmir | 庇护移民 | 贸易与信贷 |\n| Araplar / العرب | Şam, Halep, Bağdat, Hicaz, Mısır | 征服、圣地监护…

### 16. item_id: 8b805c948796f505
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…453 年 **Mehmed II（Fatih Sultan Mehmed / محمد ثانى）** 攻陷 **Konstantiniyye / İstanbul**。从此，奥斯曼不再…

### 17. item_id: 9bdb1c2f3a33c0cc
- 片段：`Босна`
- 文字系统：Cyrillic
- 上下文：…Bosnien-Herzegowina（Bosnia and Herzegovina / Босна и Херцеговина）本为堵住塞尔维亚，却把 Sarajevo 变成火药库。191…

### 18. item_id: ee2c7ed76ee39420
- 片段：`Србија`
- 文字系统：Cyrillic
- 上下文：…ίλειον τῆς Ἑλλάδος。此后不是“希腊例外”，而是模板：Serbiya / Србија 在 Karađorđe 与 Miloš Obrenović 之后逐步自治；Bulgari…

### 19. item_id: d79e2e9c7bfff007
- 片段：`Румелия`
- 文字系统：Cyrillic
- 上下文：…erlin），把保加利亚、东鲁米利亚（Eastern Rumelia / Източна Румелия）、马其顿（Macedonia / Μακεδονία / Македонија）变成相互…

### 20. item_id: d4f100cfe7e8c7b0
- 片段：`غازى`
- 文字系统：Arabic
- 上下文：…、军事边疆与教团自治**叠加起来的复合秩序。从奥斯曼一世（Osman I / عثمان غازى）在比提尼亚（Bithynia）的小规模gazâ活动，到穆罕默德二世（Mehmed II …

### 21. item_id: 1e229d6e38528a91
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…Saray, Mostar | 改宗、边防 | 伊斯兰化边疆 |\n| Sırplar / Срби | Beograd, Niš, Kosovo polje | 附庸、后来的自治 | 纳贡…

### 22. item_id: 7be6920e01ae88a3
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…，动员机器就准备就绪。Abdülhamid II 的泛伊斯兰、Young Turks 的 عثمانlıcılık 转土耳其主义、Franz Joseph 的 Kaisertreue、Bol…

### 23. item_id: 2ec56ae43f1382bb
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：…（Vojvodina），以及波兰分割后加利西亚（Galizien / Galicja / Галичина）的犹太小镇（shtetl）、鲁塞尼亚农民（Ruthenen / Русини）与波兰贵族…

### 24. item_id: 6a2a303994ced8e6
- 片段：`العربية`
- 文字系统：Arabic
- 上下文：…延续，而是**帝国逻辑被民族国家逻辑取代**的血腥标志。\n- 1916：**الثورة العربية الكبرى**（阿拉伯大起义），Sharif Ḥusayn ibn ʿAlī、Fayṣ…

### 25. item_id: 0b426dc0f66a6931
- 片段：`суверенитетов`
- 文字系统：Cyrillic
- 上下文：…巴库的镇压反过来摧毁了中央的道义资本。1988—1990 年的"主权大游行"（парад суверенитетов）中，各共和国相继宣布本国法律高于联盟法律。\n\n**（三）俄罗斯自己的退出是致命一击。**…

### 26. item_id: 9a140f5b6a14af0c
- 片段：`τῆς`
- 文字系统：Greek
- 上下文：…orea（Πελοπόννησος）为节点，最终在欧洲列强干预下诞生 Βασίλειον τῆς Ἑλλάδος。此后不是“希腊例外”，而是模板：Serbiya / Србија 在 K…

### 27. item_id: 5615f914c175b8d9
- 片段：`الاول`
- 文字系统：Arabic
- 上下文：…托利亚西北边疆的加齐（gazi）武装。Osman I（Osman Gazi， عثمان الاول）及其继承人 Orhan、Murad I、Bayezid I（Yıldırım）在 Bur…

### 28. item_id: a66271a50ad32129
- 片段：`Καποδίστριας`
- 文字系统：Greek
- 上下文：…λική Εταιρεία 与 Ioannis Kapodistrias（Ιωάννης Καποδίστριας）为政治符号；保加利亚有 Паисий Хилендарски 的史书传统与后来的 Apr…

### 29. item_id: 880df0f4cdf445ab
- 片段：`القاهرة`
- 文字系统：Arabic
- 上下文：…o / حلب）、Şam（Damascus / دمشق）、Kahire（Cairo / القاهرة）、Bağdat 构成跨宗教的商业节点。希腊人、亚美尼亚人、犹太人和黎凡特的 Franco…

### 30. item_id: 5d9702c9731fb0f3
- 片段：`Львов`
- 文字系统：Cyrillic
- 上下文：…Praha / Prága**\n- **Lemberg / Lwów / Львів / Львов**\n- **Krakau / Kraków**\n- **Preßburg / Pozso…

### 31. item_id: 754e1b59621ebff8
- 片段：`Ελληνική`
- 文字系统：Greek
- 上下文：…rđe 与 Miloš Obrenović 领导；\n   - 1821–1832 的 **Ελληνική Επανάσταση**（希腊独立战争），伦敦、巴黎、圣彼得堡以 Navarino 海战…

### 32. item_id: b0591b6372fb27e1
- 片段：`Եկեղեցի`
- 文字系统：Armenian
- 上下文：… **Millet-i Ermeni**：亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）及后来分立的天主教、新教亚美尼亚人。\n3. **Yahudi milleti**：塞法迪…

### 33. item_id: b83aba6a3cf952a7
- 片段：`Србин`
- 文字系统：Cyrillic
- 上下文：…已滚回三座殖民时代的山城。\n\n这不是对帝国的悼词。继承国家里的 Türk、Έλληνας、Србин、Magyar、Čech、Kichwa、llanero 与 bogotano，各自获得了新…

### 34. item_id: 289d8f335422b0af
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…a / Галичина）的犹太小镇（shtetl）、鲁塞尼亚农民（Ruthenen / Русини）与波兰贵族（szlachta）。玛丽亚·特蕾莎（Maria Theresia）与约瑟夫二…

### 35. item_id: caa153b9263b357f
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…Kraków | 在加利西亚相对特权 |\n| 卢森尼亚人 / 乌克兰人（Rusyny / Українці） | 东加利西亚、Bukowina（Chernivtsi / Czernowitz） |…

### 36. item_id: 94f19c6c95fe5aa4
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…mtsdeutsch）的中央官僚阶层，把布拉格、伦贝格（Lemberg / Lwów / Львів）、萨拉热窝的公务员整合到帝国系统中。\n- **1867 年"折中方案"（Ausgleic…

### 37. item_id: a8148e072b06680d
- 片段：`الحميد`
- 文字系统：Arabic
- 上下文：…ı Esâsî）与短命议会，被阿卜杜勒哈米德二世（Abdülhamid II / عبد الحميد ثانى）中止。哈米德改用泛伊斯兰、电报、汉志铁路（Hicaz Demiryolu）与密…

### 38. item_id: 2e32f37a7c18321a
- 片段：`Скопје`
- 文字系统：Cyrillic
- 上下文：…塞尔维亚切特尼克在比特拉（Bitola / Manastır）、斯科普里（Üsküp / Скопје）、塞萨洛尼基乡间互相袭击。\n\n安纳托利亚与阿拉伯行省的裂解路径不同，但机制同类。亚美尼亚…

### 39. item_id: b64106fb25ac2362
- 片段：`Мехмед-паша`
- 文字系统：Cyrillic
- 上下文：…Paşa（出生于波斯尼亚的 Sokolovići，原名 Bajica Nenadić / Мехмед-паша Соколовић）后来成为大维齐尔（Grand Vizier）；Köprülü Meh…

### 40. item_id: 50b213c78e4ce0ce
- 片段：`Φεραίος`
- 文字系统：Greek
- 上下文：…νες**：从 Rum 东正教徒变成希腊民族；**Rigas Feraios（Ρήγας Φεραίος）**、**Adamantios Korais（Αδαμάντιος Κοραής）** …

### 41. item_id: 8bf363eafcdef9ca
- 片段：`دروز`
- 文字系统：Arabic
- 上下文：…**Yörük** 游牧民、黎凡特的马龙派（Maronites）与德鲁兹（Druze / دروز），都被以不同密度编入这一空间。帝国不追求文化同质，而追求 **财政可提取性**。\n\n##…

### 42. item_id: 1e8f319ef02baafe
- 片段：`شريعة`
- 文字系统：Arabic
- 上下文：…是一种被制度化的异质性：它允许差异存在，条件是差异必须通过苏丹、沙里亚（şeriat / شريعة）与包税（iltizam）被翻译成贡赋与服从。」\n\n可用下表概括其「粘合剂」：\n\n| 机制…

### 43. item_id: 249e36d06be0cab7
- 片段：`Οικουμενικό`
- 文字系统：Greek
- 上下文：…Wallachians / Moldavians）以及安纳托利亚的 Rum。伊斯坦布尔的 Οικουμενικό Πατριαρχείο（Ecumenical Patriarchate）是关键中介。\n2…

### 44. item_id: 5bb081a3fbca7dd7
- 片段：`Львов`
- 文字系统：Cyrillic
- 上下文：…格（Praha / Prag）、伦贝格（Lemberg / Lwów / Львів / Львов）、的里雅斯特（Trieste / Trst / Trieszt）之间，没有单一民族能够单…

### 45. item_id: cb619226ac8ffb34
- 片段：`Φεραίος`
- 文字系统：Greek
- 上下文：…llet 的宗教精英改造成民族精英。\n\n- 希腊：Rigas Feraios（Ρήγας Φεραίος）、Adamantios Korais（Ἀδαμάντιος Κοραῆς）、Alexan…

### 46. item_id: 3524642110c02c6e
- 片段：`Брусилов`
- 文字系统：Cyrillic
- 上下文：…  \n1914–1918 年，k.u.k. 军队在加利西亚对抗布鲁西洛夫（Алексей Брусилов）攻势，在伊松佐河（Isonzo / Soča）与意大利对峙，在塞尔维亚、罗马尼亚两条战线…

### 47. item_id: 16ef31e3fec2dc8f
- 片段：`العربية`
- 文字系统：Arabic
- 上下文：…sein Correspondence）激励下发动 1916 年阿拉伯起义（الثورة العربية）。费萨尔（Faisal I / فيصل الأول）的部队与艾伦比（Edmund Al…

### 48. item_id: 56dfe0bc55658105
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…日，大公弗兰茨·斐迪南（Franz Ferdinand）在萨拉热窝（Sarajevo / Сарајево）被加夫里洛·普林西普（Gavrilo Princip）刺杀。斐迪南本人其实倾向某种三元（…

### 49. item_id: 6ff0763ae20ba122
- 片段：`Косово`
- 文字系统：Cyrillic
- 上下文：…rival beylik 的持续战争。1389 年科索沃战役（Kosovo, 塞尔维亚语 Косово поље / Kosovo Polje）与 1453 年穆罕默德二世（Mehmed II…

### 50. item_id: 0e7b20b4f77c41b5
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…克兰人、德意志人、犹太人、亚美尼亚人 | Czernowitz / Cernăuți / Чернівці | 大学与极度多元的边疆行政 |\n| 1878/1908 后的 Bosnien und …

### 51. item_id: 754c7209fa482e3d
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…塞法迪犹太人（Sephardim）在 1492 年后大批迁入萨洛尼卡（Selanik / Θεσσαλονίκη）、伊兹密尔（İzmir / Smyrna）。库尔德人（Kurd / Kurdên）、阿拉…

### 52. item_id: cb5fd75ede1b8509
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…纪末安纳托利亚西北的边疆（uç / frontier）。奥斯曼一世（Osman I，亦作 عثمان الأول）及其继承者奥尔汗（Orhan）、穆拉德一世（Murad I）、巴耶济德一世（…

### 53. item_id: d05763ec69b814a4
- 片段：`Ε΄`
- 文字系统：Greek
- 上下文：…λέξανδρος Υψηλάντης | 米利特制的道德破产：牧首 Γρηγόριος Ε΄ 被处死 |\n| 1830 | London Protocol 承认希腊独立 | 欧洲列强…

### 54. item_id: 0068f8f8474f1929
- 片段：`باشا`
- 文字系统：Arabic
- 上下文：…ar Ahmed Pasha、埃及的 Mehmed Ali Pasha（محمد علي باشا，Muhammad Ali）都把行省变成事实上的世袭政权。帝国统一变成「承认既成事实换取贡…

### 55. item_id: 8207b411054e55c3
- 片段：`الثورة`
- 文字系统：Arabic
- 上下文：…是帝国式统治的延续，而是**帝国逻辑被民族国家逻辑取代**的血腥标志。\n- 1916：**الثورة العربية الكبرى**（阿拉伯大起义），Sharif Ḥusayn ibn ʿ…

### 56. item_id: 13c9eba85fd7e652
- 片段：`Κολοκοτρώνης`
- 文字系统：Greek
- 上下文：…ηλάντης）**、**Theodoros Kolokotronis（Θεόδωρος Κολοκοτρώνης）**、**Ioannis Kapodistrias（Ιωάννης Καποδίστρι…

### 57. item_id: 908fcc4a4c0f5909
- 片段：`українці`
- 文字系统：Cyrillic
- 上下文：…使约瑟夫用德语强推行政引起反弹，官僚国家仍给加利西亚的 Ruthenen（鲁塞尼亚人 / українці 的早期他称）、布科维纳（Bukowina / Bucovina）的犹太人、的里雅斯特的意…

### 58. item_id: 990d2c3c495b2a08
- 片段：`национално`
- 文字系统：Cyrillic
- 上下文：…ć 先后领导起义，最终建立自治公国。\n3. **保加利亚民族觉醒**（Българско национално възраждане）：由 Paisiy Hilendarski 的《Istoriya …

### 59. item_id: c9eb113974aaaa96
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…使安纳托利亚高原、色雷斯（Trakya / Θράκη）与马其顿（Makedonya / Μακεδονία）的乡村被纳入财政—军事网络。\n\n**法律与宗教多元机制。** 帝国并不要求所有臣民成为穆…

### 60. item_id: a8930c894bc6824c
- 片段：`имперія`
- 文字系统：Cyrillic
- 上下文：…城市利益集团，蒂马尔瓦解，火器与常备军需要现金。与哈布斯堡、俄罗斯（Россійская имперія / Российская империя）、萨法维—卡扎尔波斯的长期战争消耗安纳托利亚人…

### 61. item_id: b4c47fb01cdb1074
- 片段：`հայեր`
- 文字系统：Armenian
- 上下文：…并未立刻消灭城中的Rum（罗姆人，即东正教希腊人）、Ermeni（Armenians / հայեր）与 Yahudi（Jews）社群。\n\n可以把早期统一机制概括为以下几条彼此咬合的链条：\n…

### 62. item_id: 53a528f99532028f
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…enci）、意大利人、克罗地亚人 | Wien, Praha, Kraków, Lwów/Львів, Trieste/Trst |\n| Transleithania（匈牙利部分） | 马扎…

### 63. item_id: 24cce99eed32d553
- 片段：`ανταλλαγή`
- 文字系统：Greek
- 上下文：…独立战争中翻盘，1923 年《洛桑条约》（Lausanne）与希土人口交换（μεγάλη ανταλλαγή）——**帝国最终以"民族国家 + 人口清洗"的方式收场**。1924 年哈里发制废除，普…

### 64. item_id: aaf49f252ef61fcb
- 片段：`أرطغرل`
- 文字系统：Arabic
- 上下文：…。十三世纪末至十四世纪初，**Osman I（Osman Gazi / عثمان بن أرطغرل）** 在安纳托利亚西北的 **Söğüt**、**Bursa** 一带，领导的是一个边疆…

### 65. item_id: c92530692cddac2d
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…halīfe）象征。伊斯坦布尔（İstanbul，旧称 Constantinople / Κωνσταντινούπολις）的托普卡帕宫（Topkapı Sarayı）把波斯—伊斯兰宫廷礼仪、拜占庭行政残余与突厥…

### 66. item_id: e0162a72569b6d65
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…adolu, Rumeli | 征服、迁徙、宫廷 | 军事—行政骨干 |\n| Rum / Έλληνες | Mora, Anadolu kıyısı, İstanbul | millet, 商…

### 67. item_id: 1b50670324512378
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…ava）、Buda 与后来的 Innsbruck、Graz、Lemberg（Lwów / Львів / Lwów）。统一的关键不是「德意志民族」，而是以下几项。\n\n**（1）王朝婚姻与复合…

### 68. item_id: 00e2244452984943
- 片段：`بيروت`
- 文字系统：Arabic
- 上下文：…r、Mamuretülaziz、Sivas）提出改革；阿拉伯人在贝鲁特（Beirut / بيروت）、大马士革（Dimashq）、巴格达（Baghdād）、麦加的哈希姆家族（Hashemi…

### 69. item_id: 52e975e0c7731fcd
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…库楚克—凯纳尔贾和约》（Küçük Kaynarca）让俄罗斯帝国（Российская империя）获得对正教徒的口实；法国则长期自居天主教和某些东方基督徒的保护者。1821 年起的希腊独…

### 70. item_id: ce32980f6975c880
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…Fatih Sultan Mehmet）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολις），将其改名为伊斯坦布尔（İstanbul），帝国从此拥有一个真正的世界城市作为枢纽。\n\n…

### 71. item_id: ea3921444138d1e6
- 片段：`Μακεδονικός`
- 文字系统：Greek
- 上下文：…区的村庄被希腊、保加利亚、塞尔维亚三方教会与武装团体（如 ВМОРО、Ελληνικός Μακεδονικός Αγώνας）反复争夺，一个村子今天是「保加利亚人」，明天可能就是「希腊人」——民族身份…

### 72. item_id: 9b3194b02a5a60d0
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…Polacy）**、**Ruthenians / Ukrainians（Rusyny / Українці）**、**Romanians（Români）**、**Serbs（Срби）**、**C…

### 73. item_id: b2ce8d8e6a761ca5
- 片段：`Αδριανούπολη`
- 文字系统：Greek
- 上下文：…Скопје）、Manastır（Bitola）、Edirne（Adrianople / Αδριανούπολη）反复易手，说明帝国已无法垄断暴力。\n\n解体机制可以拆成几条并行的链条：\n\n- **Mil…

### 74. item_id: 609e11e8dd7b150c
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…Fatih Sultan Mehmed）攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις，后称 İstanbul）之后，帝国获得了一座真正的世界性首都：它同时面向黑海（Karad…

### 75. item_id: f9d539669ef8ab4d
- 片段：`της`
- 文字系统：Greek
- 上下文：…涉及约 150 万 Anatolian Greeks 与数十万 Μουσουλμάνοι της Ελλάδας）暴力简化。\n\n**第四，列强把“东方问题”（Eastern Questi…

### 76. item_id: 379de6764e175834
- 片段：`Македонија`
- 文字系统：Cyrillic
- 上下文：…Източна Румелия）、马其顿（Macedonia / Μακεδονία / Македонија）变成相互争夺的民族地图。\n\n**第二层：改革本身的悖论（Tanzimat / تنظيم…

### 77. item_id: a88d8ea7c66ea7ee
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…键点**：Rum milleti 内部同时包含了后来彼此血战的 Ελληνες（希腊人）、Българи（保加利亚人）、Срби（塞尔维亚人）。也就是说，帝国的分类法**根本看不见「民族」**。…

### 78. item_id: b59e198934ef6d69
- 片段：`عرب`
- 文字系统：Arabic
- 上下文：…ύρνη）。  \n   库尔德人（Kurd / Kurdên）、阿拉伯人（ʿArab / عرب）、阿尔巴尼亚人（Shqiptarë）、波斯尼亚人（Bošnjaci）中的穆斯林，则更多被…

### 79. item_id: 23452670b78dae1b
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…**：Istanbul—Smyrna（Izmir）—Salonika（Selânik / Θεσσαλονίκη）—Aleppo（Halep）—Basra 的商路把塞法迪犹太人、亚美尼亚商人、希腊船东（…

### 80. item_id: f9c587baa33e859e
- 片段：`Βενιζέλος`
- 文字系统：Greek
- 上下文：…干战争、一战、Lausanne | Enver、Venizelos（Ελευθέριος Βενιζέλος）、Mustafa Kemal | 土耳其人、希腊人、亚美尼亚人 |\n\n凯末尔（Musta…

### 81. item_id: 2c1597bac0bd223f
- 片段：`Φεραίος`
- 文字系统：Greek
- 上下文：…ή Επανάσταση, 1821–1829）传入巴尔干。里加斯·菲莱奥斯（Ρήγας Φεραίος）、卡拉乔尔杰（Karađorđe）、米洛什·奥布雷诺维奇（Miloš Obrenović…

### 82. item_id: bc742a9b21faa59b
- 片段：`غازی`
- 文字系统：Arabic
- 上下文：…斯曼的统一，首先不是「土耳其民族国家」的扩张，而是一场以伊斯兰圣战边疆（*gazi* / غازی）为燃料、以罗马遗产为容器的帝国工程。奥斯曼一世（Osman I）、奥尔汗（Orhan）、…

### 83. item_id: df7f1a0e831f6419
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…、信仰等级与可谈判的多元\n\n奥斯曼的起源并不神秘。Osman I（Osman Gazi， عثمان غازى）及其后继者 Orhan、Murad I、Bayezid I 在比提尼亚（Bit…

### 84. item_id: 74aa0f36f9b689f0
- 片段：`Ήπειρος`
- 文字系统：Greek
- 上下文：…annina / Tepedelenli Ali Paşa）在伊庇鲁斯（Epirus / Ήπειρος）与阿尔巴尼亚南部建立事实上的国家；穆罕默德·阿里（Muḥammad ʿAlī Pasha…

### 85. item_id: dc2bbaf078d68342
- 片段：`Ελληνες`
- 文字系统：Greek
- 上下文：…š Obrenović | Rusya |\n| 1821–1830 | 希腊独立战争 | Ελληνες | Alexandros Ypsilantis、Theodoros Kolokotron…

### 86. item_id: e0fc7e27a1c1f05d
- 片段：`بن`
- 文字系统：Arabic
- 上下文：… Revolt（1916）中，Sharif Hussein bin Ali（الحسين بن علي）与 T. E. Lawrence 所象征的，是 Hicaz 与 Şam（دمشق…

### 87. item_id: 22d31125e73f8987
- 片段：`Դ`
- 文字系统：Armenian
- 上下文：…Revolutionary Federation（Dashnaktsutyun， Հ.Յ.Դ.）在 Van、Erzurum、Zeytun 活动；帝国则愈发以「叛乱」定义整个 Erme…

### 88. item_id: 0323a57363d450d2
- 片段：`تنظيمات`
- 文字系统：Arabic
- 上下文：…онија）变成相互争夺的民族地图。\n\n**第二层：改革本身的悖论（Tanzimat / تنظيمات）。**  \n1839 年 Gülhane Hatt-ı Şerif、1856 年 Isl…

### 89. item_id: c6e1f3bc8da5155b
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…）、罗马尼亚人（români）、塞尔维亚人、克罗地亚人、鲁塞尼亚人（Ruthenen / Русини）、波兰人、意大利人则是等级化：他们发现自己被放在「第二层民族」。匈牙利境内的马扎尔化（m…

### 90. item_id: cea073299f8625c1
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…人、保加利亚人、塞尔维亚人、罗马尼亚人 | 君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης） | 婚姻、继承、教育、内部司法 |\n| Ermeni milleti（亚美尼亚使徒教会…

### 91. item_id: 31acc6707679d7fe
- 片段：`Скопје`
- 文字系统：Cyrillic
- 上下文：…ëria 几乎清空了帝国在 Rumelia 的核心。科索沃、Üsküp（Skopje / Скопје）、Manastır（Bitola）、Edirne（Adrianople / Αδριαν…

### 92. item_id: 70104fe132c9dc99
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…到语言\n\n19 世纪，希腊语知识分子在敖德萨（Одесса）建立「友谊社」（Φιλική Εταιρεία，1814），1821 年爆发希腊独立战争；1830 年伦敦议定书承认希腊王国独立。此后是…

### 93. item_id: 1672e834c3647283
- 片段：`Κοραής`
- 文字系统：Greek
- 上下文：…ας Φεραίος）**、**Adamantios Korais（Αδαμάντιος Κοραής）** 提供语言与历史资源；1821 年起 **Filiki Eteria** 与独立战争…

### 94. item_id: f0835558dcd67e49
- 片段：`Յեղափոխական`
- 文字系统：Armenian
- 上下文：…| 1890s | 亚美尼亚政党 | Hnchak、Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն） | 血腥镇压与恶性循环 |\n\n> 值得注意的顺序：**教会…

### 95. item_id: 924c3c7476b2d4c8
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…Assyrians / Ātūrāyē、Chaldeans\n- 巴尔干的 Serbs / Срби、Bulgarians / Българи、Bosniaks / Bošnjaci、Cro…

### 96. item_id: b3ba5bb981040619
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…lizien / Galicja，含波兰人 Polacy 与鲁塞尼亚人 Rusyny / Українці）、的里雅斯特（Trieste / Trst）与达尔马提亚（Dalmacija）……每一块…

### 97. item_id: 0c29fcdfdd70231f
- 片段：`الأردن`
- 文字系统：Arabic
- 上下文：…iye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Österreich、Magy…

### 98. item_id: 82d4bce61a2f0ec3
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…omanism，再经历 Sharif Hussein bin Ali（الحسين بن علي）的阿拉伯起义（1916），T. E. Lawrence 只是外部催化剂，不是发明者。\n-…

### 99. item_id: 0f9ead2562679a64
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…其民族国家」去解释。十三世纪末至十四世纪初，**Osman I（Osman Gazi / عثمان بن أرطغرل）** 在安纳托利亚西北的 **Söğüt**、**Bursa** 一…

### 100. item_id: 0b211a2f8fc8d84c
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…Yidn / Juden），从维也纳、布达佩斯到伦贝格（Lemberg / Lviv / Львів）\n- **罗姆人**（Roma）等\n\n其形态在 1867 年**Ausgleich（妥协…

### 101. item_id: 46265763f840fc11
- 片段：`Αγώνας`
- 文字系统：Greek
- 上下文：…、塞尔维亚三方教会与武装团体（如 ВМОРО、Ελληνικός Μακεδονικός Αγώνας）反复争夺，一个村子今天是「保加利亚人」，明天可能就是「希腊人」——民族身份在这里不是原生…

### 102. item_id: 7be56c7cfde54e75
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…的早期扩张，不是现代意义上的“土耳其民族国家”在征服邻居，而是一个以**Osman I（ عثمان بن أرطغرل ）**家族为核心、吸收安纳托利亚（Anatolia / Anadol…

### 103. item_id: 9619584bc74c1848
- 片段：`سليمان`
- 文字系统：Arabic
- 上下文：…止某个民族—地方集团独占一省。\n\n16 世纪 **Süleyman I（Kanuni / سليمان قانونى）** 治下，帝国疆域达到一种近乎“世界体系”的广度：从 **Buda** …

### 104. item_id: 2ea58f37abc56a17
- 片段：`ВМРО`
- 文字系统：Cyrillic
- 上下文：…rnal Macedonian Revolutionary Organization / ВМРО）、Greek and Bulgarian bands、Albanian League o…

### 105. item_id: 217dbad85c51e620
- 片段：`Екзархат`
- 文字系统：Cyrillic
- 上下文：…部体系提供"民族主义的可兑换性"\n\n- 没有 Rossiya 的保护，Български Екзархат 不会在 1870 年出现；\n- 没有 Wilson 与协约国 1918 年的承认，Mas…

### 106. item_id: 49699c7908a0f9df
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…i）、**波兰人**（Polacy）、**乌克兰人 / 鲁塞尼亚人**（Rusyny / Українці）、**斯洛文尼亚人**（Slovenci）、**意大利人**（Italiani，Tren…

### 107. item_id: 494d6425d475173f
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…sh 精英与 Ruthenian（Ukrainian）农民之间的紧张，Lviv/Lwów/Львів 一城三名；\n- **Trieste**：Italians 与 Slovenes 争夺城市…

### 108. item_id: 8e7a07ec3a28b9b0
- 片段：`Косово`
- 文字系统：Cyrillic
- 上下文：…â（圣战/边疆劫掠）转化成持续扩张。1389 年 Kosovo Polje（Kosovo，Косово поље）之战、1453 年 Mehmed II（Fatih Sultan Mehmet…

### 109. item_id: fcaba37b5bfb397c
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…Fatih Sultan Mehmet）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολις），将其更名为伊斯坦布尔（İstanbul），同时自居「罗马凯撒」（Kayser-i Rû…

### 110. item_id: 3a1acb238108eb35
- 片段：`Български`
- 文字系统：Cyrillic
- 上下文：…oan Cuza 之下合并；\n- **България**：1870 年素丹敕令设立 **Български Екзархат**（保加利亚督主教区）——**先有教会，后有国家**；Vasil Le…

### 111. item_id: cf68878b81b6ded7
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…人（Slováci）、波兰人（Polacy）、鲁塞尼亚人 / 乌克兰人（Rusyny / Українці）、斯洛文尼亚人（Slovenci）、克罗地亚人（Hrvati）、塞尔维亚人（Srbi）、…

### 112. item_id: 26f84b52cd01e7ca
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…/ Praha）、布达佩斯（Budapest）、伦贝格（Lemberg / Lwów / Львів）、的里雅斯特（Triest / Trieste）、克拉科夫（Krakau / Krakó…

### 113. item_id: 933599200e3db8fa
- 片段：`Головна`
- 文字系统：Cyrillic
- 上下文：…udovít Štúr**、罗马尼亚的 **Andrei Șaguna**、乌克兰的 **Головна руська рада**（鲁塞尼亚最高委员会）。\n- 1848 革命：Franz Jo…
