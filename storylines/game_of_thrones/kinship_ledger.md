# 《权力的游戏》群雄图谱与亲族事实账本 (Kinship & Faction Ledger)

本文档记录维斯特洛大陆各大诸侯、远古先知与异鬼军团的人际结合、生死羁绊与元叙事超边事实，作为 `story_data.json` 中 `genealogy` 命名空间的人工审校底稿。人物 ID 与全局 `characters` 花名册严格对齐；分层刻度采用阵营分层体系（Band 0~4）。卡片坐标与 SVG 拓扑流线由 Python 离线编译器确定性计算。

## 一、阵营与权力圈层总表

| 层级 | 标签 | 核心代表人物 | 叙事职能与权力定位 |
| :--- | :--- | :--- | :--- |
| Band 0 | 远古先知与极北长夜 | 夜王、三眼乌鸦布兰 | 超验时空全知与永恒死寂天灾，构成全书最底层的文明生存危机。 |
| Band 1 | 临冬史塔克与长城守夜 | 艾德、凯特琳、琼恩·雪诺、罗柏、珊莎、艾莉亚、山姆威尔、席恩 | 坚守北境古风、荣誉正义与长城守望，经历分崩离析后的凛冬抗争与重光。 |
| Band 2 | 君临红堡与狮鹿王廷 | 泰温、瑟曦、詹姆、提利昂、乔佛里、波隆 | 掌控铁王座金融与军事命脉，权谋算计登峰造极，内讧弑亲走向自毁。 |
| Band 3 | 真龙遗脉与狭海远征 | 丹妮莉丝、乔拉·莫尔蒙、瓦里斯 | 厄索斯废墟崛起的三龙女王，碎镣救世弥赛亚，终陷焦土暴政深渊。 |
| Band 4 | 群雄列王与割据诸侯 | 劳勃、史坦尼斯、梅丽珊卓、小指头、玛格丽、布蕾妮、猎狗、拉姆斯、戴佛斯 | 参与五王之战角逐的七国诸侯与草莽枭雄，在野心与信仰拉扯中洗牌天下。 |

## 二、人物原型与命运墓志铭

