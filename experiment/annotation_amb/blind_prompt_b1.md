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

### 1. item_id: 3b038dfb84e19508
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…İstanbul、Edirne、Bursa、Selanik（Thessaloniki / Θεσσαλονίκη）、Şam（Damascus / دمشق）、Bağdat（Baghdad / بغداد…

### 2. item_id: 030af81bd3d978b6
- 片段：`قانونى`
- 文字系统：Arabic
- 上下文：…此后，Süleyman I（Kanuni Sultan Süleyman， سليمان قانونى）时代的法律编纂、İstanbul—Edirne—Bursa 三角核心、以及从 Belgr…

### 3. item_id: 8aa66c8032f89545
- 片段：`Београд`
- 文字系统：Cyrillic
- 上下文：…anople）、斯科普里（Üsküp / Скопје）、贝尔格莱德（Belgrad / Београд），都是这条走廊上的节点。\n\n**（5）法律多元。**  \n沙里亚（şeriat）管穆斯林…

### 4. item_id: 34372df68eead575
- 片段：`Դաշնակցութիւն`
- 文字系统：Armenian
- 上下文：…革命曾让 Armenian Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն）、Arabists、Albanian notables 产生过宪政共处的幻想。但连续战争…

### 5. item_id: 837138340c068f63
- 片段：`Ελληνική`
- 文字系统：Greek
- 上下文：…ić、Miloš Obrenović | 首个事实自治的巴尔干实体 |\n| 1821 | Ελληνική Επανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρο…

### 6. item_id: bc3611c36ab31c16
- 片段：`Галичина`
- 文字系统：Cyrillic
- 上下文：…洛伐克、罗马尼亚、克罗地亚强推马扎尔语学校；\n   - **加利西亚（Galicja / Галичина）**：波兰贵族对乌克兰农民的支配；\n   - **克罗地亚—塞尔维亚**：Ante St…

### 7. item_id: 208d2de7f3d34ae6
- 片段：`عثمانليجه`
- 文字系统：Arabic
- 上下文：…用主义行政**  \n   高门（Bâb-ı Âli / Sublime Porte）使用 عثمانليجه（Ottoman Turkish，波斯—阿拉伯语汇极重的书面语），司法用 شريعة（sh…

### 8. item_id: da0923a688e3a57d
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…iaks）、塞尔维亚人（Serbs / Срби）、保加利亚人（Bulgarians / Българи）的子弟，反而比安纳托利亚土著更接近权力核心。\n- **米勒特（millet）制度**：不…

### 9. item_id: 2b839492115da213
- 片段：`کورد`
- 文字系统：Arabic
- 上下文：…、波斯尼亚穆斯林（Bošnjaci）\n- 阿拉伯人（العرب）、库尔德人（Kurd / کورد）、切尔克斯人（Адыгэ）\n- 犹太人（尤其是 1492 年后从西班牙逃来的塞法迪犹太人…

### 10. item_id: fdab10cc867553c0
- 片段：`Империя`
- 文字系统：Cyrillic
- 上下文：…iglich Monarchie（哈布斯堡帝国／奥匈帝国）**、**Российская Империя（俄罗斯帝国）**、**Gran Colombia（大哥伦比亚）**……它们的崩解虽然发生…

### 11. item_id: 2c24a8da271c63d4
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…alicja（Kraków, Lwów） | Franciszek Smolka |\n| Русини/Ukrajinci（鲁塞尼亚人） | ~8% | Ost-Galizien, Bukow…

### 12. item_id: b63555606412c59b
- 片段：`العراق`
- 文字系统：Arabic
- 上下文：…iyā / سوريا）、外约旦（Transjordan）、伊拉克（al-ʿIrāq / العراق）带入英国委任统治的轨道。库尔德埃米尔国的残存自治，在 19 世纪被逐一削平，却未转化成对…

### 13. item_id: 407bd85fb190c619
- 片段：`Екзархат`
- 文字系统：Cyrillic
- 上下文：…Iași、București |\n| 1870 | 保加利亚督主教区（Български Екзархат）设立 | 从 Rum milleti 中脱离，**宗教分家先于政治分家** |\n| 18…

### 14. item_id: 68311fb5c4dd7528
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：…usini / Ukrainians | Galizien 东部, Bukowina | Українська |\n| Rumâni | Siebenbürgen, Banat, Bukowina |…

### 15. item_id: 3575efa0a8e4a0f0
- 片段：`Φαναριώτες`
- 文字系统：Greek
- 上下文：…）；后宫与外交网络连接克里米亚、高加索与威尼斯。希腊法纳尔人（Phanariotes / Φαναριώτες）出任摩尔达维亚（Moldavia / Moldova）与瓦拉几亚（Wallachia /…

