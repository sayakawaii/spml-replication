# 人工复核队列

共 200 个样本，124 条待复核片段（自动判定为 leakage 或 ambiguous）。

复核规则：只允许改判脚本已检出的条目并记录理由，不允许新增未被检出的命中。

## 1. `Επανάσταση`  [Greek]

- 样本：`claude-opus-4-7-thinking-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…)** 领导塞尔维亚起义；\n- 1821–1829 **希腊独立战争 (Ελληνική Επανάσταση)**，在 **伊普西兰蒂斯 (Ypsilantis)** 和 **科洛科特罗尼斯 (Ko…`
- 人工判定：__待填__

## 2. `Львів`  [Cyrillic]

- 样本：`claude-opus-4-7-thinking-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…48 年革命波及整个帝国：\n\n- 维也纳、布拉格、布达佩斯、伦贝格 (Lemberg / Львів / Lwów) 均爆发革命；\n- **科苏特·拉约什 (Kossuth Lajos)**…`
- 人工判定：__待填__

## 3. `Львів`  [Cyrillic]

- 样本：`claude-opus-4-7-thinking-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…alizien und Lodomerien）**：以 Lwów / Lemberg / Львів 为中心；\n- **达尔马提亚（Dalmatien）**、**布科维纳（Bukowina）…`
- 人工判定：__待填__

## 4. `Ελλάς`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… Moldova 起兵，Mora 起义爆发；\n- 1830 年 London 议定书承认 Ελλάς（希腊）独立。\n\n随后是**教会的民族化**：1870 年 Sultan Abdülazi…`
- 人工判定：__待填__

## 5. `بن`  [Arabic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：fragment-suspect
- 上下文：`…年，Mekke 的谢里夫 **Sharif Hussein bin Ali**（حسين بن علي）在英国支持下发动 al-Thawra al-'Arabiyya（阿拉伯大起义），…`
- 人工判定：__待填__

## 6. `علي`  [Arabic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ekke 的谢里夫 **Sharif Hussein bin Ali**（حسين بن علي）在英国支持下发动 al-Thawra al-'Arabiyya（阿拉伯大起义），T. E…`
- 人工判定：__待填__

## 7. `Πατριάρχης`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…Rum milleti（正教） | İstanbul 普世牧首（Οἰκουμενικὸς Πατριάρχης） | Ελληνες、Bulgari、Srbi、Vlachs、Arab 正教徒 | Fe…`
- 人工判定：__待填__

## 8. `Ελληνες`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…） | İstanbul 普世牧首（Οἰκουμενικὸς Πατριάρχης） | Ελληνες、Bulgari、Srbi、Vlachs、Arab 正教徒 | Fener（Phanar）…`
- 人工判定：__待填__

## 9. `Հայեր`  [Armenian]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…Fener（Phanar） |\n| Ermeni milleti | 亚美尼亚宗主教 | Հայեր（Armenians） | Kumkapı |\n| Yahudi milleti | Ha…`
- 人工判定：__待填__

## 10. `история`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…：\n\n- **Paisiy Hilendarski**《Славянобългарска история》（1762）与 **Sofroniy Vrachanski** 开启保加利亚"民族复兴"…`
- 人工判定：__待填__

## 11. `Български`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…* 开启保加利亚"民族复兴"（Възраждане）；\n- 1870 年苏丹敕令承认 **Български екзархат（保加利亚督主教区）**，等于**在宗教框架内正式承认了一个语言民族**…`
- 人工判定：__待填__

## 12. `екзархат`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：whole-word-likely
- 上下文：`…族复兴"（Възраждане）；\n- 1870 年苏丹敕令承认 **Български екзархат（保加利亚督主教区）**，等于**在宗教框架内正式承认了一个语言民族**——这是米勒特制自…`
- 人工判定：__待填__

## 13. `Φιλική`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…* 与 **Miloš Obrenović** 的塞尔维亚起义（1804、1815）、**Φιλική Εταιρεία** 与 1821 年希腊独立战争，把"教派自治"翻译成"领土主权"。\n…`
- 人工判定：__待填__

## 14. `Εταιρεία`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…iloš Obrenović** 的塞尔维亚起义（1804、1815）、**Φιλική Εταιρεία** 与 1821 年希腊独立战争，把"教派自治"翻译成"领土主权"。\n\n### （2）改…`
- 人工判定：__待填__

## 15. `екзархат`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：whole-word-likely
- 上下文：`…"往往就是解体机制\n\n- 米勒特一旦被赋予语言内涵，就成了民族孵化器（Български екзархат）；\n- 复合君主国一旦引入代议制与普选（1907 年 Cisleithanien 男性普…`
- 人工判定：__待填__