| 人物 ID | 标准中文名 | 所属圈层 | 专属信物 | 核心金句 | 命运判定与墓志铭 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `night_king` | 夜王 | 远古先知与极北长夜 | 极寒冰晶投枪 | “（极寒无声死寂）” | 数千年前先民遭改造的终极杀器，驾驭死者冰龙撕碎长城，神木林被刺化作碎冰。 |
| `bran_stark` | 布兰·史塔克 | 远古先知与极北长夜 | 骨雕轮椅与乌鸦羽翎 | “我是三眼乌鸦。” | 坠塔残童化身超验全知信使，以身为饵诛灭夜王，终被推举为六国新君。 |
| `eddard_stark` | 艾德·史塔克 | 临冬史塔克与长城守夜 | 瓦雷利亚巨剑寒冰 | “凛冬将至。” | 恪守古典正义与荣誉的北境守护，贝勒圣堂受斩引爆七国大战。 |
| `catelyn_stark` | 凯特琳·史塔克 | 临冬史塔克与长城守夜 | 银鳟胸针与刺客短匕 | “以徒利与史塔克之名。” | 坚毅护子的家族主母，孪河城惨遭割喉，见证少狼主军线彻底覆灭。 |
| `jon_snow` | 琼恩·雪诺 | 临冬史塔克与长城守夜 | 瓦雷利亚半手剑龙爪 | “我的守望至此终结。” | 雷加与莱安娜之正统王嗣，复活统帅抗异御鬼，弑爱救世自我放逐塞外。 |
| `robb_stark` | 罗柏·史塔克 | 临冬史塔克与长城守夜 | 青铜符文北境王冠 | “北境永不遗忘！” | 首位新北境之王，百战百胜却因背弃婚约在血色婚礼中惨遭背刺陨命。 |
| `sansa_stark` | 珊莎·史塔克 | 临冬史塔克与长城守夜 | 冰原狼刺绣披风 | “独狼死，群狼生。” | 从受虐玩物蜕变为铁腕女领主，智斩小指头平定叛乱，加冕独立北境女王。 |
| `arya_stark` | 艾莉亚·史塔克 | 临冬史塔克与长城守夜 | 缝衣针与猫眼石匕首 | “不是今天。（Not today.）” | 千面受训的无面孤狼刺客，一击贯穿夜王拯救生者，终扬帆日落之西。 |
| `samwell_tarly` | 山姆威尔·塔利 | 临冬史塔克与长城守夜 | 龙晶匕首与古卷 | “我曾亲手杀死过异鬼。” | 懦弱弃子首开斩鬼纪录，学城盗卷勘破龙晶与真名，升任六国大学士。 |
| `theon_greyjoy` | 席恩·葛雷乔伊 | 临冬史塔克与长城守夜 | 铁群岛战弓与海怪甲 | “我叫席恩·史塔克。” | 背叛养育之城沦为受虐臭佬，终在神木林舍身独刺夜王赢得彻底救赎。 |
| `tywin_lannister` | 泰温·兰尼斯特 | 君临红堡与狮鹿王廷 | 黄金雄狮印戒 | “雄狮从不在意羊群的想法。” | 马基雅维利铁血族长，操控血色婚礼维系铁王座，马桶上遭次子十字弩射杀。 |
| `cersei_lannister` | 瑟曦·兰尼斯特 | 君临红堡与狮鹿王廷 | 金高脚杯与哀思黑丝绒 | “在权力的游戏中，不赢即死。” | 傲慢毒妇自食恶果游街受辱，圣堂野火尽灭政敌称王，君临焦土同葬地宫。 |
| `jaime_lannister` | 詹姆·兰尼斯特 | 君临红堡与狮鹿王廷 | 黄金义手与寡妇之嚎 | “为了爱情所做的事。” | 背负弑君恶名救全城生灵，断腕重生恪守骑士正道，终同葬于红堡乱石。 |
| `tyrion_lannister` | 提利昂·兰尼斯特 | 君临红堡与狮鹿王廷 | 盛满多恩红酒的银爵 | “我的罪在于身为侏儒！” | 半人贤相黑水河破敌受构，弑父远遁辅佐龙母，终推选布兰开创推举制新朝。 |
| `joffrey_baratheon` | 乔佛里·拜拉席恩 | 君临红堡与狮鹿王廷 | 黄金雕花猎弩 | “所有人都是我的玩物！” | 残暴骄横的悖伦伪君，贝勒圣堂处死艾德引爆战乱，紫色婚礼七窍流血暴毙。 |
| `bronn` | 波隆 | 君临红堡与狮鹿王廷 | 巨弩屠龙机与弯刀 | “杀一个人叫谋杀，杀千万人叫征服。” | 务实狡黠的市井草莽剑客，射伤巨龙战功赫赫，跃升为高庭公爵兼财政大臣。 |
| `daenerys` | 丹妮莉丝·坦格利安 | 真龙遗脉与狭海远征 | 黑龙卓耿与三枚龙蛋 | “龙焰！（Dracarys!）” | 灰烬孵化三龙崛起，横扫奴隶湾碎镣称圣，终沦入狂王癫狂焚城受弑王座前。 |
| `jorah_mormont` | 乔拉·莫尔蒙 | 真龙遗脉与狭海远征 | 瓦雷利亚巨剑碎心 | “我曾背叛你，但至死忠诚于你。” | 流亡细作感佩神迹化为死士，身染灰吻灵药获救，临冬城战死女王怀中。 |
| `varys` | 瓦里斯 | 真龙遗脉与狭海远征 | 密信卷轴与小小鸟 | “我忠于万民与苍生。” | 无孔不入的八爪蜘蛛情报总管，心怀苍生辅佐龙母，因死谏暴政遭龙焰处决。 |
| `robert_baratheon` | 劳勃·拜拉席恩 | 群雄列王与割据诸侯 | 锻铁重战锤与鹿角金冠 | “只有傻子才会在野外迎战多斯拉克人。” | 掀翻旧朝的起义巨雄，登基后沉湎酒色破败荒废，狩猎遭下药被猪穿腹暴毙。 |
| `stannis_baratheon` | 史坦尼斯·拜拉席恩 | 群雄列王与割据诸侯 | 燃烧之剑光明使者 | “我拯救了王国，才去赢取王座。” | 刚直严苛法理君王，盲信邪术火祭亲女导致全军哗变，雪原兵败受戮布蕾妮剑下。 |
| `melisandre` | 梅丽珊卓 | 群雄列王与割据诸侯 | 红宝石项圈与圣火盆 | “黑夜漫长，充满恐惧。” | 亚夏缚影红袍女祭司，行暗影妖杀酿成惨剧，长城复活雪诺，拂晓化作飞灰。 |
| `petyr_baelish` | 培提尔·贝里席 | 群雄列王与割据诸侯 | 仿声鸟金胸针 | “混乱不是深坑，混乱是阶梯。” | 翻云覆雨挑起五王之战的阴谋巨枭，临冬城遭三眼全知戳破，割喉伏诛。 |
| `margaery_tyrell` | 玛格丽·提利尔 | 群雄列王与割据诸侯 | 黄金高庭玫瑰胸针 | “我不想当王后，我想当唯一的王后。” | 深得民心智勇兼备的三朝王后，察觉阴谋却受困圣堂，同遭野火烈焰汽化。 |
| `brienne_tarth` | 布蕾妮·塔斯 | 群雄列王与割据诸侯 | 瓦雷利亚钢剑守誓剑 | “只要我一息尚存，必不负誓言。” | 恪守纯粹骑士道之女中豪杰，受詹姆册封，护卫珊莎，荣膺御林铁卫队长。 |
| `sandor_clegane` | 桑铎·克里冈 | 群雄列王与割据诸侯 | 恶犬铁盔与巨重剑 | “去他的国王，去他的骑士！” | 外表残暴内心残存良知的猎狗，护佑艾莉亚，红堡烈火与僵尸魔山同归于尽。 |
| `ramsay_bolton` | 拉姆斯·波顿 | 群雄列王与割据诸侯 | 剥皮弯刀与恶犬群 | “如果你以为这会有个好结局，那你就没认真看。” | 灭绝人性的变态剥皮领主，夺临冬城残害生民，私生子战败遭自家恶犬分食。 |
| `davos_seaworth` | 戴佛斯·席渥斯 | 群雄列王与割据诸侯 | 断指骨护符与洋葱帆船 | “我曾是个走私犯，但我不曾背弃过道义。” | 跳蚤窝走私犯出身的耿直良相，忠心进谏反对邪术，扶助雪诺开创新朝，升任王国海军大臣。 |

