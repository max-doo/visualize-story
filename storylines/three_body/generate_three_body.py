import json
from pathlib import Path

WORK_DIR = Path(r"d:\Project\VisualizeStory\test_outputs\three_body")
WORK_DIR.mkdir(parents=True, exist_ok=True)

tracks = [
    {
        "id": 0,
        "name": "地球面壁威慑",
        "icon": "🛡️",
        "color": "#38bdf8",
        "badge": "bg-sky-500/15 text-sky-300 border-sky-500/35"
    },
    {
        "id": 1,
        "name": "ETO降临监控",
        "icon": "👁️",
        "color": "#ef4444",
        "badge": "bg-red-500/15 text-red-300 border-red-500/35"
    },
    {
        "id": 2,
        "name": "阶梯计划童话",
        "icon": "📜",
        "color": "#a855f7",
        "badge": "bg-purple-500/15 text-purple-300 border-purple-500/35"
    },
    {
        "id": 3,
        "name": "星舰深渊文明",
        "icon": "🚀",
        "color": "#10b981",
        "badge": "bg-emerald-500/15 text-emerald-300 border-emerald-500/35"
    }
]

eras = [
    {
        "roman": "Ⅰ",
        "name": "黄金危机",
        "sub": "1969–201X · 地球往事"
    },
    {
        "roman": "Ⅱ",
        "name": "黑暗森林",
        "sub": "危机末–威慑纪元 · 黑暗森林"
    },
    {
        "roman": "Ⅲ",
        "name": "威慑崩溃",
        "sub": "威慑后–广播纪元 · 死神永生(上)"
    },
    {
        "roman": "Ⅳ",
        "name": "宇宙归零",
        "sub": "掩体–时间尽头 · 死神永生(下)"
    }
]