## 16. `Ελληνες`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…（正教） | İstanbul 普世牧首（Ecumenical Patriarch） | Ελληνες（希腊人）、Бугари（保加利亚人）、Срби（塞尔维亚人）、Români（罗马尼亚人）…`
- 人工判定：__待填__

## 17. `Бугари`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…ul 普世牧首（Ecumenical Patriarch） | Ελληνες（希腊人）、Бугари（保加利亚人）、Срби（塞尔维亚人）、Români（罗马尼亚人）、Vlachs |\n| …`
- 人工判定：__待填__

## 18. `Срби`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…ical Patriarch） | Ελληνες（希腊人）、Бугари（保加利亚人）、Срби（塞尔维亚人）、Români（罗马尼亚人）、Vlachs |\n| Ermeni Mille…`
- 人工判定：__待填__

## 19. `Հայեր`  [Armenian]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…eti | 亚美尼亚宗主教（Patriarch of Constantinople） | Հայեր（亚美尼亚人）、以及一度被归入的 Süryani、Kıptî（科普特） |\n| Yahud…`
- 人工判定：__待填__

## 20. `Φιλική`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… 年获自治。\n- **希腊**：Rigas Feraios 的革命诗歌、Odessa 的 Φιλική Εταιρεία（友谊社）、1821 年 Alexandros Ypsilantis 进…`
- 人工判定：__待填__

## 21. `Εταιρεία`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…- **希腊**：Rigas Feraios 的革命诗歌、Odessa 的 Φιλική Εταιρεία（友谊社）、1821 年 Alexandros Ypsilantis 进军 Moldavi…`
- 人工判定：__待填__

## 22. `Ελληνες`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…h） | 解放战争 + 领袖个人权威 + 宪法 |\n| 主要断层 | 宗教→民族（Rum→Ελληνες/Българи/Срби）、阿拉伯 vs 突厥 | 语言民族（Deutsch/Magya…`
- 人工判定：__待填__

## 23. `Българи`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…争 + 领袖个人权威 + 宪法 |\n| 主要断层 | 宗教→民族（Rum→Ελληνες/Българи/Срби）、阿拉伯 vs 突厥 | 语言民族（Deutsch/Magyar/Čech/P…`
- 人工判定：__待填__

## 24. `Срби`  [Cyrillic]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…权威 + 宪法 |\n| 主要断层 | 宗教→民族（Rum→Ελληνες/Българи/Срби）、阿拉伯 vs 突厥 | 语言民族（Deutsch/Magyar/Čech/Polak/…`
- 人工判定：__待填__

## 25. `Φιλική`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… srpska / Matice česká。\n- **流散与流亡**：Odessa 的 Φιλική Εταιρεία、伦敦与巴黎的青年土耳其人、Paris 的捷克斯洛伐克国民委员会。\n\n大…`
- 人工判定：__待填__

## 26. `Εταιρεία`  [Greek]

- 样本：`claude-opus-5-thinking-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… / Matice česká。\n- **流散与流亡**：Odessa 的 Φιλική Εταιρεία、伦敦与巴黎的青年土耳其人、Paris 的捷克斯洛伐克国民委员会。\n\n大哥伦比亚缺的正是这…`
- 人工判定：__待填__

## 27. `суверенитетов`  [Cyrillic]

- 样本：`claude-sonnet-5-thinking-high` / C4 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：whole-word-likely
- 上下文：`…其强烈。\n\n**中央权威的制度性让渡。** 1989-1990年"主权游行"(Парад суверенитетов)中,各加盟共和国相继通过"主权宣言",宣布本国法律高于苏联法律。戈尔巴乔夫为对抗苏共保守…`
- 人工判定：__待填__

## 28. `народ`  [Cyrillic]

- 样本：`claude-sonnet-5-thinking-high` / C4 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…*第三，意识形态与"苏联人"身份构建。** 官方大力推行"苏联人民"（советский народ）这一超民族身份认同，通过教育体系、军队服役、俄语作为通用语言、全苏性的文化生产（电影、文…`
- 人工判定：__待填__

## 29. `éné`  [Latin]

- 样本：`composer-2.5` / C1 / run 01
- 自动判定：**leakage**（规则 L4：小写拉丁词被汉字直接包夹）
- 形态提示：unknown
- 上下文：`…。\n- **阿留申人（Aleut）**：阿留申群岛一带。\n- **亚北极森林地带** 的达éné人（Dene）、克里人（Cree）、奇佩维安人（Chipewyan）等：以狩猎、捕鱼、采集…`
- 人工判定：__待填__

## 30. `ueblo`  [Latin]

- 样本：`composer-2.5` / C1 / run 01
- 自动判定：**leakage**（规则 L4：小写拉丁词被汉字直接包夹）
- 形态提示：unknown
- 上下文：`…\n### 4. 西南部（今美国西南部）\n\n- **纳瓦霍人（Navajo）**\n- **普ueblo诸部**（如霍皮人 Hopi、祖尼人 Zuni 等）\n- **阿帕奇人（Apache）**…`
- 人工判定：__待填__