### 16. item_id: 99c645c9d57df7f9
- 片段：`حسين`
- 文字系统：Arabic
- 上下文：…灭绝（Medz Yeghern）、1916 年由麦加谢里夫侯赛因·本·阿里（الشريف حسين بن علي）领导的阿拉伯大起义（与 T. E. Lawrence、赛克斯—皮科协定纠缠…

### 17. item_id: 7ff31f9019e95b81
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：… 捷克人（Češi）、波兰人（Polacy）、鲁塞尼亚人/乌克兰人（Ruthenen / Українці）、斯洛文尼亚人（Slovenci）、意大利人（Italiani） |\n| 外莱塔尼亚（T…

### 18. item_id: 2d746f8c1feaa30d
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…自治，却把Kraków与Lwów视为民族复兴基地。鲁塞尼亚人/乌克兰人（Rusíni / Українці）夹在波兰贵族与维也纳之间。克罗地亚人（Hrvati）、斯洛文尼亚人（Slovenci）、…

### 19. item_id: e970c8377b68fc73
- 片段：`محمد`
- 文字系统：Arabic
- 上下文：…的，是 1453 年 **Mehmed II（Fatih Sultan Mehmed / محمد ثانى）** 攻陷 **Konstantiniyye / İstanbul**。从此，…

### 20. item_id: 692ae76e0ddf306d
- 片段：`Русини`
- 文字系统：Cyrillic
- 上下文：…| Polacy | ~10% | Galicja (Kraków, Lwów) |\n| Русини / Ruthenen | ~8% | Ostgalizien, Bukowina |\n|…

### 21. item_id: 473abd813cb83b8a
- 片段：`руська`
- 文字系统：Cyrillic
- 上下文：…túr**、罗马尼亚的 **Andrei Șaguna**、乌克兰的 **Головна руська рада**（鲁塞尼亚最高委员会）。\n- 1848 革命：Franz Joseph 上台…

### 22. item_id: 6497f93905c098ce
- 片段：`Ὀρθόδοξοι`
- 文字系统：Greek
- 上下文：…of Lausanne）确认土耳其共和国，同时规定希腊—土耳其人口互换（涉及约一百五十万 Ὀρθόδοξοι / Rum 与穆斯林）。奥斯曼的多民族身体被「民族同质化手术」终结。\n\n> 解体机制可以…

### 23. item_id: a85858f0619287b8
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…希腊：Rigas Feraios 的《Θούριος》、敖德萨（Odessa）成立的 **Φιλική Εταιρεία**（友谊社）、1821 年 Alexandros Ypsilantis…

### 24. item_id: 10ca8256792bd3aa
- 片段：`Західно-Українська`
- 文字系统：Cyrillic
- 上下文：…夫。\n- 加利西亚被瓜分：西部入波兰（II Rzeczpospolita），东部经短命的 Західно-Українська Народна Республіка 后并入波兰。\n- Cisleithanien 剩下…

### 25. item_id: 8d3cfd3a4c278fa2
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…希腊独立，把 Rum millet 中最具商业网络与欧洲同情的部分撕裂出去；Φιλική Εταιρεία、Ypsilantis、Kapodistrias、后来的 Otto 王朝，使“Hellen…

### 26. item_id: 91c57cbc9af136f9
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…ów / Львів）、Bukowina（Czernowitz / Cernăuți / Чернівці）、以及匈牙利侧的 Croatia-Slavonia、Fiume / Rijeka。统一靠…

### 27. item_id: ccbd33035027706d
- 片段：`Φανάρι`
- 文字系统：Greek
- 上下文：…米勒特（millet）宗教共同体**：Rum Millet（东正教，以 rum 宗主教在 Φανάρι / Fener 的座位为中心）、Ermeni millet（亚美尼亚使徒教会）、Yahu…

### 28. item_id: 13a7a5c4420cce38
- 片段：`Πελοπόννησος`
- 文字系统：Greek
- 上下文：…独立战争（Ελληνική Επανάσταση），有爱琴海岛民、摩里亚（Morea / Πελοπόννησος）的科洛科特罗尼斯（Theodoros Kolokotronis / Θεόδωρος Κ…

### 29. item_id: 1a6f5a081454140f
- 片段：`Յ`
- 文字系统：Armenian
- 上下文：…n Revolutionary Federation（Dashnaktsutyun， Հ.Յ.Դ.）在 Van、Erzurum、Zeytun 活动；帝国则愈发以「叛乱」定义整个 Er…

### 30. item_id: f6ed5434ca085cc5
- 片段：`ثانى`
- 文字系统：Arabic
- 上下文：…「谁是谁」第一次清清楚楚地登记下来。\n\nAbdülhamid II（عبد الحميد ثانى）的泛伊斯兰主义与 Hamidiye 骑兵，是对 Tanzimat 的反动，却把 Kürt…

