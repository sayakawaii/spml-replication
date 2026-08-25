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

### 1. item_id: b63c1944b41727a1
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…riest / Trieste）的港口资本主义、利沃夫（Lemberg / Lwów / Львів）的波兰—犹太—鲁塞尼亚交错、切尔诺夫策（Czernowitz / Cernăuți / …

### 2. item_id: 7711cf313a1596fe
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…Bithynia）的小规模gazâ活动，到穆罕默德二世（Mehmed II / محمد ثانى，Fatih Sultan Mehmed）于 1453 年攻克君士坦丁堡（Constant…

### 3. item_id: 0b3a44f632017036
- 片段：`Ελληνες`
- 文字系统：Greek
- 上下文：…斯坦布尔 |\n\n> **关键点**：Rum milleti 内部同时包含了后来彼此血战的 Ελληνες（希腊人）、Българи（保加利亚人）、Срби（塞尔维亚人）。也就是说，帝国的分类法*…

### 4. item_id: 7ad40c38a5bae21b
- 片段：`أرطغرل`
- 文字系统：Arabic
- 上下文：…托利亚西北的一个突厥—伊斯兰边疆酋长国。其创始者 **Osman I（ عثمان بن أرطغرل ）** 的后继者 **Orhan**、**Murad I**、**Bayezid I Y…

### 5. item_id: 274c83c90e64e965
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…/ Galicia**）的波兰人（Polacy）与鲁塞尼亚人/乌克兰人（Rusyny / Українці）；\n- 以及 **Croats, Slovenes (Slovenci), Serbs,…

### 6. item_id: 89a997a8c3893ad5
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…evo / Сарајево**\n- **Czernowitz / Cernăuți / Чернівці**\n\n### 2.2 统一起来的机制\n\n#### 2.2.1 王朝：Casa d'Aus…

### 7. item_id: 64f173a273a1d9f3
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…Cezzar Ahmed Pasha、埃及的 Mehmed Ali Pasha（محمد علي باشا，Muhammad Ali）都把行省变成事实上的世袭政权。帝国统一变成「承认既成…

### 8. item_id: 8d6ec69d1edc7bf1
- 片段：`القاهرة`
- 文字系统：Arabic
- 上下文：…دمشق）、Bağdat（Baghdad / بغداد）、Kahire（Cairo / القاهرة）、Tunus、Cezayir（Algiers）构成一张港口—商队—驿站网络。多族群在帝国…

### 9. item_id: ac7c31f1d156c9d5
- 片段：`فيصل`
- 文字系统：Arabic
- 上下文：…علي）在麦加发动 1916 年起义（Arab Revolt），费萨尔（Faisal / فيصل）与 T. E. Lawrence 的合作把叙利亚（Sūriyā / سوريا）、外约旦…

### 10. item_id: 844e198f95d35713
- 片段：`Βασίλειον`
- 文字系统：Greek
- 上下文：…Odessa 与 Morea（Πελοπόννησος）为节点，最终在欧洲列强干预下诞生 Βασίλειον τῆς Ἑλλάδος。此后不是“希腊例外”，而是模板：Serbiya / Србија…

### 11. item_id: 3e2d88d3b04d6fdc
- 片段：`دولت`
- 文字系统：Arabic
- 上下文：…被铁路、报纸、征兵名册和学校教科书同时撕开。奥斯曼帝国（Ottoman Empire / دولت عليه عثمانیه）、哈布斯堡君主国（Habsburgermonarchie）以及…

### 12. item_id: 01854cab43b0ab79
- 片段：`Мехмед-паша`
- 文字系统：Cyrillic
- 上下文：…derun）或近卫军，造就了如 Sokollu Mehmed Pasha（Соколлу Мехмед-паша，出身于波斯尼亚的 Sokolovići）这类「无地方根基、只对苏丹负责」的官僚—军人。它…

### 13. item_id: 6157c633230bf004
- 片段：`Πληθυσμών`
- 文字系统：Greek
- 上下文：…Lausanne / Lozan）所涉及的 Καθολική Ανταλλαγή των Πληθυσμών，标志着统一机制的彻底逆转：从前用米勒特把异教徒留在帝国里，现在用人口工程把他们送出「民族…

### 14. item_id: 7d37f90317c1b652
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：… Turks（Türkler）与土库曼部落残余\n- 希腊人 Greeks / Rum / Έλληνες，分布在 Anatolia、Rumelia、Pontos、Kapadokya、Girit（…

### 15. item_id: ced61c24d19b503f
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…正教徒被纳入 rum millet，其领袖是君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης / Ecumenical Patriarch）；亚美尼亚使徒教会（Հայ Առաքելա…