## 三、结合实体与命运羁绊 (Unions Pool)

| 结合 ID | 涉及人物 | 关系类型 | 叙事象征与剧情因果说明 |
| :--- | :--- | :--- | :--- |
| `u_eddard_catelyn` | 艾德·史塔克 ⟷ 凯特琳·史塔克 | `marriage` | 北境与徒利联姻 · 冰原狼盟誓 |
| `u_eddard_robert` | 艾德·史塔克 ⟷ 劳勃·拜拉席恩 | `alliance` | 篡夺者战争同盟 · 托孤重臣 |
| `u_eddard_jon` | 艾德·史塔克 ⟷ 琼恩·雪诺 | `guardianship` | 隐匿真名托孤抚养 · 寒冰下的守誓 |
| `u_cersei_jaime` | 瑟曦·兰尼斯特 ⟷ 詹姆·兰尼斯特 | `incestuous_passion` | 孪生双生悖德禁忌 · 红堡同穴 |
| `u_robert_cersei` | 劳勃·拜拉席恩 ⟷ 瑟曦·兰尼斯特 | `marriage` | 铁王座政治联姻 · 同床异梦 |
| `u_tywin_tyrion` | 泰温·兰尼斯特 ⟷ 提利昂·兰尼斯特 | `patricide` | 家族父权压迫 · 弩箭弑亲终局 |
| `u_tyrion_jaime` | 詹姆·兰尼斯特 ⟷ 提利昂·兰尼斯特 | `fraternal_bond` | 真挚手足深情 · 黑牢暗道纵囚 |
| `u_daenerys_jon` | 丹妮莉丝·坦格利安 ⟷ 琼恩·雪诺 | `tragic_romance` | 冰与火生死同盟 · 铁王座前弑爱 |
| `u_daenerys_jorah` | 丹妮莉丝·坦格利安 ⟷ 乔拉·莫尔蒙 | `devotion` | 放逐细作赎罪 · 碎心血盾至死相护 |
| `u_daenerys_tyrion` | 丹妮莉丝·坦格利安 ⟷ 提利昂·兰尼斯特 | `counsel` | 女王首相盟约 · 破除旧制度轮子 |
| `u_arya_sandor` | 艾莉亚·史塔克 ⟷ 桑铎·克里冈 | `mentorship` | 恶犬与孤狼流亡羁绊 · 放弃复仇执念 |
| `u_jaime_brienne` | 詹姆·兰尼斯特 ⟷ 布蕾妮·塔斯 | `chivalric_bond` | 守誓之剑相赠 · 临冬城骑士破例册封 |
| `u_sansa_littlefinger` | 珊莎·史塔克 ⟷ 培提尔·贝里席 | `betrayal_reckoning` | 权谋操弄提线 · 临冬公审割喉断案 |
| `u_sansa_ramsay` | 珊莎·史塔克 ⟷ 拉姆斯·波顿 | `abusive_marriage` | 地狱剥皮婚姻 · 恶犬分食噬骨血仇 |
| `u_jon_samwell` | 琼恩·雪诺 ⟷ 山姆威尔·塔利 | `sworn_brothers` | 黑城堡莫逆之交 · 龙晶探秘与真名揭晓 |
| `u_bran_nightking` | 布兰·史塔克 ⟷ 夜王 | `existential_nemesis` | 人类记忆全知载体 vs 永恒死寂湮灭天灾 |
| `u_stannis_melisandre` | 史坦尼斯·拜拉席恩 ⟷ 梅丽珊卓 | `zealotry` | 光之王盲信魔约 · 席琳火祭与雪原覆灭 |
| `u_theon_bran` | 席恩·葛雷乔伊 ⟷ 布兰·史塔克 | `atonement` | 神木林舍身独刺夜王 · 浪子回头终成好人 |
| `u_stannis_davos` | 史坦尼斯·拜拉席恩 ⟷ 戴佛斯·席渥斯 | `alliance` | 风息堡洋葱解围之恩 · 耿直忠诚之手 |