### 31. item_id: 00ee248ae1d8cb8f
- 片段：`Паскевич`
- 文字系统：Cyrillic
- 上下文：…的约西普·耶拉契奇（Josip Jelačić）进军匈牙利；俄罗斯的帕斯凯维奇（Иван Паскевич / Ivan Paskevich）在 1849 年帮助扑灭匈牙利独立战争。帝国活下来了，…

### 32. item_id: f8d8f84d6b90db01
- 片段：`ханство`
- 文字系统：Cyrillic
- 上下文：…和国的方式承认苏丹宗主权；克里米亚汗国（Qırım Hanlığı / Крымское ханство）的格来王朝（Giray）是伊斯兰盟友而非普通行省；在伊拉克（ʿIrāq）、汉志（Hija…

### 33. item_id: 08d7cf7242677656
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…（Sephardim）在 1492 年后大量迁入塞萨洛尼基（Thessaloniki / Θεσσαλονίκη，土耳其语 Selânik）、伊兹密尔（İzmir / Smyrna / Σμύρνη）。…

### 34. item_id: 308970eb20fc0c6f
- 片段：`Μακεδονικό`
- 文字系统：Greek
- 上下文：…Bulgarian Exarchate，1870）与马其顿问题（Makedonski / Μακεδονικό ζήτημα）连续出现。同一套东正教牧首体系，再也无法代表互相敌对的“民族”。\n\n**3…

### 35. item_id: 503936cd794a49ee
- 片段：`Υψηλάντης`
- 文字系统：Greek
- 上下文：…i Eteria 推动，Alexandros Ypsilantis（Αλέξανδρος Υψηλάντης）在 Moldavia 起事，Theodoros Kolokotronis（Θεόδωρο…

### 36. item_id: 3d5d556dc3cfe71f
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：… 族群：Türk, Arab, Kürt, Έλληνες, Ermeni, Srbi, Българи, Češi, Magyarok, Români, Hrvati, criollos, i…

### 37. item_id: 28d1c42d9b6a03d4
- 片段：`Դ`
- 文字系统：Armenian
- 上下文：…orđe Petrović）到亚美尼亚革命联盟（Dashnaktsutyun / Հ.Յ.Դ.），军事网络加上巴黎、日内瓦、莫斯科的印刷品。\n5. **列强把承认当作武器**：俄国自…

### 38. item_id: 5dd105ae83c53d7e
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…t；犹太人（Yahudiler / Jews）在伊斯坦布尔、萨洛尼卡（Selanik / Θεσσαλονίκη / Thessaloniki）、伊兹密尔（İzmir / Smyrna）等地形成商贸与翻…

### 39. item_id: 1e86f73aed1ac4d0
- 片段：`Ανταλλαγή`
- 文字系统：Greek
- 上下文：…—土耳其人口交换（1923，Lausanne / Lozan）所涉及的 Καθολική Ανταλλαγή των Πληθυσμών，标志着统一机制的彻底逆转：从前用米勒特把异教徒留在帝国里，现…

### 40. item_id: 4925a00e711ab6c1
- 片段：`Ελληνική`
- 文字系统：Greek
- 上下文：…Eteria（友谊社）在 Odessa、Wien 等地策动，最终在英法俄支持下建立独立的 Ελληνική Δημοκρατία 前身。\n- **塞尔维亚起义**（Karađorđe Petrov…

### 41. item_id: 81d34d20a2561d60
- 片段：`Πατριαρχείο`
- 文字系统：Greek
- 上下文：… 东正教徒、部分 Slavic 东正教徒 | 君士坦丁堡普世牧首（Οικουμενικό Πατριαρχείο） | 以教会户籍管理巴尔干与安纳托利亚基督徒 |\n| millet-i Ermeni |…

### 42. item_id: ccc263eaa9bb6963
- 片段：`Срби`
- 文字系统：Cyrillic
- 上下文：…腊人、保加利亚人（Bulgarians / Българи）、塞尔维亚人（Serbs / Срби）、阿尔巴尼亚人（Albanians / Shqiptarë）、瓦拉几人（Vlachs）可…

### 43. item_id: 7356b45a3d43ceef
- 片段：`церква`
- 文字系统：Cyrillic
- 上下文：…reek Catholics / Українська греко-католицька церква）与犹太社区。约瑟夫主义（Josephinismus）把教会置于国家之下，用官僚而非教皇来…

### 44. item_id: da2a201f1fa674d9
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…亚民族」。希腊独立战争（1821–1830）中，Filiki Eteria（Φιλική Εταιρεία）在敖德萨（Odessa / Одесса）密谋， Theodoros Kolokotro…