### 16. item_id: 2763338668107e17
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…- 17 世纪起，蒂马制度衰败，中央依赖包税人；\n- 与俄罗斯帝国（Российская империя）的连续战争（1768–1774 库楚克·凯纳吉条约 Küçük Kaynarca、187…

### 17. item_id: ac55b6b7c403c781
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…来的机制\n\n奥斯曼国家起于小亚细亚西北的边疆（uç / gaza）政权。Osman I（ عثمان بن أرطغرل，约 1299 年起事）及其后继者 Orhan、Murad I、Bay…

### 18. item_id: ae67ebbd4eb2cf0d
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…und Lodomerien（加利西亚与洛多梅里亚，含 Lwów / Lemberg / Львів）、Bukowina（Czernowitz / Chernivtsi）、Dalmatien…

### 19. item_id: 23f55c11c51a197b
- 片段：`Бошњаци`
- 文字系统：Cyrillic
- 上下文：…ya, Kosova | 改宗、军功 | 帕夏、近卫军来源 |\n| Bošnjaci / Бошњаци | Bosna Saray, Mostar | 改宗、边防 | 伊斯兰化边疆 |\n| S…

### 20. item_id: f351a63f3c9961e5
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…现金。与哈布斯堡、俄罗斯（Россійская имперія / Российская империя）、萨法维—卡扎尔波斯的长期战争消耗安纳托利亚人力。埃及在 Muḥammad ʿAlī P…

### 21. item_id: ff7fd65d0fd90556
- 片段：`Македонија`
- 文字系统：Cyrillic
- 上下文：…罗马尼亚、黑山独立，保加利亚自治；马其顿（Macedonia / Μακεδονία / Македонија）成为争夺对象。\n- **亚美尼亚人**：东部六省（Erzurum, Van, Bitli…

### 22. item_id: 96352c3ad2b5b43f
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…（Galata）、士麦那（Smyrna / İzmir）、萨洛尼卡（Salonica / Θεσσαλονίκη / Selanik）的希腊、亚美尼亚、犹太与法兰克商人，用他们的语言与信用网络为帝国提供…

### 23. item_id: 22a1a1b6adbc97b2
- 片段：`سلطان`
- 文字系统：Arabic
- 上下文：…洲帝国。Süleyman I（Kanuni Sultan Süleyman，قانونى سلطان سليمان）时代，疆域从 Buda 延伸到巴格达（Baghdad / بغداد）、从…

### 24. item_id: 77dbb523bff0eb50
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…日，加夫里洛·普林西普（Gavrilo Princip）在萨拉热窝（Sarajevo / Сарајево）刺杀斐迪南与索菲（Sophie Chotek），不是一个疯子的偶然，而是南斯拉夫青年（M…

### 25. item_id: 492c7f4db2cc4a86
- 片段：`Κολοκοτρώνης`
- 文字系统：Greek
- 上下文：…ς Υψηλάντης）、Theodoros Kolokotronis（Θεόδωρος Κολοκοτρώνης）。1821 起事于 Morea（Πελοπόννησος）、Hydra、Psara，最终…

### 26. item_id: 4e275905fc009606
- 片段：`Македония`
- 文字系统：Cyrillic
- 上下文：…edonia** 问题上的多方争夺（希腊、保加利亚、塞尔维亚对 *Makedonía / Македония* 的竞争）、阿尔巴尼亚民族运动在 **Prizren League（Lidhja e P…

### 27. item_id: d0420630fcbb3b1b
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…Herzegowina）得罪塞尔维亚与俄罗斯；1914 年萨拉热窝（Sarajevo / Сарајево）的加夫里洛·普林西普（Gavrilo Princip）刺杀弗朗茨·斐迪南，把帝国拖进它最…

### 28. item_id: 6bfdaff013e6dc6b
- 片段：`Български`
- 文字系统：Cyrillic
- 上下文：…\n### 结论三：外部体系提供"民族主义的可兑换性"\n\n- 没有 Rossiya 的保护，Български Екзархат 不会在 1870 年出现；\n- 没有 Wilson 与协约国 1918…