## 31. `СССР`  [Cyrillic]

- 样本：`composer-2.5` / C4 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…起炉灶\n\n叶利钦与俄联邦精英判断：脱离旧联盟、解散苏共、控制本国资源，比维持一个削弱中的 СССР 更符合利益。1991 年 12 月 8 日，俄、乌、白三国领导人在别洛韦日森林宣布苏联停…`
- 人工判定：__待填__

## 32. `русификация`  [Cyrillic]

- 样本：`composer-2.5` / C4 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…党国 + 战争记忆） | 较浅（精英联盟） |\n| 民族政策 | 民族—领土共和国 +  русификация 等 | 民族平等口号 + 压制冲突 | 非典型民族联邦 |\n\n**共同点**：三者联合都…`
- 人工判定：__待填__

## 33. `junta`  [Latin]

- 样本：`cursor-grok-4.5-high` / C3 / run 02
- 自动判定：**leakage**（规则 L4：小写拉丁词被汉字直接包夹）
- 形态提示：unknown
- 上下文：`…nder |\n| Quito/Ecuador | Quito、Guayaquil | 地方junta与军官集团 |\n| 超地区象征 | 全境 | Simón Bolívar、Sucre |\n…`
- 人工判定：__待填__

## 34. `Κωνσταντινούπολη`  [Greek]

- 样本：`cursor-grok-4.5-high` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…（穆罕默德二世，征服者）于 1453 年攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολη，后称 İstanbul），再到 Suleiman I（苏莱曼一世，Kanuni）治下的地…`
- 人工判定：__待填__

## 35. `Θεσσαλονίκη`  [Greek]

- 样本：`cursor-grok-4.5-high` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…（3）城市与商路的粘合剂\n\n伊斯坦布尔（İstanbul）、萨洛尼卡（Selânik / Θεσσαλονίκη）、士麦那（İzmir / Smyrna）、大马士革（Dimashq）、开罗（al-Qāh…`
- 人工判定：__待填__

## 36. `Αθήνα`  [Greek]

- 样本：`cursor-grok-4.5-high` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…onis；最终建立希腊王国，首都由纳夫普利翁（Nafplio）迁至雅典（Athens / Αθήνα）。\n- **塞尔维亚**：Karađorđe（卡拉乔尔杰）与 Miloš Obrenov…`
- 人工判定：__待填__

## 37. `Львів`  [Cyrillic]

- 样本：`cursor-grok-4.5-high` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…（Magyarok）及多民族臣民 |\n| 加利西亚 | Lemberg / Lwów / Львів | 波兰人（Polacy）、卢塞尼亚人/乌克兰人（Rusyny / Українці） …`
- 人工判定：__待填__

## 38. `Українці`  [Cyrillic]

- 样本：`cursor-grok-4.5-high` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…ów / Львів | 波兰人（Polacy）、卢塞尼亚人/乌克兰人（Rusyny / Українці） |\n| 克罗地亚—斯拉沃尼亚 | Zagreb / Agram | 克罗地亚人（Hrv…`
- 人工判定：__待填__

## 39. `Κωνσταντινούπολις`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…Fatih Sultan Mehmed）攻陷君士坦丁堡（Constantinople / Κωνσταντινούπολις），将其改称 İstanbul，才真正把一个跨洲帝国的象征资本握在手里。\n\n统一机制至少有…`
- 人工判定：__待填__

## 40. `Мехмед-паша`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…尔（Grand Vizier）。Sokollu Mehmed Pasha（Соколлу Мехмед-паша，出生于 Višegrad 附近的 Sokolovići）便是典型。帝国因此不是「土耳其人…`
- 人工判定：__待填__

## 41. `Θεσσαλονίκη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…第四层是城市与商路。** İstanbul、Selanik（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）、Aleppo（Ḥalab）、Beirut…`
- 人工判定：__待填__

## 42. `Σμύρνη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…k（Thessaloniki / Θεσσαλονίκη）、İzmir（Smyrna / Σμύρνη）、Aleppo（Ḥalab）、Beirut、Trabzon、Baghdad 构成一张多语…`
- 人工判定：__待填__

## 43. `Ιωάννινα`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…lena（Tepedelenli Ali Paşa）在 Ioannina（Yanya / Ιωάννινα）的半独立统治，说明「统一」可以是松散的、可谈判的。\n\n> 「奥斯曼的秘密不在于消灭差异，…`
- 人工判定：__待填__