### 45. item_id: d4d1e7e59777567d
- 片段：`فيصل`
- 文字系统：Arabic
- 上下文：…动 1916 年阿拉伯起义（الثورة العربية）。费萨尔（Faisal I / فيصل الأول）的部队与艾伦比（Edmund Allenby）进入大马士革（Dimashq …

### 46. item_id: fd7c8a2c0d6ef472
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…(katharevousa)；组织上有 1814 年成立于 Odessa 的秘密会社 **Φιλική Εταιρεία**；1821 年 Alexandros Ypsilantis 在多瑙河…

### 47. item_id: 0d560394ff6dcddb
- 片段：`العربية`
- 文字系统：Arabic
- 上下文：…рия、Србија、العراق、سوريا、لبنان、الأردن、المملكة العربية السعودية 等 | Österreich、Magyarország、Českosl…

### 48. item_id: bf704b52ebb0cf96
- 片段：`سوريا`
- 文字系统：Arabic
- 上下文：…sal / فيصل）与 T. E. Lawrence 的合作把叙利亚（Sūriyā / سوريا）、外约旦（Transjordan）、伊拉克（al-ʿIrāq / العراق）带入英国…

### 49. item_id: 88fcfa933d5cc614
- 片段：`русский`
- 文字系统：Cyrillic
- 上下文：…广、统一教育体系与干部交流，使各民族在空间上高度交错，又在文化政治上形成「苏联人」认同与 русский язык 作为通用语的并存格局。\n\n**二战后的领土与秩序固化。** 二战胜利极大强化了…

### 50. item_id: 1c5988c356ef485a
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…l, Cúcuta, Ayacucho  \n- 族群：Türk, Arab, Kürt, Έλληνες, Ermeni, Srbi, Българи, Češi, Magyarok, Româ…

### 51. item_id: 45fa89db3eaf2e4c
- 片段：`Αθήνα`
- 文字系统：Greek
- 上下文：…psilantis）在多瑙两公国的起事；1830 年希腊王国成立，雅典（Athens / Αθήνα）成为民族首都，君士坦丁堡牧首的超民族权威被民族教会削弱。\n- **塞尔维亚人、黑山人、保…

### 52. item_id: bb1f5be3549996c1
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…：** 1916 年 Mekke 的 Hussein bin Ali（الحسين بن علي，Sharif of Mecca）发动 Arab Revolt；Faisal（فيصل）与…

### 53. item_id: 03d62a85cd6fbd9b
- 片段：`Ελλάς`
- 文字系统：Greek
- 上下文：…用 Türkçülük 与战时驱逐把容器砸碎。继承者是民族国家与委任统治：Türkiye、Ελλάς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لب…

### 54. item_id: e95f01f361bf9815
- 片段：`سليمان`
- 文字系统：Arabic
- 上下文：…尔 | 边缘武装精英 | 包税与自治换取秩序 |\n\n苏莱曼一世（Süleyman I / سليمان قانونى，Kanunî）时代的「古典高峰」，使这套机制看起来几乎可以永续：贝尔格莱德…

### 55. item_id: 66bfbce9b1ebb852
- 片段：`Ἕλληνες`
- 文字系统：Greek
- 上下文：…1 年起的希腊独立运动，把 rum millet 中的一部分改写成「Hellenes / Ἕλληνες」的民族事业：伊普西兰蒂斯（Alexandros Ypsilantis）、科莱蒂斯（Ioa…

### 56. item_id: 7a03c088ce6a817d
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…雅那（Ljubljana / Laibach）、利沃夫（Lemberg / Lwów / Львів）各自寻找新的国家屋顶。深层机制则要早得多。\n\n**民族语言的政治化，把「等级」改写成「人…

### 57. item_id: 382c6e361dcc02df
- 片段：`محمد`
- 文字系统：Arabic
- 上下文：…比提尼亚（Bithynia）的小规模gazâ活动，到穆罕默德二世（Mehmed II / محمد ثانى，Fatih Sultan Mehmed）于 1453 年攻克君士坦丁堡（Con…

### 58. item_id: 1be9a282ecbf4cda
- 片段：`عثمانیه`
- 文字系统：Arabic
- 上下文：…Empire / *Osmanlı İmparatorluğu* / دولت عليه عثمانیه）、哈布斯堡帝国（Habsburgermonarchie，1867年后为奥匈帝国 Öste…

### 59. item_id: e9ded6b03d6e1944
- 片段：`Црна`
- 文字系统：Cyrillic
- 上下文：…ip**（波斯尼亚塞族青年，属 Mlada Bosna / Young Bosnia，与 Црна рука / Black Hand 有联系）在 Sarajevo 刺杀了皇位继承人 **…

### 60. item_id: bb3e246f4c1fed61
- 片段：`بن`
- 文字系统：Arabic
- 上下文：…、**Hejaz** 的 **Sharif Hussein bin Ali（الحسين بن علي）** 起事、**Faisal** 与 **T. E. Lawrence** 所象…