### 29. item_id: 38279bb95e9fad17
- 片段：`Οἰκουμενικὸς`
- 文字系统：Greek
- 上下文：…ks)、Bulgari、Srbi、Vlachs、部分 Arabs | 君士坦丁堡普世牧首 Οἰκουμενικὸς Πατριάρχης |\n| **Ermeni milleti** | Հայեր (A…

### 30. item_id: 5ffac31b4b20f3bb
- 片段：`الأول`
- 文字系统：Arabic
- 上下文：…6 年阿拉伯起义（الثورة العربية）。费萨尔（Faisal I / فيصل الأول）的部队与艾伦比（Edmund Allenby）进入大马士革（Dimashq / دمشق…

### 31. item_id: 26469ba2661bd93c
- 片段：`شريعة`
- 文字系统：Arabic
- 上下文：…ثمانليجه（Ottoman Turkish，波斯—阿拉伯语汇极重的书面语），司法用 شريعة（sharīʿa）与 örf（苏丹习惯法），外交可使用意大利语、法语、希腊语。统一并不要求…

### 32. item_id: 488ce798f844c84c
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…护国，就转化为 Έθνος、Народ、Nation。保加利亚主教区（Българска екзархия，1870）从希腊牧首之下分立，是制度性民族化的经典时刻。\n- **平等改革摧毁了旧的互惠…

### 33. item_id: edd1e4087b8faa81
- 片段：`Հայեր`
- 文字系统：Armenian
- 上下文：…υμενικὸς Πατριάρχης |\n| **Ermeni milleti** | Հայեր (Armenians)、部分 Süryani | 亚美尼亚宗主教 Patrik |\n| …

### 34. item_id: e61564a63eadfaac
- 片段：`Борислав`
- 文字系统：Cyrillic
- 上下文：…Böhmen** 的煤与纺织、**Galizien** 的石油（**Borysław / Борислав**）和匈牙利平原的粮食连成一个内部市场。对许多农民而言，皇帝仍比布拉格或布达佩斯的民族政…

### 35. item_id: 5536d6705060e95e
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…中心在伊斯坦布尔的亚美尼亚牧首区；\n- **犹太社群**，以萨洛尼卡（Selânik / Θεσσαλονίκη）的塞法迪犹太人为最大聚居地。\n\n> 米利特制度的天才之处在于：它让被统治者的精英（主教、…

### 36. item_id: 985a0a9131ed545b
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…rlin）承认塞尔维亚、罗马尼亚、黑山独立，保加利亚自治；马其顿（Macedonia / Μακεδονία / Македонија）成为争夺对象。\n- **亚美尼亚人**：东部六省（Erzuru…

### 37. item_id: 9271295c7e2c8790
- 片段：`Ἕλληνες`
- 文字系统：Greek
- 上下文：…let 从“教团”改写成“民族”。** 这是致命的语义革命：\n\n- **Greeks / Ἕλληνες**：从 Rum 东正教徒变成希腊民族；**Rigas Feraios（Ρήγας Φερ…

### 38. item_id: e749efaf3d43d167
- 片段：`Принцип`
- 文字系统：Cyrillic
- 上下文：…人，被塞进一个没有明确王冠归属的帝国前线。Gavrilo Princip（Гаврило Принцип）于 1914 年 6 月 28 日刺杀 Franz Ferdinand 与 Sophie…

### 39. item_id: b8cf6ed3d2638cad
- 片段：`Γρηγόριος`
- 文字系统：Greek
- 上下文：…Εταιρεία、Αλέξανδρος Υψηλάντης | 米利特制的道德破产：牧首 Γρηγόριος Ε΄ 被处死 |\n| 1830 | London Protocol 承认希腊独立 | 欧…

### 40. item_id: dc56c49be7d5d63e
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…化"。\n\n#### （3）外部压力与"东方问题"\n\n- 俄罗斯帝国（Российская империя）以"东正教保护者"身份，反复干预 Wallachia、Moldavia、Bulgaria…

### 41. item_id: f5be781fe85985ce
- 片段：`Црна`
- 文字系统：Cyrillic
- 上下文：…erdinand 在 Sarajevo 被 Gavrilo Princip 刺杀（背后是 Црна рука／黑手会）。\n- 1918 年秋：\n  - 10 月 28 日：捷克斯洛伐克在 …

### 42. item_id: 1a50a8cd153513cc
- 片段：`مكة`
- 文字系统：Arabic
- 上下文：…丹兼哈里发（尤其自塞利姆一世 Selim I 征服马穆鲁克埃及、取得麦加 Mecca / مكة 与麦地那 Medina / المدينة 保护权之后），使阿拉伯诸省、北非马格里布（M…

### 43. item_id: e13ba6a77951ffca
- 片段：`империя`
- 文字系统：Cyrillic
- 上下文：…arca》（1774，库楚克—凯纳吉）等一系列割地条约。俄罗斯帝国（Российская империя）以东正教保护者自居，插手摩尔达维亚（Moldavia）、瓦拉几亚（Wallachia）、…

### 44. item_id: 08eb7b8447592348
- 片段：`великороссы`
- 文字系统：Cyrillic
- 上下文：…**没有任何族群能扮演"国家民族"的角色。** 这与法国之于 français、俄国之于 великороссы 截然不同。\n\n### 2. 1848：民族要求第一次成为宪法问题\n\n- Lajos Ko…

### 45. item_id: f818a5c312bc6b54
- 片段：`Κοραής`
- 文字系统：Greek
- 上下文：…ς）的《希腊共和国宪法草案》与 Adamantios Korais（Αδαμάντιος Κοραής）的语言纯化 (katharevousa)；组织上有 1814 年成立于 Odessa 的…

### 46. item_id: c3e5b0e93d3ec0a7
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…内核。\n- 保加利亚：1870 年苏丹敕令设立 **保加利亚督主教区（Българска екзархия）**，把保加利亚人从希腊牧首的管辖中剥离——这几乎就是用米勒特制的语法宣布了一个民族的诞…

### 47. item_id: 3030e37a172af7fd
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…。\n\n具体裂痕包括：\n\n- **希腊**：1821 年起的独立战争，涉及 Morea / Πελοπόννησος、Hydra、Psara，以及亚历山大·伊普西兰蒂（Alexandros Ypsilant…

### 48. item_id: 357b169b53fd5dd9
- 片段：`دمشق`
- 文字系统：Arabic
- 上下文：…aletleri、Anadolu、Mısır（Egypt）、Şam（Damascus / دمشق）、Hicaz（Hejaz）、Irak、Habesh 等，由 beylerbeyi、san…

### 49. item_id: 3af69a715cf52c7c
- 片段：`καταστροφή`
- 文字系统：Greek
- 上下文：…耳其人为核心**的单一民族国家，并通过与希腊之间的强制人口交换（μικρασιατική καταστροφή / Mübadele）彻底改写了爱琴海两岸的族群地图。\n\n---\n\n## 二、哈布斯堡帝…

### 50. item_id: 234ca2b5a61816bb
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…enbürgen）、Bukovina\n- Croats / Hrvati、Serbs / Срби、Slovenes / Slovenci、Bosniaks：Triune Kingdom、…

### 51. item_id: cec9fe1e4720cbe6
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…utsche、Magyarok、Češi、Slováci、Polacy、Rusini / Українці、Români、Hrvati、Srbi、Slovenci、Italiani、Juden /…

### 52. item_id: e2b0c921d33a6a75
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…亚人、罗马尼亚人、斯洛文尼亚人、塞尔维亚人、斯洛伐克人、鲁塞尼亚人（Ruthenen / Русини）、犹太人、德意志人、马扎尔人——共同效忠的是 Kaiser 与 König，而不是“奥地…

### 53. item_id: f8246dd132f2c670
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…Galicja / Galizien）；\n- **鲁塞尼亚人—乌克兰人（Rusyny / Українці）**（东加利西亚、Bukovina）；\n- **罗马尼亚人（Români）**（Tran…

### 54. item_id: 80512ab462907b92
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…Budapest）、Praha、Kraków / Krakau、Czernowitz / Чернівці / Cernăuți、Zagreb / Agram、Ljubljana / Laibac…

### 55. item_id: 7fa084c3182644aa
- 片段：`устанак`
- 文字系统：Cyrillic
- 上下文：…---|---|\n| 1804 / 1815 | Прво / Друго српски устанак（第一、第二次塞尔维亚起义），Karađorđe Petrović、Miloš Obren…

### 56. item_id: f5f78c4cf97b828f
- 片段：`Έλληνας`
- 文字系统：Greek
- 上下文：…本还没织完，线团已滚回三座殖民时代的山城。\n\n这不是对帝国的悼词。继承国家里的 Türk、Έλληνας、Србин、Magyar、Čech、Kichwa、llanero 与 bogotano，…

### 57. item_id: 8ccce46e0a7d2c71
- 片段：`Србија`
- 文字系统：Cyrillic
- 上下文：…廷奴隶官僚（kul）。这套制度把波斯尼亚（Bosna）、塞尔维亚（Sırbistan / Србија）、阿尔巴尼亚（Arnavutluk / Shqipëri）等地的人力资源转化为对苏丹个人…

### 58. item_id: 6c40a2ee30494ee3
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…奥斯曼国家起于小亚细亚西北的边疆（uç / gaza）政权。Osman I（ عثمان بن أرطغرل，约 1299 年起事）及其后继者 Orhan、Murad I、Bayezi…

### 59. item_id: d1dfe0f6b5804d2a
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…/ Українці), Jews, Germans | Lemberg (Lwów / Львів), Kraków | 波兰贵族主导，鲁塞尼亚农民 |\n| Hungary proper …