characters = {
    "char_ye_wenjie": {
        "id": "char_ye_wenjie",
        "name": "叶文洁",
        "en": "Ye Wenjie",
        "faction": "ETO统帅 / 清华天体物理教授",
        "arc": "信仰破灭 (-) ➔ 绝望呼唤 (--) ➔ 揭示天机 (++)",
        "totem": "📡 红岸巨型天线",
        "tags": ["ETO最高统帅", "红岸工程见证人", "点火者"],
        "quote": "“我点燃了火，却控制不了它。”",
        "bio": "天体物理学家，红岸基地关键技术员。文革中历经惨痛迫害导致对人性彻底绝望，在红岸基地利用太阳增益向三体宇宙发出第一声呼唤，直接引来三体舰队；后成为地球三体运动（ETO）最高精神统帅。晚年在女儿杨冬墓前向罗辑点拨宇宙社会学两条公理，成为黑暗森林威慑的最初启蒙者。",
        "relations": ["char_evans", "char_wang_miao", "char_luo_ji"]
    },
    "char_wang_miao": {
        "id": "char_wang_miao",
        "name": "汪淼",
        "en": "Wang Miao",
        "faction": "纳米材料学者 / 科学边界探索者",
        "arc": "精神恐慌 (-) ➔ 纳米斩舰 (+) ➔ 见证希望 (++)",
        "totem": "🧵 飞刃纳米丝",
        "tags": ["纳米材料首席科学家", "三体游戏通关者", "古筝执行人"],
        "quote": "“整个宇宙将为你闪烁。”",
        "bio": "中国科学院院士、纳米材料专家。因研发超高强度飞刃纳米材料被智子盯上，遭遇视网膜幽灵倒计时与宇宙背景辐射闪烁的心理摧残。在史强激励下破除心魔，通关三体游戏打入ETO核心聚会，并在巴拿马运河主持古筝行动以飞刃纳米丝切碎审判日号，奠定危机初期人类反击胜局。",
        "relations": ["char_shi_qiang", "char_ye_wenjie"]
    },
    "char_shi_qiang": {
        "id": "char_shi_qiang",
        "name": "史强",
        "en": "Shi Qiang (Da Shi)",
        "faction": "反恐刑警 / 危机破局特工",
        "arc": "粗中有细 (+) ➔ 绝境振奋 (++) ➔ 守护执剑 (++)",
        "totem": "🚬 特供雪茄与麦芽糖",
        "tags": ["粗粝老练", "实战心理学大师", "执剑人守护者"],
        "quote": "“看看吧，这就是虫子。它们从来没有被真正战胜过。”",
        "bio": "退伍老兵、经验极度老辣的反恐刑警队长。行事粗犷不拘小节，却拥有洞穿一切心理防御的绝顶敏锐。在科学界集体恐慌时稳住汪淼心态，提出古筝行动的飞刃切割方案；在危机纪元多次挫败ETO破壁人对罗辑的致命暗杀，长达两百年贴身护卫罗辑苏醒直至威慑建立，是整部史诗中最坚定的人性支柱。",
        "relations": ["char_wang_miao", "char_luo_ji"]
    },
    "char_luo_ji": {
        "id": "char_luo_ji",
        "name": "罗辑",
        "en": "Luo Ji",
        "faction": "面壁者 / 第一任执剑人",
        "arc": "玩世不恭 (o) ➔ 悟出黑森 (++) ➔ 孤胆执剑 (++) ➔ 冥王守墓 (+)",
        "totem": "🔫 引力波威慑手枪扳机",
        "tags": ["宇宙社会学之父", "执剑五十四载", "人类守墓人"],
        "quote": "“我对三体世界说话：如果我死了，引力波发射开关将自动闭合。”",
        "bio": "天文学家兼社会学者。因叶文洁一句启示而成为三体文明唯一欲除之而后快的眼中钉，被联合国强制任命为面壁者。在雪原顿悟黑暗森林法则，通过恒星咒语试验被验证。在人类末日之战全灭绝境中，于杨冬墓前持枪威慑三体世界，一人开创半个多世纪的威慑纪元。晚年退隐冥王星，作为最后的守墓人将人类文明刻进古老岩画。",
        "relations": ["char_ye_wenjie", "char_shi_qiang", "char_sophons", "char_cheng_xin"]
    },
    "char_zhang_beihai": {
        "id": "char_zhang_beihai",
        "name": "章北海",
        "en": "Zhang Beihai",
        "faction": "太空军政委 / 星舰文明之父",
        "arc": "绝对隐忍 (o) ➔ 伪装必胜 (+) ➔ 绝决叛逃 (++) ➔ 舍身育火 (++)",
        "totem": "🚀 自然选择号旗舰",
        "tags": ["终极失败主义者", "伪装必胜派", "深空火种缔造者"],
        "quote": "“没关系的，都一样。”",
        "bio": "中国人民解放军海军至太空军军政委。具有宇宙级的战略远见与超人定力，清醒地洞察人类在三体面前必败无疑。通过精心伪装的坚定胜利主义潜伏两百年，苏醒后借自然选择号试航之机全速叛逃深空，奇迹般躲过水滴灭绝屠杀。在黑暗战役前夕因人性残存的一丝迟疑被友舰击毁，但其火种促成了星舰文明的诞生。",
        "relations": ["char_luo_ji", "char_guan_yifan"]
    },
    "char_cheng_xin": {
        "id": "char_cheng_xin",
        "name": "程心",
        "en": "Cheng Xin",
        "faction": "PIA情报员 / 第二任执剑人 / 星环集团所有者",
        "arc": "圣母仁爱 (+) ➔ 弃剑浩劫 (--) ➔ 阻止光速 (--) ➔ 归还质量 (+)",
        "totem": "🐟 小宇宙生态球与发光鱼",
        "tags": ["人类之爱代名词", "悲剧执剑人", "新宇宙见证者"],
        "quote": "“在这五公斤的宇宙里，几条小鱼在藻丛中游动，鱼尾巴剪碎了透过水面的阳光。”",
        "bio": "航天推进专业学者，行星防御理事会战略情报局（PIA）参谋。提出阶梯计划促成云天明大脑送入深空。在危机末期以绝对善良的人性形象当选第二任执剑人，却在三体突袭时因不忍毁灭两个世界而放弃按下威慑按钮，直接引发威慑崩溃与澳洲惨剧。后迫使维德放弃光速飞船武装，间接封死人类逃亡可能；最终在宇宙归零前交还小宇宙质量，留存文明余晖。",
        "relations": ["char_yun_tianming", "char_thomas_wade", "char_luo_ji", "char_guan_yifan", "char_sophons"]
    },
    "char_yun_tianming": {
        "id": "char_yun_tianming",
        "name": "云天明",
        "en": "Yun Tianming",
        "faction": "阶梯特使 / 孤脑远征者 / 童话筑梦人",
        "arc": "绝望等死 (--) ➔ 孤脑远征 (+) ➔ 隐喻传密 (++) ➔ 赠送宇宙 (++)",
        "totem": "📖 针眼画师与三个童话",
        "tags": ["深情赠星者", "孤脑潜伏者", "宇宙级救赎者"],
        "quote": "“她喜欢这颗星星，这就够了。”",
        "bio": "程心的大学同学，性格孤僻内敛。身患绝症行将安乐死之际，用意外获得的巨额报酬匿名买下DX3906恒星赠与程心。在阶梯计划中捐出大脑被发射向三体舰队，途中偏航被三体第一舰队捕获并克隆复活。在三体文明内部赢得极高地位，冒死通过三个隐喻童话向人类传递曲率光速引擎与曲率黑域的情报；最终赠予程心647号小宇宙避难。",
        "relations": ["char_cheng_xin", "char_thomas_wade"]
    },
    "char_thomas_wade": {
        "id": "char_thomas_wade",
        "name": "托马斯·维德",
        "en": "Thomas Wade",
        "faction": "PIA首任局长 / 星环集团武装领袖",
        "arc": "铁血进取 (++) ➔ 夺剑未遂 (-) ➔ 研发曲率 (++) ➔ 履诺赴死 (--)",
        "totem": "⚡ 反物质飞船曲率残迹",
        "tags": ["铁血冷酷", "前进主义旗手", "人类唯一生机"],
        "quote": "“失去人性，失去很多；失去兽性，失去一切。”",
        "bio": "PIA第一任局长，极度冷酷果决的纯粹实用主义领袖。提出‘只送大脑’的残酷阶梯计划方案。为争夺执剑人重任曾暗杀程心未遂。威慑崩溃后接管星环集团，在掩体纪元秘密突破曲率光速飞船技术并组建反物质武装。在面对程心的和平命令时，出于两百年前的誓言放弃抵抗投降联邦，被判反人类罪死刑，人类彻底错失曲率逃生机会。",
        "relations": ["char_cheng_xin", "char_yun_tianming"]
    },
    "char_sophons": {
        "id": "char_sophons",
        "name": "智子",
        "en": "Sophon",
        "faction": "三体文明微观探测器 / 拟人外交大使",
        "arc": "锁死科技 (--) ➔ 灭绝人类 (--) ➔ 友好送别 (+)",
        "totem": "👘 智子和服与武士长刀",
        "tags": ["微观超维死锁", "冷酷执行官", "跨星际信使"],
        "quote": "“把你们的傲慢收起来吧，弱小和无知不是生存的障碍，傲慢才是。”",
        "bio": "三体文明将质子在二维展开并蚀刻集成电路制成的微观智能探测器。以光速抵达地球锁死人类高能物理基础科学，并提供全时空全维度的无缝监控。威慑纪元以仿生人形和服茶道女性形象作为三体世界在地球的唯一外交全权代表。威慑崩溃后瞬间拔刀斩杀反抗者并将人类驱赶至澳洲荒原；在三体舰队撤离前向程心罗辑作最后彬彬有礼的告别。",
        "relations": ["char_ye_wenjie", "char_luo_ji", "char_cheng_xin", "char_wang_miao"]
    },
    "char_singer": {
        "id": "char_singer",
        "name": "歌者",
        "en": "Singer",
        "faction": "神级母体种子舰 / 维度清理工",
        "arc": "漫不经心 (o) ➔ 随手降维 (--)",
        "totem": "📄 晶莹剔透的二向箔",
        "tags": ["宇宙底层清理工", "降维武器投掷者", "黑暗森林清道夫"],
        "quote": "“藏好自己，做好清理。”",
        "bio": "未知神级文明庞大母体中的卑微基层监听员与清理工。整日在飞船底层一边哼唱古老歌谣一边审查浩瀚星空坐标。当发现万有引力号广播的太阳系存在死角（掩体行星掩护）时，认为光粒打击不够彻底，向种子申请了一张看似弱小无害的‘二向箔’，漫不经心地弹向太阳系，彻底抹去了太阳系的三维存在。",
        "relations": ["char_cheng_xin", "char_luo_ji"]
    },
    "char_guan_yifan": {
        "id": "char_guan_yifan",
        "name": "关一帆",
        "en": "Guan Yifan",
        "faction": "万有引力号理论物理学者 / 蓝星探索者",
        "arc": "探索深空 (+) ➔ 误陷黑域 (-) ➔ 守望终焉 (+)",
        "totem": "💍 四维空间翘曲魔戒",
        "tags": ["四维空间亲历者", "宇宙降维揭秘人", "千万年守望者"],
        "quote": "“把海弄干的鱼在海干前上了陆地，从一片黑暗森林奔向另一片黑暗森林。”",
        "bio": "万有引力号上的随舰理论物理学家。在追逐蓝色空间号过程中亲身体验四维空间碎片并接触魔戒文明遗骸，洞悉了宇宙从十维不断降维到三维、二维的残酷战争历史。威慑崩溃后随舰流亡深空，并在DX3906蓝星与程心汇合；由于死线被穿梭机曲率扰动扩散，与程心一同陷落光速黑域，沉沦一千八百万年抵达时间尽头。",
        "relations": ["char_cheng_xin", "char_zhang_beihai"]
    },
    "char_evans": {
        "id": "char_evans",
        "name": "麦克·伊文斯",
        "en": "Mike Evans",
        "faction": "ETO实际组织者 / 降临派领袖",
        "arc": "泛自然救赎 (+) ➔ 人类绝望 (--) ➔ 碎裂身死 (--)",
        "totem": "🚢 审判日号巨轮与三体硬盘",
        "tags": ["降临派创始人", "物种共产主义倡导者", "审判日号船长"],
        "quote": "“消灭人类暴政，世界属于三体！”",
        "bio": "跨国石油巨头富豪之子、狂热的物种共产主义者。对人类肆意残害自然物种的行径深恶痛绝，在黄土高原植树受挫后彻底绝望。偶遇叶文洁得知三体世界存在后，耗巨资打造巨型油轮审判日号作为第二红岸基地，创立ETO降临派，垄断三体通信达数年之久；最终在巴拿马运河被汪淼的飞刃纳米丝连同巨轮切碎身亡。",
        "relations": ["char_ye_wenjie", "char_wang_miao"]
    }
}