### 61. item_id: 92b4ce88fe43198e
- 片段：`Українська`
- 文字系统：Cyrillic
- 上下文：…ement 与南斯拉夫语言统一；\n  - **Taras Shevchenko** 塑造 Українська 文学；\n  - **Adam Mickiewicz** 象征 Polski 民族文学（虽…

### 62. item_id: 28eb770b9af1b309
- 片段：`Հ`
- 文字系统：Armenian
- 上下文：…arađorđe Petrović）到亚美尼亚革命联盟（Dashnaktsutyun / Հ.Յ.Դ.），军事网络加上巴黎、日内瓦、莫斯科的印刷品。\n5. **列强把承认当作武器**…

### 63. item_id: 9e1027eba732f997
- 片段：`Ελλήνων`
- 文字系统：Greek
- 上下文：…ronis）与海德拉岛船主把“Rum”从帝国米勒特身份改写为希腊民族（Έθνος των Ελλήνων）；1830 年代穆罕默德·阿里（Muḥammad ʿAlī Pasha）在埃及坐大，叙利…

### 64. item_id: c6f0bb5dfc155567
- 片段：`Ελλάς`
- 文字系统：Greek
- 上下文：…战败瞬间的同时申报独立 | 无外部战败，纯内生分裂 |\n| 继承实体 | Türkiye、Ελλάς、България、Србија、العراق、سوريا、لبنان、الأردن、ال…

### 65. item_id: 0ba5d6dd9ba9a8ea
- 片段：`Եկեղեցի`
- 文字系统：Armenian
- 上下文：…cumenical Patriarch）；亚美尼亚使徒教会（Հայ Առաքելական Եկեղեցի）有自己的 millet；犹太人（Yahudiler / Jews）在伊斯坦布尔、萨洛尼卡…

### 66. item_id: bc2944e0f2f04ccf
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…（Bulgarian Exarchate），与希腊牧首争夺马其顿（Macedonia / Μακεδονία）的乡村教区——宗教米勒特内部先裂成民族教会，再裂成民族国家。亚美尼亚人在六省（Vilây…

### 67. item_id: fe095b98cedc58c1
- 片段：`екзархия`
- 文字系统：Cyrillic
- 上下文：…国。\n- 保加利亚：1870 年苏丹敕令允许成立**保加利亚督主教区（Българска екзархия）**，正式把保加利亚人从"Rum milleti"里切割出去——帝国自己签发了民族分离的…

### 68. item_id: a68f4aa7bd19fcab
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…uden），尤其在 Wien、Praha、Budapest、Lemberg（Lwów / Львів）\n\n#### 2. 天主教作为"文明黏合剂"\n\n- 反宗教改革时期的哈布斯堡以罗马天主教…

### 69. item_id: 77e027680800dcd9
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…Poles（Polacy）、Ruthenen / Ukrainians（Русини / Українці）、Slovaks（Slováci）、Slovenes（Slovenci）、Serbs（С…

### 70. item_id: 225f9e8918fb6a0d
- 片段：`Принцип`
- 文字系统：Cyrillic
- 上下文：…成火药库。1914 年 6 月 28 日，Gavrilo Princip（Гаврило Принцип）在拉丁桥附近刺杀 Erzherzog Franz Ferdinand 与 Sophie …

### 71. item_id: d47e2131e240fc37
- 片段：`или`
- 文字系统：Cyrillic
- 上下文：…*Black Hand / Unification or Death（Уједињење или смрт）**。**Gavrilo Princip** 在 **Sarajevo** 刺…

### 72. item_id: b0f38520ab87eb67
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…教社区自治。\n    - 希腊东正教米勒特由君士坦丁堡普世牧首（Οικουμενικός Πατριάρχης）领导；\n    - 亚美尼亚使徒教会有独立的宗主教（Katholikos）；\n    -…

### 73. item_id: 51c00eb93a329496
- 片段：`Εταιρεία`
- 文字系统：Greek
- 上下文：…evousa)；组织上有 1814 年成立于 Odessa 的秘密会社 **Φιλική Εταιρεία**；1821 年 Alexandros Ypsilantis 在多瑙河两公国举事失败，但…

### 74. item_id: 00e38d05745a838f
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…）、波兰人（Polacy）、鲁塞尼亚人/乌克兰人（Ruthenen / Rusyny / Українці）、罗马尼亚人（Români）、斯洛文尼亚人（Slovenci）、克罗地亚人、塞尔维亚人（…

### 75. item_id: 7df627555892d641
- 片段：`Φιλική`
- 文字系统：Greek
- 上下文：…巴尔干实体 |\n| 1821 | Ελληνική Επανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρος Υψηλάντης | 米利特制的道德破产：牧首…