### 60. item_id: ba342cb2f8ea4f42
- 片段：`Ἑλλάδος`
- 文字系统：Greek
- 上下文：…人的后裔"为号召，得到英国、法国、俄国干预，最终催生希腊王国（Βασίλειον τῆς Ἑλλάδος）。\n2. **保加利亚人从 Rum Millet 中分离**：1870 年苏丹敕令设立独…

### 61. item_id: 4e2391e6272c756c
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…Buda-Pest 合并后）、Kraków（Krakau）、Lemberg（Lwów / Львів）、Zagreb（Agram）、Innsbruck、Salzburg 织进同一张时刻表。\n…

### 62. item_id: 78a460e810842617
- 片段：`الجزائر`
- 文字系统：Arabic
- 上下文：…里塔尼亚（Trablusgarp / Ṭarābulus）与阿尔及尔（Cezayir / الجزائر）则是松散的奥斯曼—地方军事复合体。这种「不完全同化」降低了统治成本，也使统一显得宽阔。\n…

### 63. item_id: 4b600dcd46b9ecd0
- 片段：`יהודים`
- 文字系统：Hebrew
- 上下文：…ul | millet, 工匠行会 | 手工业、部分财政 |\n| Yahudiler / יהודים | Selanik, İstanbul, İzmir | 庇护移民 | 贸易与信贷 |\n…