nodes = [
    {
        "id": "n01",
        "fabulaOrder": 1,
        "syuzhetOrder": 2,
        "eraIndex": 0,
        "timeLabel": "1971–1979年",
        "lod": 1,
        "hostTrack": 1,
        "tracks": [1],
        "shortTitle": "红岸绝唱太阳回波",
        "title": "红岸基地绝唱：太阳增益放大向宇宙发出第一声呼唤",
        "valueCharge": "+ ➔ --",
        "totem": "📡 红岸巨型天线",
        "summary": "叶文洁在绝望中发现太阳电磁波辐射层增益效应，避开政委监听将天线对准太阳发射恒星级功率信号。八年后收到三体1379号监听员的绝命警告，却出于对人性的彻底绝望毅然按下回复键，暴露地球坐标。",
        "quote": "“不要回答！不要回答！！不要回答！！！”",
        "characters": ["char_ye_wenjie", "char_evans"]
    },
    {
        "id": "n02",
        "fabulaOrder": 2,
        "syuzhetOrder": 1,
        "eraIndex": 0,
        "timeLabel": "2007年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0, 1],
        "shortTitle": "幽灵倒计时与飞刃",
        "title": "物理学不存在：视网膜幽灵倒计时与飞刃纳米危机",
        "valueCharge": "+ ➔ -",
        "totem": "⏱️ 视网膜幽灵倒计时",
        "summary": "多位顶级理论物理学家接连自杀，汪淼视网膜上出现诡异的幽灵倒计时，并观测到整个宇宙背景辐射在为其规律闪烁。智子以高维展开封锁人类基础物理，汪淼几乎精神崩溃，史强以粗粝现实将其拉回人间。",
        "quote": "“整个宇宙将为你闪烁。”",
        "characters": ["char_wang_miao", "char_shi_qiang", "char_sophons"]
    },
    {
        "id": "n03",
        "fabulaOrder": 3,
        "syuzhetOrder": 3,
        "eraIndex": 0,
        "timeLabel": "2007年",
        "lod": 3,
        "hostTrack": 1,
        "tracks": [0, 1],
        "shortTitle": "三体游戏降临聚会",
        "title": "虚拟浸润现实：三体游戏世界通关与降临派聚会收网",
        "valueCharge": "+ ➔ --",
        "totem": "🎮 三体V装具感官头盔",
        "summary": "汪淼通过全息游戏历经三体世界乱纪元洗礼，洞悉三体文明在三颗无规则太阳夹缝中的生死迁徙。随后打入ETO秘密聚会，见证最高统帅叶文洁现身。军警突击破门逮捕叶文洁，降临派核弹威胁被史强果断化解。",
        "quote": "“消灭人类暴政，世界属于三体！”",
        "characters": ["char_wang_miao", "char_ye_wenjie", "char_shi_qiang", "char_evans"]
    },
    {
        "id": "n04",
        "fabulaOrder": 4,
        "syuzhetOrder": 4,
        "eraIndex": 0,
        "timeLabel": "2007年",
        "lod": 1,
        "hostTrack": 1,
        "tracks": [0, 1],
        "terminateTracks": [{"trackId": 1, "label": "审判日号覆灭"}],
        "shortTitle": "古筝行动审判覆灭",
        "title": "巴拿马运河古筝行动：飞刃纳米丝斩切审判日号",
        "valueCharge": "-- ➔ ++",
        "totem": "🧵 飞刃纳米丝",
        "summary": "多国联合军方在巴拿马运河盖拉德水道架设汪淼研制的超高强度纳米飞刃。当审判日号巨轮平稳驶过，如被无形剃刀层层片切，伊文斯当场身死，三体海量加密通信数据被完整缴获，ETO降临派阵营彻底覆灭。",
        "quote": "“这是人类的落日。”",
        "characters": ["char_wang_miao", "char_shi_qiang", "char_evans"]
    },
    {
        "id": "n05",
        "fabulaOrder": 5,
        "syuzhetOrder": 5,
        "eraIndex": 0,
        "timeLabel": "2007年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "智子展开虫子宣示",
        "title": "二向宏观展开：智子视网膜恐吓与华北麦田虫子论",
        "valueCharge": "-- ➔ +",
        "totem": "🦗 麦田里的蝗虫",
        "summary": "三体第一舰队质子微观计算机在近地轨道完成二维展开，直接在全人类科学家眼球前打出冰冷宣判‘你们是虫子’。汪淼与丁仪陷入虚无绝望，史强带他们前往华北麦田，指出蝗虫屡遭农药扑杀却从未灭绝，重燃反抗意志。",
        "quote": "“看看吧，这就是虫子。它们从来没有被真正战胜过。”",
        "characters": ["char_wang_miao", "char_shi_qiang", "char_sophons"]
    },
    {
        "id": "n06",
        "fabulaOrder": 6,
        "syuzhetOrder": 6,
        "eraIndex": 0,
        "timeLabel": "200X年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "褐蚁之墓宇宙社会",
        "title": "杨冬墓前低语：叶文洁向罗辑点拨宇宙社会学两公理",
        "valueCharge": "o ➔ +",
        "totem": "🐜 墓碑上的褐蚁",
        "summary": "在杨冬简朴的墓碑前，暮年叶文洁偶遇放荡不羁的天文学者罗辑，建议其创立‘宇宙社会学’，提出生存第一需求与物质总量有限两大公理，并点出猜疑链与技术爆炸两个重要概念，为黑暗森林威慑埋下决定性火种。",
        "quote": "“我倒是有个建议：你为什么不去研究宇宙社会学呢？”",
        "characters": ["char_ye_wenjie", "char_luo_ji"]
    },
    {
        "id": "n07",
        "fabulaOrder": 7,
        "syuzhetOrder": 14,
        "eraIndex": 0,
        "timeLabel": "危机纪元3年",
        "lod": 3,
        "hostTrack": 2,
        "tracks": [0, 2],
        "shortTitle": "纸船誓言群星相赠",
        "title": "DX3906纸船誓言：绝症云天明匿名赠星予程心",
        "valueCharge": "-- ➔ +",
        "totem": "📜 DX3906恒星权属证书",
        "summary": "性格孤绝的云天明被确诊肺癌晚期决心安乐死，却收到大学同学赠予的巨款。在群星买卖热潮中，他毫不犹豫倾其所有匿名购买毫无资源价值的DX3906恒星赠与暗恋多年的程心，以极致浪漫在宇宙深处留下一方港湾。",
        "quote": "“她喜欢这颗星星，这就够了。”",
        "characters": ["char_yun_tianming", "char_cheng_xin"]
    },
    {
        "id": "n08",
        "fabulaOrder": 8,
        "syuzhetOrder": 7,
        "eraIndex": 0,
        "timeLabel": "危机纪元3年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "面壁计划孤注一掷",
        "title": "联合国PDC决议：面壁计划出台与第四位面壁者诞生",
        "valueCharge": "- ➔ +",
        "totem": "🛡️ 面壁者法令指环",
        "summary": "鉴于智子对地球信息无所不知但无法洞悉人类内心，联合国行星防御理事会启动面壁计划，选拔泰勒、雷迪亚兹、希恩斯与罗辑四位面壁者。罗辑因遭遇智子暗杀而被迫入选，掌握调动行星资源的至高特权与沉重孤独。",
        "quote": "“我是你的破壁人。”",
        "characters": ["char_luo_ji", "char_shi_qiang", "char_sophons"]
    },
    {
        "id": "n09",
        "fabulaOrder": 9,
        "syuzhetOrder": 15,
        "eraIndex": 0,
        "timeLabel": "危机纪元4年",
        "lod": 2,
        "hostTrack": 2,
        "tracks": [0, 2],
        "shortTitle": "阶梯计划孤脑远征",
        "title": "PIA阶梯计划启动：托马斯·维德断然发射云天明孤脑",
        "valueCharge": "+ ➔ --",
        "totem": "🧠 液氮冰冻孤脑容器",
        "summary": "PIA局长维德提出以千枚核弹接力加速探测器拦截三体舰队。受限于载荷极限，维德提出‘只送大脑’的疯狂决断。程心亲手将刚选中的云天明推向手术台摘出大脑。飞船发射后一根帆索折断，探测器脱离轨道偏航失联。",
        "quote": "“前进！前进！！不择手段地前进！！！”",
        "characters": ["char_thomas_wade", "char_cheng_xin", "char_yun_tianming"]
    },
    {
        "id": "n10",
        "fabulaOrder": 10,
        "syuzhetOrder": 8,
        "eraIndex": 0,
        "timeLabel": "危机纪元4年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "陨石暗杀航天重塑",
        "title": "太空中陨石暗杀：章北海清除航天老派确立辐射飞船",
        "valueCharge": "- ➔ +",
        "totem": "☄️ 陨石弹头与气枪",
        "summary": "章北海清醒地预见到工质飞船将彻底锁死人类星际远航能力。他在近地轨道用老式气枪发射陨石碎屑，精准制造陨石意外击杀三位守旧的化学推进航天元老，为无工质辐射推进飞船奠定霸权，深谋远虑直指二百年后的逃亡。",
        "quote": "“没关系的，都一样。”",
        "characters": ["char_zhang_beihai"]
    },
    {
        "id": "n11",
        "fabulaOrder": 11,
        "syuzhetOrder": 9,
        "eraIndex": 0,
        "timeLabel": "危机纪元8年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "咒相显现冰封冬眠",
        "title": "恒星咒语发射：罗辑锁定187J3X1星系后身中飞镖冬眠",
        "valueCharge": "- ➔ +",
        "totem": "❄️ 人体低温冬眠舱",
        "summary": "罗辑在冰湖上顿悟黑暗森林假说，向太阳发射包含恒星187J3X1三维坐标的电磁‘咒语’。此举旋即招致ETO基因飞镖致命袭击，罗辑生命垂危被迫注入特效药进入长期低温冬眠，等待后世对咒语进行检验。",
        "quote": "“我向宇宙发出的咒语，生效了。”",
        "characters": ["char_luo_ji", "char_shi_qiang"]
    },
    {
        "id": "n12",
        "fabulaOrder": 12,
        "syuzhetOrder": 10,
        "eraIndex": 1,
        "timeLabel": "危机纪元205年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0, 3],
        "spawnTracks": [{"trackId": 3, "fromTrack": 0, "label": "星舰文明分叉"}],
        "shortTitle": "星舰逃逸深渊分叉",
        "title": "自然选择前进四：章北海深空叛逃与星舰文明独立",
        "valueCharge": "+ ➔ -",
        "totem": "🚀 自然选择号旗舰",
        "summary": "沉睡两百年的章北海苏醒接管自然选择号，趁演习直接将推进器推至极限‘前进四’全速叛逃飞离太阳系。四艘战舰奉命全速追击。章北海成功在水滴全歼联合舰队的前夕，为人类文明保留下唯一具备深空生存能力的火种分支。",
        "quote": "“自然选择，前进四！”",
        "characters": ["char_zhang_beihai"]
    },
    {
        "id": "n13",
        "fabulaOrder": 13,
        "syuzhetOrder": 11,
        "eraIndex": 1,
        "timeLabel": "危机纪元205年",
        "lod": 1,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "水滴横扫联合舰队",
        "title": "末日之战屠杀：强相互作用力水滴击穿两大舰队两千战舰",
        "valueCharge": "++ ➔ --",
        "totem": "💧 水滴强相互作用力表面",
        "summary": "人类三大舰队两千艘恒星级战舰盲目自信布阵拦截三体探测器。被称为纯洁水滴的探测器以绝对刚体与匪夷所思的锐角机动，化作死神撞针在数十分钟内洞穿并引爆全人类全部主力舰，人类几个世纪积累的傲慢被瞬间粉碎。",
        "quote": "“毁灭你，与你有何相干？”",
        "characters": ["char_sophons"]
    },
    {
        "id": "n14",
        "fabulaOrder": 14,
        "syuzhetOrder": 12,
        "eraIndex": 1,
        "timeLabel": "危机纪元205年",
        "lod": 2,
        "hostTrack": 3,
        "tracks": [3],
        "shortTitle": "黑暗战役火种诞生",
        "title": "深空黑暗战役：逃亡舰队残酷自相残杀诞生星舰新文明",
        "valueCharge": "-- ➔ +",
        "totem": "💥 次声波核导弹",
        "summary": "逃离毁灭的五艘飞船在深空中发现燃料与配件绝无法支撑全部人生存。黑暗森林猜疑链在人类内部瞬间引爆，终极规律号次声波氢弹先发制人击毁自然选择号，章北海牺牲前平静释怀；幸存舰队确立星舰新伦理驶向宇宙深渊。",
        "quote": "“快，北海，快！——没关系的，都一样。”",
        "characters": ["char_zhang_beihai"]
    },
    {
        "id": "n15",
        "fabulaOrder": 15,
        "syuzhetOrder": 18,
        "eraIndex": 1,
        "timeLabel": "危机纪元205年",
        "lod": 3,
        "hostTrack": 3,
        "tracks": [3],
        "shortTitle": "四维碎块魔戒遗言",
        "title": "跌落四维空间：蓝色空间号遭遇翘曲点与魔戒残骸",
        "valueCharge": "+ ➔ ++",
        "totem": "💍 四维空间翘曲魔戒",
        "summary": "脱离战场的蓝色空间号遭遇宇宙高维跌落遗留的四维空间碎块。关一帆与探险队进入神迹般的高维空间，与古老墓碑‘魔戒’进行超验对话，首次得知整个宏观宇宙正在从十维经历无休止的降维战争坍缩为低维泥潭。",
        "quote": "“把海弄干的鱼在海干前上了陆地，从一片黑暗森林奔向另一片黑暗森林。”",
        "characters": ["char_guan_yifan"]
    },
    {
        "id": "n16",
        "fabulaOrder": 16,
        "syuzhetOrder": 13,
        "eraIndex": 1,
        "timeLabel": "危机纪元208年",
        "lod": 1,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "孤胆执剑威慑建立",
        "title": "杨冬墓前对决：罗辑手枪自指建立黑暗森林威慑",
        "valueCharge": "-- ➔ ++",
        "totem": "🔫 引力波威慑手枪扳机",
        "summary": "罗辑在雪地陷阱中引爆环太阳系三千枚核弹形成星际尘埃云，并将心跳监视仪与引力波天线相连，站在杨冬墓前以自身性命为质，勒令三体第一舰队转向。三体文明彻底屈服并撤走水滴，黑暗森林威慑纪元正式建立。",
        "quote": "“我对三体世界说话：如果我死了，引力波发射开关将自动闭合。”",
        "characters": ["char_luo_ji", "char_sophons", "char_shi_qiang"]
    },
    {
        "id": "n17",
        "fabulaOrder": 17,
        "syuzhetOrder": 16,
        "eraIndex": 2,
        "timeLabel": "威慑纪元61年",
        "lod": 1,
        "hostTrack": 2,
        "tracks": [0, 2],
        "shortTitle": "圣母接剑水滴奇袭",
        "title": "执剑人交接惨剧：程心弃剑与三体水滴闪电摧毁发射台",
        "valueCharge": "++ ➔ --",
        "totem": "⚔️ 执剑人红色引爆按键",
        "summary": "在地下深层执剑五十四年的罗辑将红钮移交新当选的执剑人程心。交接仅十五分钟，埋伏在奥尔特星云的水滴以极限过载狂飙突入，程心出于对生命的仁慈泪流满面放弃按键，地球全部引力波发射台在数分钟内灰飞烟灭。",
        "quote": "“在她看来，整个人类世界的生命和未来，都比不上那一个婴儿的啼哭。”",
        "characters": ["char_cheng_xin", "char_luo_ji", "char_sophons", "char_thomas_wade"]
    },
    {
        "id": "n18",
        "fabulaOrder": 18,
        "syuzhetOrder": 19,
        "eraIndex": 2,
        "timeLabel": "威慑纪元61年",
        "lod": 2,
        "hostTrack": 3,
        "tracks": [0, 3],
        "shortTitle": "万有引力宇宙广播",
        "title": "终极引力广播：万有引力号向宇宙公布三体母星坐标",
        "valueCharge": "-- ➔ ++",
        "totem": "📡 万有引力号天线阵列",
        "summary": "万有引力号与蓝色空间号在深空借四维空间战术优势摧毁押解水滴。在得知母星威慑失效后，全舰投票毅然决定启动超导引力波发射天线，将三体星系坐标向全宇宙进行无死角全频段广播，宣告两个世界同归于尽的丧钟敲响。",
        "quote": "“万有引力号发射引力波广播，坐标：三体星系。”",
        "characters": ["char_guan_yifan"]
    },
    {
        "id": "n19",
        "fabulaOrder": 19,
        "syuzhetOrder": 17,
        "eraIndex": 2,
        "timeLabel": "威慑后第1年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "澳洲迁徙智子囚笼",
        "title": "大低谷重临：智子屠杀反抗军迫使全人类流放澳洲荒原",
        "valueCharge": "+ ➔ --",
        "totem": "👘 智子和服与武士长刀",
        "summary": "智子以激光武器与机械人横扫地球各大城市，剥夺所有科技设施，限期将全球四十二亿人类驱赶至澳洲荒原集中居住。在断绝电力、粮食补给的极端困境下，智子冷酷宣称人类将退化为弱肉强食的人相食炼狱。",
        "quote": "“生存本来就是一种幸运，过去的地球上是如此，现在这个冷酷的宇宙中也如此。”",
        "characters": ["char_sophons", "char_cheng_xin"]
    },
    {
        "id": "n20",
        "fabulaOrder": 20,
        "syuzhetOrder": 20,
        "eraIndex": 2,
        "timeLabel": "广播纪元3年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "母星引爆光粒打击",
        "title": "光粒打击降临：三体母星三合星系遭未知神级文明毁灭",
        "valueCharge": "-- ➔ ++",
        "totem": "✨ 摧毁恒星的光粒",
        "summary": "引力波广播发出三年后，未知高级文明的光粒以接近光速轰击三体三合星主恒星，恒星爆发将三体母星彻底撕碎蒸发。三体第一、第二舰队残部向深空逃亡，智子关闭在地球的基地并撤离，黑暗森林的无情屠刀首次具象展现。",
        "quote": "“宇宙不是花园，黑暗森林才是真实的宇宙。”",
        "characters": ["char_sophons", "char_cheng_xin"]
    },
    {
        "id": "n21",
        "fabulaOrder": 21,
        "syuzhetOrder": 21,
        "eraIndex": 2,
        "timeLabel": "广播纪元7年",
        "lod": 2,
        "hostTrack": 2,
        "tracks": [0, 2],
        "shortTitle": "云端童话深奥隐喻",
        "title": "智子监视通话：云天明为程心讲述三个童话暗藏光速天机",
        "valueCharge": "- ➔ ++",
        "totem": "📖 针眼画师与三个童话",
        "summary": "三体舰队允许云天明与程心进行引力波视频通话。在智子严密监视下，云天明讲述了针眼画师、赫尔辛根默斯肯与无重量纸的三个童话，巧妙利用非对称隐喻将曲率驱动光速飞船与降低光速制造黑域防线的情报送达人类。",
        "quote": "“深水王子和露珠公主，把人画进画里，饕餮海与赫尔辛根默斯肯。”",
        "characters": ["char_yun_tianming", "char_cheng_xin", "char_sophons"]
    },
    {
        "id": "n22",
        "fabulaOrder": 22,
        "syuzhetOrder": 22,
        "eraIndex": 3,
        "timeLabel": "掩体纪元67年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "掩体工程木星背阳",
        "title": "巨行星掩蔽：全人类迁移至木星土星背阳面太空城",
        "valueCharge": "- ➔ +",
        "totem": "🪐 木星背阳面太空城",
        "summary": "人类误读童话以为无法逃避打击，决定倾全球之力实施掩体工程，在木星、土星、海王星等巨行星背阳面建设六十余座太空城，企图在太阳遭光粒引爆后凭借巨行星阻挡恒星风暴残存下来，自以为构筑了万全庇护所。",
        "quote": "“给岁月以文明，而不是给文明以岁月。”",
        "characters": ["char_cheng_xin"]
    },
    {
        "id": "n23",
        "fabulaOrder": 23,
        "syuzhetOrder": 23,
        "eraIndex": 3,
        "timeLabel": "掩体纪元67年",
        "lod": 2,
        "hostTrack": 2,
        "tracks": [0, 2],
        "shortTitle": "曲率抗争维德赴死",
        "title": "星环城反物质对峙：程心逼迫维德投降错失曲率生机",
        "valueCharge": "+ ➔ --",
        "totem": "⚡ 反物质飞船曲率残迹",
        "summary": "维德在星环城成功研制出曲率光速引擎飞船雏形，并配备反物质武装准备与联邦决一死战换取逃亡自由。程心从冬眠中苏醒，以不能引发人类内战为由命令维德投降。维德信守两百年前承诺交出武器，随即被判死刑烧死。",
        "quote": "“失去人性，失去很多；失去兽性，失去一切。”",
        "characters": ["char_thomas_wade", "char_cheng_xin"]
    },
    {
        "id": "n24",
        "fabulaOrder": 24,
        "syuzhetOrder": 25,
        "eraIndex": 3,
        "timeLabel": "掩体纪元67年",
        "lod": 3,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "冥王星旁守墓老人",
        "title": "文明终极刻石：两百岁罗辑在冥王星看守地球博物馆",
        "valueCharge": "o ➔ +",
        "totem": "🖼️ 冥王星蒙娜丽莎画像",
        "summary": "历经两个多世纪风雨的罗辑在冥王星担任地球文明博物馆馆长。面对即将到来的黑暗森林打击，人类发现任何电子或高科技载体都无法保留亿年，唯有将文字与《蒙娜丽莎》画像刻在坚固的岩石上，罗辑成为文明最后的守望者。",
        "quote": "“把字刻在石头上，这是唯一的办法。”",
        "characters": ["char_luo_ji", "char_cheng_xin"]
    },
    {
        "id": "n25",
        "fabulaOrder": 25,
        "syuzhetOrder": 24,
        "eraIndex": 3,
        "timeLabel": "掩体纪元67年",
        "lod": 2,
        "hostTrack": 0,
        "tracks": [0],
        "shortTitle": "歌者吟唱随手降维",
        "title": "种子母舰漫步：歌者清理死角坐标向太阳系抛掷二向箔",
        "valueCharge": "+ ➔ --",
        "totem": "📄 晶莹剔透的二向箔",
        "summary": "宇宙清道夫歌者在母体巡航中发现被广播的太阳系。注意到行星带拥有巨行星掩体死角，歌者判定常规光粒清理不够经济有效，顺手向母体申请了一块晶莹剔透的二向箔纸片，毫无波澜地抛向太阳系执行降维打击。",
        "quote": "“藏好自己，做好清理。”",
        "characters": ["char_singer"]
    },
    {
        "id": "n26",
        "fabulaOrder": 26,
        "syuzhetOrder": 26,
        "eraIndex": 3,
        "timeLabel": "掩体纪元68年",
        "lod": 1,
        "hostTrack": 0,
        "tracks": [0, 2],
        "shortTitle": "二维坍缩太阳墓碑",
        "title": "降维打击灭世：二向箔将太阳系彻底坍缩为巨幅画卷",
        "valueCharge": "++ ➔ --",
        "totem": "🎨 二维坍缩巨幅星空图",
        "summary": "二向箔接触太阳系空间后失衡爆发，三维空间以光速向二维跌落。木星、地球、太阳与全部太空城被不可逆地压平进没有厚度的平面画卷之中。程心与艾AA登上全太阳系仅存的曲率光速飞船星环号，在罗辑的目送下逃出生天。",
        "quote": "“整个太阳系像一朵在二维平面上盛开并凋零的花。”",
        "characters": ["char_cheng_xin", "char_luo_ji"]
    },
    {
        "id": "n27",
        "fabulaOrder": 27,
        "syuzhetOrder": 27,
        "eraIndex": 3,
        "timeLabel": "银河纪元409年",
        "lod": 2,
        "hostTrack": 2,
        "tracks": [2, 3],
        "shortTitle": "死线扩散错失沧海",
        "title": "蓝星死线扩散：程心与关一帆困入黑域跨越一千八百万年",
        "valueCharge": "+ ➔ --",
        "totem": "〰️ 扩散失控的光速死线",
        "summary": "程心飞抵云天明赠予的DX3906蓝星，与前来考察的关一帆重逢。此时云天明飞船抵达，但因穿梭机曲率扰动导致死线破裂急剧扩散，蓝星陷入光速极度缓慢的死线黑域。外界转瞬沧海桑田一千八百九十万年，两人与云天明永久错失。",
        "quote": "“这一千八百万年间，沧海变桑田，星系旋转，我们错过了彼此。”",
        "characters": ["char_cheng_xin", "char_guan_yifan", "char_yun_tianming"]
    },
    {
        "id": "n28",
        "fabulaOrder": 28,
        "syuzhetOrder": 28,
        "eraIndex": 3,
        "timeLabel": "时间尽头",
        "lod": 1,
        "hostTrack": 2,
        "tracks": [2],
        "shortTitle": "小宇宙中漂流归零",
        "title": "六四七号归零：响应宇宙归零号召交还质量留存生态球",
        "valueCharge": "-- ➔ ++",
        "totem": "🐟 小宇宙生态球与发光鱼",
        "summary": "程心与关一帆进入云天明留下的647号独立小宇宙，与智子安居度日。不久接收到宇宙归零者以一百五十万种语言发出的广播，呼吁所有小宇宙交还质量以促成大宇宙坍缩重生。程心主动搬出所有物质，仅留下一只生态球给未来的宇宙。",
        "quote": "“在这五公斤的宇宙里，几条小鱼在藻丛中游动，鱼尾巴剪碎了透过水面的阳光。”",
        "characters": ["char_cheng_xin", "char_guan_yifan", "char_sophons"]
    }
]