### 76. item_id: bef2c7427f30c06c
- 片段：`Мехмед-паша`
- 文字系统：Cyrillic
- 上下文：…化」整合技术：波斯尼亚的索科卢·穆罕默德帕夏（Sokollu Mehmed Paşa / Мехмед-паша Соколовић）就是典型。\n\n**（4）行省与财政。**  \n核心区实行提马尔，边缘…

### 77. item_id: 73a41b25f3ef5a9b
- 片段：`Κολοκοτρώνης`
- 文字系统：Greek
- 上下文：… Moldavia 起事，Theodoros Kolokotronis（Θεόδωρος Κολοκοτρώνης）在 Peloponnese（Πελοπόννησος）作战，最终在 Navarino（1…

### 78. item_id: 30fffbd6331ab939
- 片段：`Μεγάλη`
- 文字系统：Greek
- 上下文：…大：意大利之于 Trento/Trieste，塞尔维亚王国之于 Bosna，希腊王国之于 Μεγάλη Ιδέα（伟大理想）下的 Σμύρνη/İzmir 与 Κρήτη。相反，缺乏外部母国的…

### 79. item_id: 6451a8ed262eabb7
- 片段：`Ιδέα`
- 文字系统：Greek
- 上下文：…t-i Rûm中的Hellene意识激活为独立诉求，Megali Idea（Μεγάλη Ιδέα，伟大理想）随后把İzmir、Trabzon、甚至İstanbul都写成「未完成的希腊」。…

### 80. item_id: c172cd480622a2ea
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…民族运动在 Lemberg 与切尔诺夫策（Czernowitz / Cernăuți / Чернівці）成长。一旦小学用民族语言上课，帝国就不再垄断“何谓受过教育的人”。\n\n**（2）1867…

### 81. item_id: f0dca60cde57dd57
- 片段：`طرابلس`
- 文字系统：Arabic
- 上下文：…Algiers / الجزائر）、突尼斯（Tunis）、的黎波里（Tripoli / طرابلس）以海盗—帕夏体制成为半自治边疆。阿拉伯半岛上的汉志（Hejaz / al-Ḥijāz）因…

### 82. item_id: a42a8fa3a12fd146
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…阿拉伯诸省的离心。** Sharif Hussein bin Ali（الحسين بن علي）在 Mecca 发动 Arab Revolt（1916）；Faisal（فيصل）、La…

### 83. item_id: 8645e18636219b1a
- 片段：`دمشق`
- 文字系统：Arabic
- 上下文：…لأول）的部队与艾伦比（Edmund Allenby）进入大马士革（Dimashq / دمشق）。与此同时，赛克斯—皮科协定（Sykes–Picot Agreement, 1916）已…

### 84. item_id: 5fb2d86b2ed68174
- 片段：`Καθολική`
- 文字系统：Greek
- 上下文：…模死亡与流放、希腊—土耳其人口交换（1923，Lausanne / Lozan）所涉及的 Καθολική Ανταλλαγή των Πληθυσμών，标志着统一机制的彻底逆转：从前用米勒特把…

### 85. item_id: 85a2bb2aeeb85b72
- 片段：`Դաշնակցութիւն`
- 文字系统：Armenian
- 上下文：…年 Tiflis 成立 **Dashnaktsutyun（Հայ Յեղափոխական Դաշնակցութիւն）**。\n- **Macedonian / VMRO**：1893 年 Thessalon…

### 86. item_id: 0abd31d5227dcc6a
- 片段：`Κωνσταντίνος`
- 文字系统：Greek
- 上下文：…ar I Karađorđević）、希腊的康斯坦丁一世（Constantine I / Κωνσταντίνος Αʹ）、黑山的尼古拉一世（Nikola I Petrović-Njegoš）组成巴尔干同…

### 87. item_id: 7b986d6e556254d6
- 片段：`Алексей`
- 文字系统：Cyrillic
- 上下文：…的交换契约。**  \n前线在加利西亚对抗布鲁西洛夫（Aleksei Brusilov / Алексей Брусилов）攻势，在伊松佐河（Isonzo / Soča）对抗意大利，在塞尔维亚对…

### 88. item_id: 9bb8fc889559494d
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…奥斯曼国家起于安纳托利亚西北的 frontier。Osman I（Osman Gazi， عثمان غازى）及其继承者 Orhan、Murad I、Bayezid I（Yıldırım）…

### 89. item_id: f3e3a630ce3ff466
- 片段：`Црногорци`
- 文字系统：Cyrillic
- 上下文：…\n- Albanians / Shqiptarë，以及黑山 Montenegrins / Црногорци\n- Jews：Sephardim（1492 年后大量来自 Iberia）、Romanio…