### 64. item_id: 3fac72ca10e429c3
- 片段：`Ἑλλάς`
- 文字系统：Greek
- 上下文：…」。现代公式是「语言 + 历史神话 + 领土主权」。Rum Millet 里的希腊人变成 Ἑλλάς 的国民；Cisleithania 的捷克人变成 Československo 的主体；C…

### 65. item_id: 4ff2b505874f84ae
- 片段：`حلب`
- 文字系统：Arabic
- 上下文：…ayriye）消灭耶尼切里。与此同时，阿扬（ayan）地方豪强、如阿勒颇（Halep / حلب）、伊奥阿尼纳的阿里帕夏（Tepedelenli Ali Paşa / Ali Pasha…

### 66. item_id: 1d34e9b5e96b6d19
- 片段：`القانونى`
- 文字系统：Arabic
- 上下文：…中枢。\n\n**第四，法律多元与苏莱曼式集权。** Süleyman I（Kanuni / القانونى，西方称 Suleiman the Magnificent）把世俗法（kanun）与沙里亚…

### 67. item_id: b8e34654fcb7a9c4
- 片段：`باشا`
- 文字系统：Arabic
- 上下文：…Ioannina**、埃及的 **Muhammad Ali Pasha（محمد علي باشا）** 及其子 **Ibrahim Pasha**。穆罕默德·阿里几乎把埃及变成独立王朝，…

### 68. item_id: 0f78336af3fe543b
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…不是现代意义上的“土耳其民族国家”在征服邻居，而是一个以**Osman I（ عثمان بن أرطغرل ）**家族为核心、吸收安纳托利亚（Anatolia / Anadolu）突…

### 69. item_id: 053ac7fbf51cce0d
- 片段：`καταστροφή`
- 文字系统：Greek
- 上下文：…亚大屠杀）。\n  - 希腊人在 1919–1923 年经历 **Μικρασιατική καταστροφή**（小亚细亚灾难）与人口交换。\n\n> "帝国用一种语言（奥斯曼主义）试图把差异统一起来的…

### 70. item_id: ee44f17ea1fecbea
- 片段：`въстание`
- 文字系统：Cyrillic
- 上下文：…斯基（Паисий Хилендарски）的史书传统与后来的四月起义（Априлско въстание, 1876）中建构民族叙事；罗马尼亚诸公国走向联合；黑山（Crna Gora / Mon…

### 71. item_id: b96851892ddf6656
- 片段：`Ιδέα`
- 文字系统：Greek
- 上下文：… Trento/Trieste，塞尔维亚王国之于 Bosna，希腊王国之于 Μεγάλη Ιδέα（伟大理想）下的 Σμύρνη/İzmir 与 Κρήτη。相反，缺乏外部母国的族群（如库…

### 72. item_id: 2565cab45c6e7323
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：… 希腊：Rigas Feraios 的《Θούριος》战歌、敖德萨成立的 Φιλική Εταιρεία（友谊社），1821 年起义，1830 年独立。\n- 塞尔维亚：Karađorđe Pet…

### 73. item_id: 226937dd3a8f7278
- 片段：`πληθυσμῶν`
- 文字系统：Greek
- 上下文：…3 年《洛桑条约》（Treaty of Lausanne）用人口交换（ἀνταλλαγή πληθυσμῶν）把安纳托利亚的 Rum 与希腊的穆斯林对调。新国家土耳其共和国（Türkiye Cumh…