dataset = {
    "id": "three_body_trilogy",
    "title": "《三体》全三部：地球往事·黑暗森林·死神永生",
    "subtitle": "复调群像与动态分支时空图鉴 (SOP V3.0)",
    "topologyType": "git-polyphony",
    "defaultChronology": "fabula",
    "tracks": tracks,
    "eras": eras,
    "nodes": nodes,
    "characters": characters
}

# 1. Output story_data.json
json_path = WORK_DIR / "story_data.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(dataset, f, ensure_ascii=False, indent=2)
print(f"Generated story_data.json ({len(nodes)} nodes, {len(tracks)} tracks, {len(characters)} characters)")

# 2. Output plot_ledger.md
ledger_md = f"""# 《三体》全三部 中间态结构化剧情账本 (Canonical Plot Ledger)

> **规范版本**：SOP V3.0 全链路叙事工程化规范
> **拓扑模型**：Type C: 复调群像与动态分支拓扑 (`git-polyphony`)
> **叙事双轴**：客观发生序 (`fabulaOrder`) 与 原著出场序 (`syuzhetOrder`) 完全对齐并置

---

## 0. 叙事轨道设定 (Tracks)

| 轨道ID | 轨道名称 | 图标 | 主题色彩HEX | 生命周期机制 | 叙事维度与覆盖范围说明 |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 0 | 地球面壁威慑 | 🛡️ | `#38bdf8` | 主干基准母轨 | 涵盖汪淼纳米研究、罗辑面壁计划、引力波威慑建立、掩体工程与太阳系二维化终局。 |
| 1 | ETO降临监控 | 👁️ | `#ef4444` | 中途覆灭 (`terminateTracks`) | 涵盖叶文洁红岸基地、伊文斯审判日号巨轮、三体微观智子监控；在古筝行动节点彻底覆灭。 |
| 2 | 阶梯计划童话 | 📜 | `#a855f7` | 独立跨纪元支轨 | 涵盖程心PIA阶梯计划、云天明孤脑远征、三个隐喻童话传递、曲率飞船抗争直至647小宇宙。 |
| 3 | 星舰深渊文明 | 🚀 | `#10b981` | 动态分叉诞生 (`spawnTracks`) | 从地球军主轨分叉（章北海自然选择号叛逃），历经深空黑暗战役、四维空间魔戒遗迹与万有引力广播。 |

---

## 1. 全局人物与信物对齐注册表 (Entity Registry)

### 1.1 核心角色档案表 (Character Dossiers)

| 唯一ID (`char_id`) | 标准名称 | 英文/代号 | 所属阵营/代际 | 核心信物 (`Totem`) | 弧光起点 ➔ 弧光终点 | 生平定位与因果作用 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
"""