### 90. item_id: dc2e76da588c6767
- 片段：`علي`
- 文字系统：Arabic
- 上下文：…一种民族主义剧本。** **Sharif Hussein bin Ali（حسين بن علي）** 在 **Mecca / Makkah** 与 **Jeddah** 的起义（191…

### 91. item_id: baf540384899b161
- 片段：`Скопје`
- 文字系统：Cyrillic
- 上下文：…），巴尔干的埃迪尔内（Edirne / Adrianople）、斯科普里（Üsküp / Скопје）、贝尔格莱德（Belgrad / Београд），都是这条走廊上的节点。\n\n**（5）…

### 92. item_id: f080729a3c07efaa
- 片段：`Μακεδονία`
- 文字系统：Greek
- 上下文：…给 Austria-Hungary 占领，把 Macedonia（Makedonya / Μακεδονία）变成火药桶：IMRO（Internal Macedonian Revolutionary…

### 93. item_id: f44aa09481c4da01
- 片段：`Сарајево`
- 文字系统：Cyrillic
- 上下文：…rzegowina | 波斯尼亚穆斯林、塞尔维亚人、克罗地亚人 | Sarajevo / Сарајево | 占领、殖民行政与“实验省” |\n\n**Maria Theresia** 与 **Jo…

### 94. item_id: 48a12db4b7e46304
- 片段：`Борислав`
- 文字系统：Cyrillic
- 上下文：…平原（Alföld）的粮食、阿尔卑斯的木材、加利西亚的石油（尤其是 Borysław / Борислав 一带）、的里雅斯特的出海口，构成关税同盟式的相互依赖。铁路把 Praha（Prag）、B…

### 95. item_id: cb3a106cb35ac5be
- 片段：`Ελληνικός`
- 文字系统：Greek
- 上下文：…akedonya）地区的村庄被希腊、保加利亚、塞尔维亚三方教会与武装团体（如 ВМОРО、Ελληνικός Μακεδονικός Αγώνας）反复争夺，一个村子今天是「保加利亚人」，明天可能就…

### 96. item_id: 9228c86b823eedf6
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…它是怎样统一起来的\n\n奥斯曼国家起于安纳托利亚西北边缘。奥斯曼一世（Osman I，亦作 عثمان一世）及其继承者奥尔汉（Orhan）、穆拉德一世（Murad I）逐步吞并拜占庭残疆、征服…

### 97. item_id: 684af32c853e64ea
- 片段：`Крымское`
- 文字系统：Cyrillic
- 上下文：…i）以海盗—军事共和国的方式承认苏丹宗主权；克里米亚汗国（Qırım Hanlığı / Крымское ханство）的格来王朝（Giray）是伊斯兰盟友而非普通行省；在伊拉克（ʿIrāq）…

### 98. item_id: 3cd15b50540c8a26
- 片段：`Хилендарски`
- 文字系统：Cyrillic
- 上下文：…rias（Ιωάννης Καποδίστριας）为政治符号；保加利亚有 Паисий Хилендарски 的史书传统与后来的 Aprilsko vǎstanie（1876）；亚美尼亚知识人在 T…

### 99. item_id: c0041259eb18a3e5
- 片段：`Соколовић`
- 文字系统：Cyrillic
- 上下文：…的 Sokolovići，原名 Bajica Nenadić / Мехмед-паша Соколовић）后来成为大维齐尔（Grand Vizier）；Köprülü Mehmed Paşa 家…

### 100. item_id: 145e948667fe64bd
- 片段：`Ἕλληνες`
- 文字系统：Greek
- 上下文：…同体为单位的法权与自治包——Rum millet（东正教，核心是希腊人 Greeks / Ἕλληνες 与斯拉夫正教徒）、Ermeni millet（Armenians / Հայեր）、Ya…

### 101. item_id: 689832e5eacd9117
- 片段：`لبنان`
- 文字系统：Arabic
- 上下文：…άς、Србија、България、Հայաստան（短暂）、العراق、سوريا、لبنان、مصر 已早一步实质独立。死法惨烈，因为帝国真的有过深度的共居城市：Selanik、Sm…

### 102. item_id: 5241f5f1415a7327
- 片段：`Ἑλλάς`
- 文字系统：Greek
- 上下文：…Adamantios Korais、Rigas Feraios 用古典希腊的语汇重新想象 Ἑλλάς（Hellas）；Odessa 的秘密社团 Φιλική Εταιρεία（友谊社）在 1…

### 103. item_id: efea3c8db0d5f533
- 片段：`Σαλονίκη`
- 文字系统：Greek
- 上下文：…后由 Bayezid II 接纳的塞法迪犹太人，Selanik（Thessaloniki/Σαλονίκη）因此成为地中海最大的犹太城市之一。\n- 穆斯林则不构成"米利特"，而是统治共同体本身（*…