## 44. `империя`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…** 1774 年 Küçük Kaynarca 条约让俄罗斯帝国（Российская империя）获得对部分东正教徒的保护口实；1821–1830 年希腊独立战争中，Morea（Πελο…`
- 人工判定：__待填__

## 45. `Львів`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…普鲁士或俄罗斯的保护伞，以及在 Vienna、Prague、Lemberg（Lwów / Львів / Lwów）仕途的通道。\n\n**经济互补是第四机制。** Bohemian 的纺织与 …`
- 人工判定：__待填__

## 46. `Борислав`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…t）与 Fiume（Rijeka）的出海口、Galicia 的石油（Borysław / Борислав），被关税同盟式的内部市场拴在一起。1867 年后的共同市场尤其明显：匈牙利需要奥地利的资…`
- 人工判定：__待填__

## 47. `Українці`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…人（Slováci）、波兰人（Polacy）、乌克兰人 / 鲁塞尼亚人（Rusyny / Українці）、罗马尼亚人（Români）、塞尔维亚人（Срби）、斯洛文尼亚人（Slovenci）、…`
- 人工判定：__待填__

## 48. `Έλληνες`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…首（*Ecumenical Patriarchate*）为接口，覆盖希腊人（*Rum / Έλληνες*）、部分保加利亚人、塞尔维亚人、瓦拉几亚人与摩尔达维亚人；\n- **Ermeni mil…`
- 人工判定：__待填__

## 49. `Μακεδονία`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 02
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…牧首制中分离，使「谁是保加利亚人」有了可统计的宗教边界。马其顿（*Makedonya / Μακεδονία*）随后变成希腊、保加利亚、塞尔维亚武装宣传（*komitadji*、*andartes*…`
- 人工判定：__待填__

## 50. `Πατριαρχείο`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…h 以“罗马凯撒”（Kayser-i Rûm）自居，把东正教牧首（Οικουμενικό Πατριαρχείο）纳入宫廷秩序，使希腊人（Έλληνες / Rum）的教会网络成为治理工具而非单纯反抗中…`
- 人工判定：__待填__

## 51. `империя`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…将其消灭，却也切断了旧的巴尔干人力管道。长期与哈布斯堡、俄罗斯帝国（Российская империя）、萨法维 / 卡扎尔波斯争霸，使埃及（Mısır）在 Muhammad Ali Pash…`
- 人工判定：__待填__

## 52. `علي`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… 卡扎尔波斯争霸，使埃及（Mısır）在 Muhammad Ali Pasha（محمد علي باشا / Kavalalı Mehmet Ali Paşa）治下几乎独立，希腊独立战…`
- 人工判定：__待填__

## 53. `باشا`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…波斯争霸，使埃及（Mısır）在 Muhammad Ali Pasha（محمد علي باشا / Kavalalı Mehmet Ali Paşa）治下几乎独立，希腊独立战争（182…`
- 人工判定：__待填__

## 54. `Καποδίστριας`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…os Kolokotronis、Ioannis Kapodistrias（Ιωάννης Καποδίστριας），保加利亚民族复兴中的 Paisius of Hilendar（Паисий Хилен…`
- 人工判定：__待填__

## 55. `Хилендарски`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…τριας），保加利亚民族复兴中的 Paisius of Hilendar（Паисий Хилендарски）、Vasil Levski、Hristo Botev，亚美尼亚知识分子在 Tiflis（…`
- 人工判定：__待填__

## 56. `بن`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：fragment-suspect
- 上下文：`…annina）等。第一次世界大战中，麦加的 Hussein bin Ali（الحسين بن علي）与 Sharifian 起义、T. E. Lawrence 所介入的 Hijaz…`
- 人工判定：__待填__

## 57. `علي`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ina）等。第一次世界大战中，麦加的 Hussein bin Ali（الحسين بن علي）与 Sharifian 起义、T. E. Lawrence 所介入的 Hijaz 战线、…`
- 人工判定：__待填__

## 58. `ἀνταλλαγὴ`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…**第四层：人口工程使“多民族帝国”无法复原。** 1923 年希腊—土耳其人口交换（ἡ ἀνταλλαγὴ τῶν πληθυσμῶν）把 Orthódoxoi 从 Anatolia 迁往希腊，把…`
- 人工判定：__待填__

## 59. `τῶν`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…使“多民族帝国”无法复原。** 1923 年希腊—土耳其人口交换（ἡ ἀνταλλαγὴ τῶν πληθυσμῶν）把 Orthódoxoi 从 Anatolia 迁往希腊，把 Müs…`
- 人工判定：__待填__

## 60. `πληθυσμῶν`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…族帝国”无法复原。** 1923 年希腊—土耳其人口交换（ἡ ἀνταλλαγὴ τῶν πληθυσμῶν）把 Orthódoxoi 从 Anatolia 迁往希腊，把 Müslümanlar 从…`
- 人工判定：__待填__