### 74. item_id: 195f24745a4a00c2
- 片段：`Борислав`
- 文字系统：Cyrillic
- 上下文：…利的小麦与畜牧、阿尔卑斯的木材、的里雅斯特的出海口、加利西亚的石油（Borysław / Борислав），构成关税同盟式的内部市场。1867 年后的奥匈仍共享贸易政策。对捷克企业家和匈牙利粮食…

### 75. item_id: 538092ba6f633552
- 片段：`Πατριαρχεῖον`
- 文字系统：Greek
- 上下文：… Patriarchate of Constantinople（Οἰκουμενικὸν Πατριαρχεῖον）** 为枢纽；亚美尼亚人有 **Armenian Apostolic** 的 mille…

### 76. item_id: 0b6d31c4f3508f84
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…| Praha, Budapest, Trieste, Lemberg / Lwów / Львів |\n\n> 「哈布斯堡的统一不是民族融合，而是一纸又一纸继承契约、一次又一次等级会议的讨价…

### 77. item_id: 0198f886b270a270
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…m\n- Poles / Polacy、Ruthenians / Ukrainians / Русини：Galizien（Galicia），城市中心如 Lemberg / Lwów / Льв…

### 78. item_id: 56aaf55640323ab1
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…文书的群体之一。1916 年 Sharif Hussein bin Ali（الحسين بن علي）在 Mecca 发动 Arab Revolt，Faisal 与 T. E. La…

### 79. item_id: 91a52bcc0f87d416
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：…鲁塞尼亚人**（Русини / Ukraïnci），主要在加利西亚（Galicja / Галичина）\n- **克罗地亚人**（Hrvati）、**斯洛文尼亚人**（Slovenci）、**…

### 80. item_id: 1f8849b9ec26acae
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：… 13 世纪末安纳托利亚西北的一个突厥—伊斯兰边疆酋长国。其创始者 **Osman I（ عثمان بن أرطغرل ）** 的后继者 **Orhan**、**Murad I**、**B…

### 81. item_id: a59f43f93ed594b1
- 片段：`Друго`
- 文字系统：Cyrillic
- 上下文：… | 意义 |\n|---|---|---|\n| 1804 / 1815 | Прво / Друго српски устанак（第一、第二次塞尔维亚起义），Karađorđe Petro…

### 82. item_id: 5664cb254308018a
- 片段：`الحسين`
- 文字系统：Arabic
- 上下文：…独立。第一次世界大战中，麦加谢里夫侯赛因（Sharif Husayn ibn Ali / الحسين بن علي）发动阿拉伯起义（Arab Revolt）；穆斯塔法·凯末尔（Mustafa…

### 83. item_id: db95c9104b4976ba
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…、伊斯兰教法、军事边疆与教团自治**叠加起来的复合秩序。从奥斯曼一世（Osman I / عثمان غازى）在比提尼亚（Bithynia）的小规模gazâ活动，到穆罕默德二世（Mehme…

### 84. item_id: dc690f2d5992181d
- 片段：`عليه`
- 文字系统：Arabic
- 上下文：…纸、征兵名册和学校教科书同时撕开。奥斯曼帝国（Ottoman Empire / دولت عليه عثمانیه）、哈布斯堡君主国（Habsburgermonarchie）以及西蒙·玻利…

### 85. item_id: a854d1a4eeadacd9
- 片段：`الحسين`
- 文字系统：Arabic
- 上下文：…敏感。第一次世界大战中的阿拉伯起义（**Sharif Hussein bin Ali / الحسين بن علي** 在 **Mecca** 起事，其子 **Faisal** 与 **Ab…

### 86. item_id: 83b06c4f1b077acd
- 片段：`Κρήτη`
- 文字系统：Greek
- 上下文：…而独立；\n   - 1908 年**保加利亚正式宣布独立**、**克里特（Girit / Κρήτη）**与希腊合并进程加速；\n   - 1912–1913 年**巴尔干战争**中，塞尔维亚…

### 87. item_id: 87d1b1c7dafb6910
- 片段：`размежевание`
- 文字系统：Cyrillic
- 上下文：…和国联盟成立条约》，苏联正式成立。此后中亚各共和国经过民族划界（национальное размежевание）陆续成为加盟共和国；一九三六年宪法确认了加盟共和国的名单轮廓；二战后波罗的海三国、摩尔达…