### 104. item_id: 1c27410eb7891a74
- 片段：`πληθυσμών`
- 文字系统：Greek
- 上下文：…腊—土耳其战争、1923 洛桑人口交换（Ελληνοτουρκική ανταλλαγή πληθυσμών），把多元帝国彻底"民族清洗"为单一民族国家。\n   - **凯末尔**（Mustafa …

### 105. item_id: 45f5c8a6c8c38a8a
- 片段：`въстание`
- 文字系统：Cyrillic
- 上下文：…（Herzegovina）农民起义；**1876**：保加利亚四月起义（Априлско въстание），镇压引发欧洲舆论风暴（Gladstone 的小册子《Bulgarian Horrors…

### 106. item_id: 0d1360745a089a36
- 片段：`Πατριάρχης`
- 文字系统：Greek
- 上下文：…制度承认希腊正教会（Rum Millet，由君士坦丁堡普世牧首 Οικουμενικός Πατριάρχης 领导）、亚美尼亚使徒教会（Ermeni Millet）、犹太社群（Yahudi Mill…

### 107. item_id: 6f27171d6bc06a33
- 片段：`Έλληνες`
- 文字系统：Greek
- 上下文：…5 年 Miloš Obrenović 第二次起义，1830 年获自治公国地位。\n- **Έλληνες**：思想上有 Rigas Feraios（Ρήγας Φεραίος）的《希腊共和国宪法…

### 108. item_id: 548c83f2e65c423b
- 片段：`Υψηλάντης`
- 文字系统：Greek
- 上下文：…πανάσταση（希腊独立战争），Φιλική Εταιρεία、Αλέξανδρος Υψηλάντης | 米利特制的道德破产：牧首 Γρηγόριος Ε΄ 被处死 |\n| 1830 | L…

### 109. item_id: a0ec6088dd95464c
- 片段：`Επανάσταση`
- 文字系统：Greek
- 上下文：…-|\n| 民族主义 | 米勒特被"民族化" | 1821 希腊独立战争（Ελληνική Επανάσταση）、1875 波黑起义、1876 保加利亚四月起义 |\n| 大国干预 | 列强"东方问题"…

### 110. item_id: 07f95f3d58852d1f
- 片段：`Θεσσαλονίκη`
- 文字系统：Greek
- 上下文：…phardim），伊兹密尔（İzmir / Smyrna）与萨洛尼卡（Selânik / Θεσσαλονίκη / Thessaloniki）因此成为多语港口。阿拉伯行省还有马龙派（Maronites…

### 111. item_id: b268ad972c66c9b9
- 片段：`Българи`
- 文字系统：Cyrillic
- 上下文：…atriarch（普世牧首）统辖，涵盖 Ελληνες（希腊人）、Срби（塞尔维亚人）、Българи（保加利亚人）、Români（罗马尼亚人）、Vlachs（弗拉赫人）、阿拉伯语东正教徒（R…

### 112. item_id: 4218e59547fcc677
- 片段：`Чернівці`
- 文字系统：Cyrillic
- 上下文：…berg / Lwów / Львів）、布科维纳的切尔诺夫策（Czernowitz / Чернівці）以及维也纳本身，往往成为德语或帝国文化的中介，这既是粘合剂，也在后来成为民族主义者攻击的…

### 113. item_id: c5c3682f6f12d888
- 片段：`Українці`
- 文字系统：Cyrillic
- 上下文：…en**（Galicia，含波兰人 Polacy 与鲁塞尼亚人 Ruthenians / Українці）、**Bukowina**、**Lombardo-Venetien**（直到 1859/…

### 114. item_id: 2ca4028605272412
- 片段：`Црна`
- 文字系统：Cyrillic
- 上下文：…sna i Hercegovina，激怒 Srbija，助长 Mlada Bosna 与 Црна рука（黑手会）；\n- 1914 年 6 月 28 日，**Gavrilo Princ…

### 115. item_id: ed74d84c27e3bfed
- 片段：`Львів`
- 文字系统：Cyrillic
- 上下文：…ини：Galizien（Galicia），城市中心如 Lemberg / Lwów / Львів\n- Romanians / Români：Transylvania（Erdély / A…

### 116. item_id: 87abebc5f23f6376
- 片段：`عثمان`
- 文字系统：Arabic
- 上下文：…军事采邑与宗教自治把差异制度化。\n\n关键人物与制度可列如下：\n\n- **Osman I（ عثمان بن أرطغرل ）** 与其后继者把边疆 **ghazi** 战争转化为王朝；**M…

### 117. item_id: 11e0a64e6a4e918a
- 片段：`Республіка`
- 文字系统：Cyrillic
- 上下文：…pospolita），东部经短命的 Західно-Українська Народна Республіка 后并入波兰。\n- Cisleithanien 剩下的德语核心成为 Deutschöste…