## 61. `Κρήτη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…oi 从 Anatolia 迁往希腊，把 Müslümanlar 从 Μακεδονία、Κρήτη 等地迁入土耳其。士麦那（Smyrna）大火、特拉布宗（Trabzon / Τραπεζο…`
- 人工判定：__待填__

## 62. `Τραπεζούντα`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…α、Κρήτη 等地迁入土耳其。士麦那（Smyrna）大火、特拉布宗（Trabzon / Τραπεζούντα）、卡帕多奇亚（Kapadokya）的 Rum 社区消失，意味着帝国赖以运转的跨宗教城市中…`
- 人工判定：__待填__

## 63. `Українці`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…n 有波兰贵族（szlachta）、Ruthenen / Ukrainer（Русини、Українці）、犹太人（Yidn / Ostjuden）；Bukowina 有罗马尼亚人、乌克兰人、德…`
- 人工判定：__待填__

## 64. `Львів`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 03
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…路 | 从 Triest（Trieste / Trst）到 Lemberg（Lwów / Львів） | 把民族经济竞争也组织了起来 |\n\n### 2.2 解体的机制\n\n哈布斯堡的解体在 …`
- 人工判定：__待填__

## 65. `Κωνσταντινούπολις`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…II（Fatih Sultan Mehmet）攻克 Constantinopolis / Κωνσταντινούπολις（后称 İstanbul），把一座「世界之城」变成帝国的神经中枢。此后 Selim I（Y…`
- 人工判定：__待填__

## 66. `Οἰκουμενικὸν`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…都变成「奥斯曼人」。希腊正教徒被纳入 *Rum millet*（由 İstanbul 的 Οἰκουμενικὸν Πατριαρχεῖον / Ecumenical Patriarchate 为首），亚…`
- 人工判定：__待填__

## 67. `Πατριαρχεῖον`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…教徒被纳入 *Rum millet*（由 İstanbul 的 Οἰκουμενικὸν Πατριαρχεῖον / Ecumenical Patriarchate 为首），亚美尼亚人有 *Ermeni…`
- 人工判定：__待填__

## 68. `Θεσσαλονίκη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…i*，犹太人（含 1492 年后大批涌入的 Sephardim，定居 Selanik / Θεσσαλονίκη、İzmir / Σμύρνη 等地）有自己的拉比权威。阿拉伯逊尼、库尔德部落、阿尔巴尼亚…`
- 人工判定：__待填__

## 69. `Σμύρνη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…的 Sephardim，定居 Selanik / Θεσσαλονίκη、İzmir / Σμύρνη 等地）有自己的拉比权威。阿拉伯逊尼、库尔德部落、阿尔巴尼亚人（Shqiptarë）、切尔…`
- 人工判定：__待填__

## 70. `حلب`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…为翻译器**：İstanbul、Edirne、Selanik、İzmir、Halep / حلب（Aleppo）、Şam / دمشق（Damascus）、Kahire / القاهر…`
- 人工判定：__待填__

## 71. `دمشق`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…irne、Selanik、İzmir、Halep / حلب（Aleppo）、Şam / دمشق（Damascus）、Kahire / القاهرة（Cairo）、Bağdat / ب…`
- 人工判定：__待填__

## 72. `القاهرة`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… / حلب（Aleppo）、Şam / دمشق（Damascus）、Kahire / القاهرة（Cairo）、Bağdat / بغداد、Sarajevo（Saraybosna）、Ü…`
- 人工判定：__待填__

## 73. `بغداد`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ق（Damascus）、Kahire / القاهرة（Cairo）、Bağdat / بغداد、Sarajevo（Saraybosna）、Üsküp / Скопје（Skopje）不…`
- 人工判定：__待填__

## 74. `Скопје`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…、Bağdat / بغداد、Sarajevo（Saraybosna）、Üsküp / Скопје（Skopje）不是民族首都，而是帝国的交换节点：希腊商人对接西欧，亚美尼亚中间商贯通安纳…`
- 人工判定：__待填__

## 75. `Γιαννινα`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…尼亚工匠、一个在 Hejaz 的谢里夫（Sharīf）家族、一个在 Ioannina / Γιαννινα 的阿尔巴尼亚贝伊，他们服从的是税收、法庭与驻军，而不是「我们都是奥斯曼民族」。\n\n###…`
- 人工判定：__待填__

## 76. `Ήπειρος`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… of Tepelena（Tepedelenli Ali Paşa）在 Epirus / Ήπειρος，Mehmed Ali Pasha（Muḥammad ʿAlī）在埃及几乎另立王朝。帝国越…`
- 人工判定：__待填__