for cid, c in characters.items():
    ledger_md += f"| `{c['id']}` | **{c['name']}** | {c['en']} | {c['faction']} | {c['totem']} | {c['arc']} | {c['bio']} |\n"

ledger_md += """
### 1.2 关键信物与麦高芬流转表 (MacGuffins & Totems Tracker)

| 麦高芬信物名称 | 象征属性与功能 | 首次登场节拍 | 承载转移节点 | 终局状态与叙事结局 |
| :--- | :--- | :--- | :--- | :--- |
| **红岸巨型天线** | 绝望呼唤与暴露坐标 | Beat 01 (1971) | 叶文洁 ➔ 齐家屯 ➔ ETO遗址 | 废弃锈蚀，成为人类第一场危机之源 |
| **视网膜幽灵倒计时** | 微观维度的神迹恐吓 | Beat 02 (2007) | 智子 ➔ 汪淼视网膜 | 汪淼破除心魔后倒计时自行隐匿 |
| **飞刃纳米丝** | 宏观物理极限工程 | Beat 02 / 04 | 汪淼 ➔ 史强 ➔ 军方运河滑轮组 | 斩切审判日号缴获海量数据，奠定胜局 |
| **水滴探测器** | 强相互作用力冷酷几何 | Beat 13 (205) | 三体第一舰队 ➔ 太阳系前沿 | 撞碎两千战舰，后被四维空间魔戒反制摧毁 |
| **三体第一舰队** | 悬于人类头顶的达摩克利斯之剑 | Beat 01 / 13 | 4光年外航行 ➔ 奥尔特星云 | 遭万有引力广播坐标暴露后散落星海逃亡 |
| **引力波发射台** | 黑暗森林同归于尽威慑手柄 | Beat 16 (208) | 罗辑雪地手枪 ➔ 程心执剑交接 | 地球发射台全毁；万有引力号天线完成绝命广播 |
| **三个隐喻童话** | 无死角监控下的曲率生路 | Beat 21 (广纪7) | 云天明太空脑电 ➔ 程心与IDC委员会 | 人类解读出光速飞船与黑域密码，维德付诸实践 |
| **二向箔** | 神级文明的低维化清扫纸片 | Beat 25 (掩纪67) | 歌者种子飞船 ➔ 太阳系黄道面 | 将全太阳系永久压平进二维画卷 |
| **小宇宙生态球** | 献给宏观新宇宙的人性火种 | Beat 28 (时间尽头) | 云天明赠礼 ➔ 程心留在647小宇宙 | 五公斤质量承载生态鱼藻，等待宏观大宇宙归零 |

---

## 2. 按篇章/纪元划分的核事件流水账 (Chronological & Narrative Beat Sheet)

"""