### 88. item_id: 24f4c133fec8edbc
- 片段：`خليفة`
- 文字系统：Arabic
- 上下文：…）、麦地那（Madīnah / المدينة）的监护权，苏丹兼哈里发（Halife / خليفة）的双重身份为阿拉伯行省提供了宗教正当性。苏莱曼一世（Süleyman I，Kanuni …

### 89. item_id: 8537e446d1c440ca
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…、Mähren、Galizien（Galicia，首府 Lemberg / Lwów / Львів）、Bukowina（Czernowitz / Чернівці）、Küstenland（…

### 90. item_id: 9a3050d8e75e9a5e
- 片段：`Κολοκοτρώνης`
- 文字系统：Greek
- 上下文：…ς）的科洛科特罗尼斯（Theodoros Kolokotronis / Θεόδωρος Κολοκοτρώνης），也有欧洲 philhellenes。1830 年前后塞尔维亚自治、1852–1878 …

### 91. item_id: 7dc57f7ec1c1711e
- 片段：`دمشق`
- 文字系统：Arabic
- 上下文：…/ Σμύρνη）、Halep（Aleppo / حلب）、Şam（Damascus / دمشق）、Kahire（Cairo / القاهرة）、Bağdat 构成跨宗教的商业节点。希…

### 92. item_id: 30d1d8693f8c7466
- 片段：`العزيز`
- 文字系统：Arabic
- 上下文：…al（فيصل）** 进入 **Damascus**；同时 **Ibn Saud（عبد العزيز آل سعود）** 在 **Najd** 扩张。阿尔巴尼亚人 **Ismail Qem…

### 93. item_id: 572e90620b04e017
- 片段：`أرطغرل`
- 文字系统：Arabic
- 上下文：…国家起于小亚细亚西北的边疆（uç / gaza）政权。Osman I（ عثمان بن أرطغرل，约 1299 年起事）及其后继者 Orhan、Murad I、Bayezid I（Yıl…

### 94. item_id: 0823da0c30e08e4c
- 片段：`الحميد`
- 文字系统：Arabic
- 上下文：…与人口调查，把「谁是谁」第一次清清楚楚地登记下来。\n\nAbdülhamid II（عبد الحميد ثانى）的泛伊斯兰主义与 Hamidiye 骑兵，是对 Tanzimat 的反动，却把…

### 95. item_id: e77c2bd2b5dac007
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…s（Θεόδωρος Κολοκοτρώνης）在伯罗奔尼撒（Peloponnese / Πελοπόννησος）作战，而爱奥尼亚群岛（Ionian Islands）、纳夫普利翁（Nafplio）、米索…

### 96. item_id: 46e41aade9f03f10
- 片段：`Κωνσταντινούπολις`
- 文字系统：Greek
- 上下文：…Fatih Sultan Mehmet）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολις），将其改建为伊斯坦布尔（İstanbul），帝国从此拥有一个真正的世界性首都。\n\n统一机…

### 97. item_id: 8827452f81af64af
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…ovo polje | 附庸、后来的自治 | 纳贡、边民 |\n| Bulgarlar / Българи | Filibe, Sofya, Varna | 附庸、教会 | 农业税基 |\n| Ro…

### 98. item_id: 25bac30aff68b4e0
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…Yeghern）、1916 年由麦加谢里夫侯赛因·本·阿里（الشريف حسين بن علي）领导的阿拉伯大起义（与 T. E. Lawrence、赛克斯—皮科协定纠缠在一起）、19…

### 99. item_id: fc6bdd49a094c2d2
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…校、修铁路、通电报，这些设施同时成了民族主义传播的基础设施。**萨洛尼卡（Selanik／Θεσσαλονίκη）** 既是青年土耳其党的摇篮，也是保加利亚、希腊、犹太、马其顿各派活动的中心。\n\n###…

### 100. item_id: 05bd4090e5c93fe4
- 片段：`България`
- 文字系统：Cyrillic
- 上下文：…Moldova 1859 在 Alexandru Ioan Cuza 之下合并；\n- **България**：1870 年素丹敕令设立 **Български Екзархат**（保加利亚督主…

### 101. item_id: 72e17b566c75432c
- 片段：`των`
- 文字系统：Greek
- 上下文：…923，Lausanne / Lozan）所涉及的 Καθολική Ανταλλαγή των Πληθυσμών，标志着统一机制的彻底逆转：从前用米勒特把异教徒留在帝国里，现在用人口…

### 102. item_id: 1086d62c3e149c9d
- 片段：`Паисий`
- 文字系统：Cyrillic
- 上下文：…|\n| 米勒特内部的民族分裂 | 希腊独立、保加利亚主教区 | Kolokotronis、Паисий | 希腊人、保加利亚人 |\n| 平等改革的反噬 | Tanzimat、1876 宪法 |…