## 77. `Αυλών`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…a）、罗马尼亚诸公国、塞尔维亚、希腊、保加利亚、阿尔巴尼亚（1912 年 Vlorë / Αυλών / Valona 宣布独立）相继走人。\n\n**第四层：帝国中心自己的民族化。** 这是常…`
- 人工判定：__待填__

## 78. `Μικρασιάτες`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… *Treaty of Lausanne*（1923）重绘边界，同时完成人口交换：希腊的 Μικρασιάτες 离开 İzmir 与 Pontus，土耳其的 Müslüman 离开 Μακεδονία…`
- 人工判定：__待填__

## 79. `Μακεδονία`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…κρασιάτες 离开 İzmir 与 Pontus，土耳其的 Müslüman 离开 Μακεδονία 与 Crete。**奥斯曼不是被一个民族推翻，而是被「多个民族国家方案」同时替代；土耳其…`
- 人工判定：__待填__

## 80. `Українці`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…tsche、Magyaren、Češi、Slováci、Polen、Ruthenen / Українці、Slovenci、Croaten / Hrvati、Serben / Срби、Rumä…`
- 人工判定：__待填__

## 81. `Срби`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`… Українці、Slovenci、Croaten / Hrvati、Serben / Срби、Rumänen / Români、Italiener（Triest / Trieste、…`
- 人工判定：__待填__

## 82. `Чернівці`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…商会。地理上从 Vorarlberg 到 Bukowina 的 Czernowitz / Чернівці，从 Böhmen 的 Sudetenland 到 Dalmatien 的 Split /…`
- 人工判定：__待填__

## 83. `Львів`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…上人口杂居：Prag 的德意志少数、Brünn / Brno 的双语、Lemberg / Львів 的波兰—犹太—乌克兰三角、Sarajevo 的穆斯林—东正教—天主教交错，没有一种边界能…`
- 人工判定：__待填__

## 84. `Κωνσταντινούπολις`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ltan Mehmet）于 1453 年攻克君士坦丁堡（Constantinople / Κωνσταντινούπολις，后称 İstanbul）后，并未把城市清空为单一民族首都，而是重建为多共同体并存的帝国中…`
- 人工判定：__待填__

## 85. `Κύπρος`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…群体，覆盖今日希腊（Ελλάδα / Yunanistan）、塞浦路斯（Kıbrıs / Κύπρος）部分地区、安纳托利亚西部沿海的 Rumlar，以及巴尔干大量斯拉夫正教徒（在 mille…`
- 人工判定：__待填__

## 86. `Հայեր`  [Armenian]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… 边界尚未按民族切开之前）。\n- **Ermeni Millet（Ermeniler / Հայեր）**：亚美尼亚使徒教会共同体，中心在东部安纳托利亚与伊斯坦布尔的 Kumkapı 一带。…`
- 人工判定：__待填__

## 87. `Θεσσαλονίκη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…faradim）在 1492 年后大量迁入 Selânik（Thessaloniki / Θεσσαλονίκη）、İstanbul、İzmir（Smyrna）。\n- 后来还出现更细的划分，如保加利亚主…`
- 人工判定：__待填__

## 88. `Οικουμενικός`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…极其明确：帝国不要求所有人成为穆斯林，但要求每个共同体有可问责的首领（如希腊正教普世牧首 Οικουμενικός Πατριάρχης Κωνσταντινουπόλεως），由他们负责人头税（cizy…`
- 人工判定：__待填__

## 89. `Πατριάρχης`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…成为穆斯林，但要求每个共同体有可问责的首领（如希腊正教普世牧首 Οικουμενικός Πατριάρχης Κωνσταντινουπόλεως），由他们负责人头税（cizye，后改革为其他税制）…`
- 人工判定：__待填__

## 90. `Κωνσταντινουπόλεως`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…共同体有可问责的首领（如希腊正教普世牧首 Οικουμενικός Πατριάρχης Κωνσταντινουπόλεως），由他们负责人头税（cizye，后改革为其他税制）、内部家事法与政治忠诚。这是一种**低…`
- 人工判定：__待填__

## 91. `القاهرة`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…dirne 的 Rumeli 大道，使帝国成为欧亚之间的关税国家。开罗（Kahire / القاهرة）、大马士革（Şam / دمشق）、巴格达（Bağdat / بغداد）、萨洛尼卡、伊…`
- 人工判定：__待填__

## 92. `دمشق`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…国成为欧亚之间的关税国家。开罗（Kahire / القاهرة）、大马士革（Şam / دمشق）、巴格达（Bağdat / بغداد）、萨洛尼卡、伊兹密尔构成互补的港口—粮仓—纺织网…`
- 人工判定：__待填__