era_names = [
    ("纪元 Ⅰ：黄金时代与危机纪元", "1969–201X · 地球往事", [n for n in nodes if n["eraIndex"] == 0]),
    ("纪元 Ⅱ：黑暗森林与威慑建立", "危机纪元末–威慑纪元 · 黑暗森林", [n for n in nodes if n["eraIndex"] == 1]),
    ("纪元 Ⅲ：威慑崩溃与广播纪元", "威慑后–广播纪元 · 死神永生(上)", [n for n in nodes if n["eraIndex"] == 2]),
    ("纪元 Ⅳ：掩体工程与宇宙归零", "掩体纪元–银河纪元–时间尽头 · 死神永生(下)", [n for n in nodes if n["eraIndex"] == 3])
]

for era_title, era_sub, era_nodes in era_names:
    ledger_md += f"### {era_title}（对应原著范围：{era_sub}）\n\n"
    for n in era_nodes:
        beat_num = n["id"].replace("n", "Beat ")
        chars_str = ", ".join([f"`{c}`" for c in n["characters"]])
        tracks_str = ", ".join([f"Track {t}" for t in n["tracks"]])
        lifecycle_notes = []
        if "terminateTracks" in n:
            for tt in n["terminateTracks"]:
                lifecycle_notes.append(f"【中途覆灭 Terminate: Track {tt['trackId']} ({tt.get('label', '')})】")
        if "spawnTracks" in n:
            for st in n["spawnTracks"]:
                lifecycle_notes.append(f"【分叉诞生 Spawn: Track {st['trackId']} 来自 Track {st['fromTrack']} ({st.get('label', '')})】")
        lifecycle_str = (" · " + " ".join(lifecycle_notes)) if lifecycle_notes else ""

        ledger_md += f"""* **[{beat_num}] {n['title']}**
  * **叙事序 (`syuzhetOrder`)**：{n['syuzhetOrder']} | **故事客观序 (`fabulaOrder`)**：{n['fabulaOrder']} | **LOD**：{n['lod']} ({"奇点级" if n['lod']==1 else "核事件级" if n['lod']==2 else "卫星级"})
  * **时间刻度**：{n['timeLabel']} | **胶囊短标题**：`{n['shortTitle']}`
  * **宿主轨道**：Track {n['hostTrack']} (参与轨道: [{tracks_str}]){lifecycle_str}
  * **核心动作与不可逆转折**：{n['summary']}
  * **价值负荷转换**：`{n['valueCharge']}`
  * **涉及人物 ID**：[{chars_str}]
  * **视觉信物**：{n['totem']}
  * **原著金句**：{n['quote']}

"""

ledger_path = WORK_DIR / "plot_ledger.md"
with open(ledger_path, "w", encoding="utf-8") as f:
    f.write(ledger_md)
print(f"Generated plot_ledger.md ({len(nodes)} beats across {len(eras)} eras)")