### 103. item_id: b145553dc81b5794
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…a revolucija，1804 起）；\n2. **希腊独立战争**（Ελληνική Επανάσταση，1821–1832），拜伦（Lord Byron）等欧洲浪漫主义者亲赴助战；\n3. **…

### 104. item_id: c6766a108930fbfc
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…）的波兰—犹太—鲁塞尼亚交错、切尔诺夫策（Czernowitz / Cernăuți / Чернівці）的多元大学。哈布斯堡不是消灭差异，而是把差异变成歌剧、统计年鉴和议会辩论。\n\n### 2…

### 105. item_id: fcff4eec96b81e78
- 片段：`Οικουμενικό`
- 文字系统：Greek
- 上下文：…“民族自治”，而是按宗教共同体划分的法权与税权单位。Rum millet（希腊正教徒，由 Οικουμενικό Πατριαρχείο Κωνσταντινουπόλεως 牧首代表）、Ermeni …

### 106. item_id: a008b5ecc20b8136
- 片段：`العراق`
- 文字系统：Arabic
- 上下文：…生分裂 |\n| 继承实体 | Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية …

### 107. item_id: c35776e159192da7
- 片段：`Буковина`
- 文字系统：Cyrillic
- 上下文：…Galizien und Lodomerien）**、**布科维纳（Bukowina / Буковина）**、**达尔马提亚（Dalmatien）**、**波斯尼亚（1878/1908）**等…

### 108. item_id: e280f014c2853f5e
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…ē、Chaldeans\n- 巴尔干的 Serbs / Срби、Bulgarians / Българи、Bosniaks / Bošnjaci、Croats、Vlachs / Aromania…

### 109. item_id: dc811ae2de05a55a
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…族主义把宗教米勒特改写成民族国家。** 1821 年希腊独立战争在摩里亚（Morea / Πελοπόννησος）、海德拉岛（Hydra）、斯佩察岛（Spetses）爆发，卡波季斯特里亚斯（Ioanni…

### 110. item_id: 74d2b902ec633969
- 片段：`Հայեր`
- 文字系统：Armenian
- 上下文：…/ Ἕλληνες 与斯拉夫正教徒）、Ermeni millet（Armenians / Հայեր）、Yahudi millet（Jews，含 Sephardim 与 Romaniote）…

### 111. item_id: ac53a05820acda1a
- 片段：`въстание`
- 文字系统：Cyrillic
- 上下文：…国家**；Vasil Levski、Hristo Botev、1876 Априлско въстание；\n- **Հայաստան**：Հնչակ (Hunchak, 1887)、Դաշնակ…

### 112. item_id: b8c350fc294f683d
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…Miloš Obrenović）；\n   - 1821 年希腊独立战争（Ελληνική Επανάσταση），Ypsilantis、Kolokotronis 等人主导；\n   - 1876—187…

### 113. item_id: c060e6755b97ce9b
- 片段：`ἀνταλλαγή`
- 文字系统：Greek
- 上下文：…、并以 1923 年 Ελλάδα–Türkiye 人口互换（Lausanne 框架下的 ἀνταλλαγή / mübadele，涉及 Smyrna / İzmir、Trabzon、Girit /…

### 114. item_id: 5ccacd8ef6d02117
- 片段：`Херцеговина`
- 文字系统：Cyrillic
- 上下文：…Herzegowina（Bosnia and Herzegovina / Босна и Херцеговина）本为堵住塞尔维亚，却把 Sarajevo 变成火药库。1914 年 6 月 28 日，G…

### 115. item_id: a79bd65a14019be2
- 片段：`غازى`
- 文字系统：Arabic
- 上下文：…亚（Bithynia）的边疆侯国，以 Osman I（Osman Gazi， عثمان غازى）之名立国，历经 Bursa、Edirne（Adrianople），直到 1453 年 M…

### 116. item_id: cfa4cdfaa14a59fa
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…aios 用古典希腊的语汇重新想象 Ἑλλάς（Hellas）；Odessa 的秘密社团 Φιλική Εταιρεία（友谊社）在 1814 年成立。\n\n### （二）第一波剥离：巴尔干（1…

### 117. item_id: cf4f65f9b05a68f1
- 片段：`Πατριαρχείο`
- 文字系统：Greek
- 上下文：…马尼亚人；希腊语、斯拉夫语、阿尔巴尼亚语 | 君士坦丁堡普世牧首（Οικουμενικό Πατριαρχείο） | 人头税、商业网络、外交中介 |\n| 亚美尼亚—格里高利共同体 | 亚美尼亚人（Հա…