## 四、元叙事超边与命运宿命 (Metanarrative Edges)

| 超边类型 | 起点人物 | 终点人物 | 象征意义与神话母题 |
| :--- | :--- | :--- | :--- |
| `prophecy_oracle` | 琼恩·雪诺 | 丹妮莉丝·坦格利安 | 冰与火之歌双核救世预言 |
| `fatal_duel_ghost` | 布兰·史塔克 | 夜王 | 全人类远古记忆与终极湮灭死扣 |
| `prophecy_oracle` | 艾莉亚·史塔克 | 梅丽珊卓 | 闭合棕绿蓝三色眼眸终结长夜 |

## 机器可读快照

```json
{
  "version": "4.1",
  "mode": "network",
  "dualTrackSystem": "custom",
  "title": "维斯特洛群雄图谱与命运羁绊",
  "bandLabel": "阵营",
  "bandBadgePrefix": "F",
  "bands": [
    {
      "index": 0,
      "label": "远古先知与极北长夜"
    },
    {
      "index": 1,
      "label": "临冬史塔克与长城守夜"
    },
    {
      "index": 2,
      "label": "君临红堡与狮鹿王廷"
    },
    {
      "index": 3,
      "label": "真龙遗脉与狭海远征"
    },
    {
      "index": 4,
      "label": "群雄列王与割据诸侯"
    }
  ],
  "trackLabels": {
    "stark": "史塔克北境",
    "lannister": "兰尼斯特中枢",
    "targaryen": "坦格利安征服",
    "baratheon": "拜拉席恩王权",
    "night_watch": "守夜人长城",
    "other_lords": "诸侯与刺客"
  },
  "trackColors": {
    "stark": "#64748b",
    "lannister": "#e11d48",
    "targaryen": "#f59e0b",
    "baratheon": "#eab308",
    "night_watch": "#06b6d4",
    "other_lords": "#3b82f6"
  },
  "characterOverrides": {
    "night_king": {
      "generation": 0,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "极寒冰晶投枪",
      "signatureQuote": "（极寒无声死寂）",
      "epitaph": "数千年前先民遭改造的终极杀器，驾驭死者冰龙撕碎长城，神木林被刺化作碎冰。"
    },
    "bran_stark": {
      "generation": 0,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "骨雕轮椅与乌鸦羽翎",
      "signatureQuote": "我是三眼乌鸦。",
      "epitaph": "坠塔残童化身超验全知信使，以身为饵诛灭夜王，终被推举为六国新君。"
    },
    "eddard_stark": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "瓦雷利亚巨剑寒冰",
      "signatureQuote": "凛冬将至。",
      "epitaph": "恪守古典正义与荣誉的北境守护，贝勒圣堂受斩引爆七国大战。"
    },
    "catelyn_stark": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "银鳟胸针与刺客短匕",
      "signatureQuote": "以徒利与史塔克之名。",
      "epitaph": "坚毅护子的家族主母，孪河城惨遭割喉，见证少狼主军线彻底覆灭。"
    },
    "jon_snow": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "瓦雷利亚半手剑龙爪",
      "signatureQuote": "我的守望至此终结。",
      "epitaph": "雷加与莱安娜之正统王嗣，复活统帅抗异御鬼，弑爱救世自我放逐塞外。"
    },
    "robb_stark": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "青铜符文北境王冠",
      "signatureQuote": "北境永不遗忘！",
      "epitaph": "首位新北境之王，百战百胜却因背弃婚约在血色婚礼中惨遭背刺陨命。"
    },
    "sansa_stark": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "冰原狼刺绣披风",
      "signatureQuote": "独狼死，群狼生。",
      "epitaph": "从受虐玩物蜕变为铁腕女领主，智斩小指头平定叛乱，加冕独立北境女王。"
    },
    "arya_stark": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "缝衣针与猫眼石匕首",
      "signatureQuote": "不是今天。（Not today.）",
      "epitaph": "千面受训的无面孤狼刺客，一击贯穿夜王拯救生者，终扬帆日落之西。"
    },
    "samwell_tarly": {
      "generation": 1,
      "apparentTrack": "night_watch",
      "soulTrack": "night_watch",
      "totemSymbol": "龙晶匕首与古卷",
      "signatureQuote": "我曾亲手杀死过异鬼。",
      "epitaph": "懦弱弃子首开斩鬼纪录，学城盗卷勘破龙晶与真名，升任六国大学士。"
    },
    "theon_greyjoy": {
      "generation": 1,
      "apparentTrack": "stark",
      "soulTrack": "stark",
      "totemSymbol": "铁群岛战弓与海怪甲",
      "signatureQuote": "我叫席恩·史塔克。",
      "epitaph": "背叛养育之城沦为受虐臭佬，终在神木林舍身独刺夜王赢得彻底救赎。"
    },
    "tywin_lannister": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "黄金雄狮印戒",
      "signatureQuote": "雄狮从不在意羊群的想法。",
      "epitaph": "马基雅维利铁血族长，操控血色婚礼维系铁王座，马桶上遭次子十字弩射杀。"
    },
    "cersei_lannister": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "金高脚杯与哀思黑丝绒",
      "signatureQuote": "在权力的游戏中，不赢即死。",
      "epitaph": "傲慢毒妇自食恶果游街受辱，圣堂野火尽灭政敌称王，君临焦土同葬地宫。"
    },
    "jaime_lannister": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "黄金义手与寡妇之嚎",
      "signatureQuote": "为了爱情所做的事。",
      "epitaph": "背负弑君恶名救全城生灵，断腕重生恪守骑士正道，终同葬于红堡乱石。"
    },
    "tyrion_lannister": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "盛满多恩红酒的银爵",
      "signatureQuote": "我的罪在于身为侏儒！",
      "epitaph": "半人贤相黑水河破敌受构，弑父远遁辅佐龙母，终推选布兰开创推举制新朝。"
    },
    "joffrey_baratheon": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "黄金雕花猎弩",
      "signatureQuote": "所有人都是我的玩物！",
      "epitaph": "残暴骄横的悖伦伪君，贝勒圣堂处死艾德引爆战乱，紫色婚礼七窍流血暴毙。"
    },
    "bronn": {
      "generation": 2,
      "apparentTrack": "lannister",
      "soulTrack": "lannister",
      "totemSymbol": "巨弩屠龙机与弯刀",
      "signatureQuote": "杀一个人叫谋杀，杀千万人叫征服。",
      "epitaph": "务实狡黠的市井草莽剑客，射伤巨龙战功赫赫，跃升为高庭公爵兼财政大臣。"
    },
    "daenerys": {
      "generation": 3,
      "apparentTrack": "targaryen",
      "soulTrack": "targaryen",
      "totemSymbol": "黑龙卓耿与三枚龙蛋",
      "signatureQuote": "龙焰！（Dracarys!）",
      "epitaph": "灰烬孵化三龙崛起，横扫奴隶湾碎镣称圣，终沦入狂王癫狂焚城受弑王座前。"
    },
    "jorah_mormont": {
      "generation": 3,
      "apparentTrack": "targaryen",
      "soulTrack": "targaryen",
      "totemSymbol": "瓦雷利亚巨剑碎心",
      "signatureQuote": "我曾背叛你，但至死忠诚于你。",
      "epitaph": "流亡细作感佩神迹化为死士，身染灰吻灵药获救，临冬城战死女王怀中。"
    },
    "varys": {
      "generation": 3,
      "apparentTrack": "targaryen",
      "soulTrack": "targaryen",
      "totemSymbol": "密信卷轴与小小鸟",
      "signatureQuote": "我忠于万民与苍生。",
      "epitaph": "无孔不入的八爪蜘蛛情报总管，心怀苍生辅佐龙母，因死谏暴政遭龙焰处决。"
    },
    "robert_baratheon": {
      "generation": 4,
      "apparentTrack": "baratheon",
      "soulTrack": "baratheon",
      "totemSymbol": "锻铁重战锤与鹿角金冠",
      "signatureQuote": "只有傻子才会在野外迎战多斯拉克人。",
      "epitaph": "掀翻旧朝的起义巨雄，登基后沉湎酒色破败荒废，狩猎遭下药被猪穿腹暴毙。"
    },
    "stannis_baratheon": {
      "generation": 4,
      "apparentTrack": "baratheon",
      "soulTrack": "baratheon",
      "totemSymbol": "燃烧之剑光明使者",
      "signatureQuote": "我拯救了王国，才去赢取王座。",
      "epitaph": "刚直严苛法理君王，盲信邪术火祭亲女导致全军哗变，雪原兵败受戮布蕾妮剑下。"
    },
    "melisandre": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "红宝石项圈与圣火盆",
      "signatureQuote": "黑夜漫长，充满恐惧。",
      "epitaph": "亚夏缚影红袍女祭司，行暗影妖杀酿成惨剧，长城复活雪诺，拂晓化作飞灰。"
    },
    "petyr_baelish": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "仿声鸟金胸针",
      "signatureQuote": "混乱不是深坑，混乱是阶梯。",
      "epitaph": "翻云覆雨挑起五王之战的阴谋巨枭，临冬城遭三眼全知戳破，割喉伏诛。"
    },
    "margaery_tyrell": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "黄金高庭玫瑰胸针",
      "signatureQuote": "我不想当王后，我想当唯一的王后。",
      "epitaph": "深得民心智勇兼备的三朝王后，察觉阴谋却受困圣堂，同遭野火烈焰汽化。"
    },
    "brienne_tarth": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "瓦雷利亚钢剑守誓剑",
      "signatureQuote": "只要我一息尚存，必不负誓言。",
      "epitaph": "恪守纯粹骑士道之女中豪杰，受詹姆册封，护卫珊莎，荣膺御林铁卫队长。"
    },
    "sandor_clegane": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "恶犬铁盔与巨重剑",
      "signatureQuote": "去他的国王，去他的骑士！",
      "epitaph": "外表残暴内心残存良知的猎狗，护佑艾莉亚，红堡烈火与僵尸魔山同归于尽。"
    },
    "ramsay_bolton": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "剥皮弯刀与恶犬群",
      "signatureQuote": "如果你以为这会有个好结局，那你就没认真看。",
      "epitaph": "灭绝人性的变态剥皮领主，夺临冬城残害生民，私生子战败遭自家恶犬分食。"
    },
    "davos_seaworth": {
      "generation": 4,
      "apparentTrack": "other_lords",
      "soulTrack": "other_lords",
      "totemSymbol": "断指骨护符与洋葱帆船",
      "signatureQuote": "我曾是个走私犯，但我不曾背弃过道义。",
      "epitaph": "跳蚤窝走私犯出身的耿直良相，忠心进谏反对邪术，扶助雪诺开创新朝，升任王国海军大臣。"
    }
  },
  "unions": {
    "u_eddard_catelyn": {
      "id": "u_eddard_catelyn",
      "generation": 1,
      "nature": "marriage",
      "spouses": [
        "eddard_stark",
        "catelyn_stark"
      ],
      "children": [],
      "label": "北境与徒利联姻 · 冰原狼盟誓",
      "credibility": "canonical"
    },
    "u_eddard_robert": {
      "id": "u_eddard_robert",
      "generation": 4,
      "nature": "alliance",
      "spouses": [
        "eddard_stark",
        "robert_baratheon"
      ],
      "children": [],
      "label": "篡夺者战争同盟 · 托孤重臣",
      "credibility": "canonical"
    },
    "u_eddard_jon": {
      "id": "u_eddard_jon",
      "generation": 1,
      "nature": "guardianship",
      "spouses": [
        "eddard_stark",
        "jon_snow"
      ],
      "children": [],
      "label": "隐匿真名托孤抚养 · 寒冰下的守誓",
      "credibility": "canonical"
    },
    "u_cersei_jaime": {
      "id": "u_cersei_jaime",
      "generation": 2,
      "nature": "incestuous_passion",
      "spouses": [
        "cersei_lannister",
        "jaime_lannister"
      ],
      "children": [],
      "label": "孪生双生悖德禁忌 · 红堡同穴",
      "credibility": "canonical"
    },
    "u_robert_cersei": {
      "id": "u_robert_cersei",
      "generation": 4,
      "nature": "marriage",
      "spouses": [
        "robert_baratheon",
        "cersei_lannister"
      ],
      "children": [],
      "label": "铁王座政治联姻 · 同床异梦",
      "credibility": "canonical"
    },
    "u_tywin_tyrion": {
      "id": "u_tywin_tyrion",
      "generation": 2,
      "nature": "patricide",
      "spouses": [
        "tywin_lannister",
        "tyrion_lannister"
      ],
      "children": [],
      "label": "家族父权压迫 · 弩箭弑亲终局",
      "credibility": "canonical"
    },
    "u_tyrion_jaime": {
      "id": "u_tyrion_jaime",
      "generation": 2,
      "nature": "fraternal_bond",
      "spouses": [
        "jaime_lannister",
        "tyrion_lannister"
      ],
      "children": [],
      "label": "真挚手足深情 · 黑牢暗道纵囚",
      "credibility": "canonical"
    },
    "u_daenerys_jon": {
      "id": "u_daenerys_jon",
      "generation": 3,
      "nature": "tragic_romance",
      "spouses": [
        "daenerys",
        "jon_snow"
      ],
      "children": [],
      "label": "冰与火生死同盟 · 铁王座前弑爱",
      "credibility": "canonical"
    },
    "u_daenerys_jorah": {
      "id": "u_daenerys_jorah",
      "generation": 3,
      "nature": "devotion",
      "spouses": [
        "daenerys",
        "jorah_mormont"
      ],
      "children": [],
      "label": "放逐细作赎罪 · 碎心血盾至死相护",
      "credibility": "canonical"
    },
    "u_daenerys_tyrion": {
      "id": "u_daenerys_tyrion",
      "generation": 3,
      "nature": "counsel",
      "spouses": [
        "daenerys",
        "tyrion_lannister"
      ],
      "children": [],
      "label": "女王首相盟约 · 破除旧制度轮子",
      "credibility": "canonical"
    },
    "u_arya_sandor": {
      "id": "u_arya_sandor",
      "generation": 4,
      "nature": "mentorship",
      "spouses": [
        "arya_stark",
        "sandor_clegane"
      ],
      "children": [],
      "label": "恶犬与孤狼流亡羁绊 · 放弃复仇执念",
      "credibility": "canonical"
    },
    "u_jaime_brienne": {
      "id": "u_jaime_brienne",
      "generation": 4,
      "nature": "chivalric_bond",
      "spouses": [
        "jaime_lannister",
        "brienne_tarth"
      ],
      "children": [],
      "label": "守誓之剑相赠 · 临冬城骑士破例册封",
      "credibility": "canonical"
    },
    "u_sansa_littlefinger": {
      "id": "u_sansa_littlefinger",
      "generation": 4,
      "nature": "betrayal_reckoning",
      "spouses": [
        "sansa_stark",
        "petyr_baelish"
      ],
      "children": [],
      "label": "权谋操弄提线 · 临冬公审割喉断案",
      "credibility": "canonical"
    },
    "u_sansa_ramsay": {
      "id": "u_sansa_ramsay",
      "generation": 4,
      "nature": "abusive_marriage",
      "spouses": [
        "sansa_stark",
        "ramsay_bolton"
      ],
      "children": [],
      "label": "地狱剥皮婚姻 · 恶犬分食噬骨血仇",
      "credibility": "canonical"
    },
    "u_jon_samwell": {
      "id": "u_jon_samwell",
      "generation": 1,
      "nature": "sworn_brothers",
      "spouses": [
        "jon_snow",
        "samwell_tarly"
      ],
      "children": [],
      "label": "黑城堡莫逆之交 · 龙晶探秘与真名揭晓",
      "credibility": "canonical"
    },
    "u_bran_nightking": {
      "id": "u_bran_nightking",
      "generation": 0,
      "nature": "existential_nemesis",
      "spouses": [
        "bran_stark",
        "night_king"
      ],
      "children": [],
      "label": "人类记忆全知载体 vs 永恒死寂湮灭天灾",
      "credibility": "canonical"
    },
    "u_stannis_melisandre": {
      "id": "u_stannis_melisandre",
      "generation": 4,
      "nature": "zealotry",
      "spouses": [
        "stannis_baratheon",
        "melisandre"
      ],
      "children": [],
      "label": "光之王盲信魔约 · 席琳火祭与雪原覆灭",
      "credibility": "canonical"
    },
    "u_theon_bran": {
      "id": "u_theon_bran",
      "generation": 1,
      "nature": "atonement",
      "spouses": [
        "theon_greyjoy",
        "bran_stark"
      ],
      "children": [],
      "label": "神木林舍身独刺夜王 · 浪子回头终成好人",
      "credibility": "canonical"
    },
    "u_stannis_davos": {
      "id": "u_stannis_davos",
      "generation": 4,
      "nature": "alliance",
      "spouses": [
        "stannis_baratheon",
        "davos_seaworth"
      ],
      "children": [],
      "label": "风息堡洋葱解围之恩 · 耿直忠诚之手",
      "credibility": "canonical"
    }
  },
  "metanarrativeEdges": [
    {
      "source": "jon_snow",
      "target": "daenerys",
      "type": "prophecy_oracle",
      "label": "冰与火之歌双核救世预言",
      "credibility": "canonical",
      "id": "meta_1",
      "visualStyle": {
        "strokePattern": "pulsing_solid",
        "colorToken": "crimson",
        "glowRadius": 5
      }
    },
    {
      "source": "bran_stark",
      "target": "night_king",
      "type": "fatal_duel_ghost",
      "label": "全人类远古记忆与终极湮灭死扣",
      "credibility": "canonical",
      "id": "meta_2",
      "visualStyle": {
        "strokePattern": "dotted",
        "colorToken": "violet",
        "glowRadius": 5
      }
    },
    {
      "source": "arya_stark",
      "target": "melisandre",
      "type": "prophecy_oracle",
      "label": "闭合棕绿蓝三色眼眸终结长夜",
      "credibility": "canonical",
      "id": "meta_3",
      "visualStyle": {
        "strokePattern": "dotted",
        "colorToken": "violet",
        "glowRadius": 5
      }
    }
  ]
}
```