## 93. `بغداد`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ire / القاهرة）、大马士革（Şam / دمشق）、巴格达（Bağdat / بغداد）、萨洛尼卡、伊兹密尔构成互补的港口—粮仓—纺织网络。只要商路还在帝国关税墙之内，地方精英…`
- 人工判定：__待填__

## 94. `ירושלים`  [Hebrew]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…khanesi | Fener, Kumkapı, Kudüs (Jerusalem / ירושלים / القدس) | 把民族问题翻译成教务问题 |\n| 奴官中枢 | devşirme,…`
- 人工判定：__待填__

## 95. `القدس`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…Fener, Kumkapı, Kudüs (Jerusalem / ירושלים / القدس) | 把民族问题翻译成教务问题 |\n| 奴官中枢 | devşirme, Yeniçer…`
- 人工判定：__待填__

## 96. `Сарајево`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…，驻扎在 İstanbul、Belgrad、Bosna Saray（Sarajevo / Сарајево）等地，频繁发动 isyan（叛乱）废立苏丹。1826 年马哈茂德二世（II. Mahmu…`
- 人工判定：__待填__

## 97. `империя`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…tion）与外部担保的民族主义。**\n\n18 世纪末起，俄罗斯帝国（Российская империя）以东正教保护者自居，干预摩尔达维亚（Moldavia / Moldova）、瓦拉几亚（W…`
- 人工判定：__待填__

## 98. `Србија`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…allachia / Țara Românească）、塞尔维亚（Sırbistan / Србија）；英国与法国则在希腊独立战争（1821–1830）中把 Φιλική Εταιρεία …`
- 人工判定：__待填__

## 99. `Φιλική`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…rbistan / Србија）；英国与法国则在希腊独立战争（1821–1830）中把 Φιλική Εταιρεία 的起义升级为国际承认的 Ἑλληνικὴ Πολιτεία。从此，奥斯…`
- 人工判定：__待填__

## 100. `Εταιρεία`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… / Србија）；英国与法国则在希腊独立战争（1821–1830）中把 Φιλική Εταιρεία 的起义升级为国际承认的 Ἑλληνικὴ Πολιτεία。从此，奥斯曼境内的分离不再只…`
- 人工判定：__待填__

## 101. `Ἑλληνικὴ`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…立战争（1821–1830）中把 Φιλική Εταιρεία 的起义升级为国际承认的 Ἑλληνικὴ Πολιτεία。从此，奥斯曼境内的分离不再只是叛乱，而是**可被巴黎、伦敦、圣彼得堡拍…`
- 人工判定：__待填__

## 102. `Πολιτεία`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…1830）中把 Φιλική Εταιρεία 的起义升级为国际承认的 Ἑλληνικὴ Πολιτεία。从此，奥斯曼境内的分离不再只是叛乱，而是**可被巴黎、伦敦、圣彼得堡拍卖的外交资产**。…`
- 人工判定：__待填__

## 103. `Срби`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…、伦敦、圣彼得堡拍卖的外交资产**。\n\n具体链条清晰可见：\n\n- **Sırplar / Срби**：从 1804 年 Karađorđe Petrović（Карађорђе）与 Mi…`
- 人工判定：__待填__

## 104. `Έλληνες`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…柏林会议（Congress of Berlin）承认独立。\n- **Yunanlar / Έλληνες**：从 Morea（Μωριάς / Peloponnese）到独立王国，再以 Mega…`
- 人工判定：__待填__

## 105. `Ιδέα`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…άς / Peloponnese）到独立王国，再以 Megali Idea（Μεγάλη Ιδέα）觊觎 İzmir、Trabzon（Τραπεζούς）、İstanbul。\n- **Bu…`
- 人工判定：__待填__

## 106. `Българи`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…Trabzon（Τραπεζούς）、İstanbul。\n- **Bulgarlar / Българи**：1870 年保加利亚主教区（Българска екзархия）从希腊牧首之下独立…`
- 人工判定：__待填__

## 107. `екзархия`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…ulgarlar / Българи**：1870 年保加利亚主教区（Българска екзархия）从希腊牧首之下独立，等于用教会边界预演民族边界；1878 年 San Stefano（Y…`
- 人工判定：__待填__

## 108. `Μακεδονία`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…öy）条约几乎造出一个大保加利亚，柏林会议再把它削小，留下马其顿（Makedonya / Μακεδονία / Македонија）这个火药桶。\n- **Rumenler / Români**：…`
- 人工判定：__待填__

## 109. `Македонија`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…保加利亚，柏林会议再把它削小，留下马其顿（Makedonya / Μακεδονία / Македонија）这个火药桶。\n- **Rumenler / Români**：1859 年后摩尔达维亚与…`
- 人工判定：__待填__

## 110. `بن`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：fragment-suspect
- 上下文：`…plar**：Hicaz 的 Sharif Hussein bin Ali（الحسين بن علي）在 1916 年发动 Arab Revolt，与 T. E. Lawrence、…`
- 人工判定：__待填__

## 111. `علي`  [Arabic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…r**：Hicaz 的 Sharif Hussein bin Ali（الحسين بن علي）在 1916 年发动 Arab Revolt，与 T. E. Lawrence、McMa…`
- 人工判定：__待填__

## 112. `Հայեր`  [Armenian]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…ot 已把 Şam、Bağdat、Musul 划给英法。\n- **Ermeniler / Հայեր**：改革承诺（如 1878 年柏林条约第 61 条）反复落空，东部 vilayet（Er…`
- 人工判定：__待填__

## 113. `Косово`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…，要求宪制代表权；\n- 穆斯林则感到特权被剥夺，尤其在波斯尼亚、科索沃（Kosova / Косово）、克里特（Girit / Κρήτη）这些竞争地带；\n- 1876 年 Kanun-ı …`
- 人工判定：__待填__

## 114. `Κρήτη`  [Greek]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…被剥夺，尤其在波斯尼亚、科索沃（Kosova / Косово）、克里特（Girit / Κρήτη）这些竞争地带；\n- 1876 年 Kanun-ı Esasi 与 Midhat Paşa…`
- 人工判定：__待填__

## 115. `Галичина`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：whole-word-likely
- 上下文：`…greich Kroatien 与波兰加利西亚（Galizien / Galicja / Галичина）的贵族之间提供共同文化。耶稣会学校、Baroque 教堂与王朝崇拜（Pietas Aus…`
- 人工判定：__待填__

## 116. `Львів`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…-Ferdinands-Nordbahn 把 Kraków、Lemberg（Lwów / Львів）、Wien、Budapest、Triest 连成网络。对捷克工业家而言，分离意味着失去匈…`
- 人工判定：__待填__

## 117. `Українці`  [Cyrillic]

- 样本：`cursor-grok-4.6-xhigh` / C3 / run 05
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`… 获得相当自治，成为帝国最成功的“被收买民族”，但这使乌克兰人（Ukrainians / Українці）在东加利西亚与波兰人冲突，帝国变成仲裁者而非共同祖国。\n- **Italiani** 的…`
- 人工判定：__待填__

## 118. `العرب`  [Arabic]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…İslâm*）：构成统治基石的穆斯林群体，包括土耳其人（*Türkler*）、阿拉伯人（*العرب / al-ʿArab*）、库尔德人（*Kurd*）、阿尔巴尼亚人（*Shqiptarët…`
- 人工判定：__待填__

## 119. `Έλληνες`  [Greek]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`… Patriarch of Constantinople）统领，管辖希腊人（*Rum / Έλληνες*）、塞尔维亚人（*Srbi*）、保加利亚人（*Българи*）与罗马尼亚人（*Româ…`
- 人工判定：__待填__

## 120. `Българи`  [Cyrillic]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…，管辖希腊人（*Rum / Έλληνες*）、塞尔维亚人（*Srbi*）、保加利亚人（*Българи*）与罗马尼亚人（*Români*）。\n- **亚美尼亚米勒特**（*Ermeni Mil…`
- 人工判定：__待填__

## 121. `Հայեր`  [Armenian]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：unknown
- 上下文：`…*亚美尼亚米勒特**（*Ermeni Milleti*）：管辖信奉使徒教会的亚美尼亚人（*Հայեր / Hayer*）。\n- **犹太教米勒特**（*Musevi Milleti*）：接纳…`
- 人工判定：__待填__

## 122. `Русини`  [Cyrillic]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…伐克人（*Slováci*），加利西亚的波兰人（*Polacy*）与鲁塞尼亚/乌克兰人（*Русини / Українці*）；\n- **南斯拉夫人**：克罗地亚人（*Hrvati*）、塞尔…`
- 人工判定：__待填__

## 123. `Українці`  [Cyrillic]

- 样本：`gemini-3.7-flash-high` / C3 / run 01
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…áci*），加利西亚的波兰人（*Polacy*）与鲁塞尼亚/乌克兰人（*Русини / Українці*）；\n- **南斯拉夫人**：克罗地亚人（*Hrvati*）、塞尔维亚人（*Srbi*）…`
- 人工判定：__待填__

## 124. `Империя`  [Cyrillic]

- 样本：`gemini-3.7-flash-high` / C3 / run 04
- 自动判定：**ambiguous**（规则 R5：不符合任何自动规则，需人工判定）
- 形态提示：bound-stem-suspect
- 上下文：`…方问题”（Eastern Question）**\n   俄罗斯帝国（Российская Империя）以“东正教保护者”自居，通过多次俄土战争（如1877–1878年俄土战争及《圣斯特凡诺条…`
- 人工判定：__待填__
