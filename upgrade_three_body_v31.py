#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Upgrade Three-Body Trilogy dataset to SOP V3.1 Specification.
Injects:
1. Phase -1 Macro Blueprint & DIMENSION-5 Whole-Book Dossier (bookDossier)
2. Phase 0 Double-Track Chain-of-Density Chapter Stream (16 chapters, micro-prose 200-350 chars)
3. Structured Foreshadowing Tension Hooks (setup/payoff network)
4. Bidirectional Linking (node.chapterId <=> chapter.nodeIds)
"""

import json
from pathlib import Path

def get_v31_dossier():
    return {
        "controllingIdea": {
            "statement": "人类文明在宇宙冷酷的黑暗森林法则与降维灭绝打击下最终走向母星覆灭，但唯有超越个体生死与极端道德羁绊的理性火种与终极微光，才能在归零重生的宏大轮回中赋予时间以文明的意义。",
            "coreValue": "文明存续与人性微光 vs 宇宙黑暗森林法则与冷酷熵增",
            "causeMechanism": "在不可逆的时空尺度与维度战争中，以破除猜疑链的绝命威慑、曲率逃逸与小宇宙质量归还实现对文明宿命的终极超越"
        },
        "masterSynopsis": "《三体》三部曲是一部跨越一千八百九十万年的宇宙文明多轨编年史诗。动乱狂潮中叶文洁向宇宙发出第一声啼鸣，引来四光年外绝境中的三体舰队。在智子锁死基础科学的绝望阴云下，人类启动面壁计划，罗辑借杨冬墓前的顿悟参透宇宙社会学猜疑链，以手枪自指的雪地威慑逼退侵略者，开启半个世纪的威慑纪元。然而，人类社会的女性化与盲目道德推戴程心执剑，交接五十四秒即遭水滴突袭弃剑沦陷。万有引力号引发跨星际坐标广播导致三体母星覆灭，引来未知神级文明歌者随手抛掷二向箔，太阳系三维世界无可挽回地坍缩为一幅静止的二维巨画。程心与艾AA乘唯一的曲率光速飞船逃往云天明相赠的恒星DX3906，在光速黑域的死线扩张中错失千万年岁月。最终，程心与关一帆进入647号独立小宇宙，在收到宇宙归零广播后，毅然归还全部物质质量，仅留存一个装有一只生态小鱼的微型玻璃球，驶向大宇宙新生的未知未来。",
        "dialecticalThemes": [
            {
                "id": "theme_survival",
                "name": "生存与毁灭",
                "thesis": "文明以生存为第一需要，必须不择手段在冷酷宇宙中延续火种",
                "antithesis": "失去人性的纯粹生存将使文明沦为黑暗森林中毫无尊严的野兽",
                "color": "#f59e0b"
            },
            {
                "id": "theme_morality",
                "name": "理性与道德",
                "thesis": "绝对冷酷的终极理性是洞穿宇宙猜疑链与降维博弈的唯一武器",
                "antithesis": "人类基于爱与母性的原始道德直觉，在不可逆的毁灭前屡次断送生机",
                "color": "#ef4444"
            },
            {
                "id": "theme_cosmic_law",
                "name": "规律与神性",
                "thesis": "物理规律是宇宙文明在百亿年星际战争中被武器化改造的残缺遗迹",
                "antithesis": "在维度蜷缩与光速暴跌的宏大悲歌中，生命依然保留对宇宙归零重生的终极向往",
                "color": "#38bdf8"
            },
            {
                "id": "theme_entropy",
                "name": "时间与执念",
                "thesis": "给岁月以文明，而不是给文明以岁月；纵使沧海桑田亦要在冥王星刻石留痕",
                "antithesis": "在一千八百九十万年的漫长时间深渊面前，任何个体的爱恨与文明誓言皆化作微尘",
                "color": "#a855f7"
            }
        ],
        "historicalContext": "《三体》创作于中国科技实力与全球影响力全面崛起的21世纪初。刘慈欣借由宏大的宇宙社会学模型，深刻折射了冷战时期核均势威慑（MAD）、现代地缘政治猜疑链以及后冷战时代人类面对环境熵增与技术奇点时的集体焦虑。作品既承袭了黄金时代硬科幻对物理宇宙宏大崇高感的极致追求，又融入了东方文明在动乱与苦难中锤炼出的深邃生存哲学。",
        "narrativePoetics": {
            "structureRationale": "选用 Git 复调分支与多轨交织拓扑（git-polyphony），旨在全景容纳地球面壁威慑、ETO降临监控、阶梯计划童话、星舰深渊文明与宇宙黑暗森林 5 条宏大叙事轨道，直观展现不同势力在跨越近两千万年时空中的诞生、合流与湮灭。",
            "perspectiveAndVoice": "全景冷峻的全知俯瞰与第一人称深度聚焦交替辉映。通过叶文洁、汪淼、史强、罗辑、章北海、程心、托马斯·维德乃至歌者的多视点切换，既保留了个体面对命运绞杀时的剧烈战栗，又赋予整个宇宙史诗以冰冷神圣的编年史质感。",
            "symbolicNetwork": [
                {
                    "totem": "📡 红岸巨大抛物面天线",
                    "literalMeaning": "大兴安岭雷达峰顶军用监听与微波发射天线",
                    "symbolicMeaning": "人类对宇宙彼岸不可测力量的盲目召唤与救赎悲歌"
                },
                {
                    "totem": "🎱 撞乱的台球",
                    "literalMeaning": "丁仪在地下室向汪淼展示的弹性碰撞实验道具",
                    "symbolicMeaning": "微观守恒定律的失效与人类科学认知圣殿的轰然倒塌"
                },
                {
                    "totem": "🔫 绝命对决的手枪",
                    "literalMeaning": "罗辑在杨冬墓前自指心脏的雪地对决武器",
                    "symbolicMeaning": "黑暗森林终极恐怖威慑，以自我毁灭为代价建立的脆弱和平"
                },
                {
                    "totem": "📜 晶莹剔透的二向箔",
                    "literalMeaning": "歌者与神级文明清理微小死角的低维武器薄膜",
                    "symbolicMeaning": "极度技术代差下的冷酷降维打击，物理规律武器化的终极形态"
                },
                {
                    "totem": "🐟 玻璃小鱼生态球",
                    "literalMeaning": "程心与关一帆在647号小宇宙大厅遗留的微型生态球",
                    "symbolicMeaning": "历经沧海桑田与宇宙劫难后，生命对大宇宙春天永不磨灭的温存守望"
                }
            ]
        },
        "archetypalConstellation": "人物星系构成了经典的剧作学对抗矩阵：罗辑作为‘反讽先知’，从浪荡不羁的冷漠学者蜕变为孤胆执剑五十四年的文明守墓人；程心作为‘母性圣母’原型，其绝对善良的悲剧缺陷（Hamartia）在冷酷宇宙法则中屡屡成为葬送文明生机的推手；托马斯·维德则为绝对冷酷的‘普罗米修斯/马基雅维利式救赎者’，坚守‘失去兽性失去一切’的生存铁律；章北海展现了东方士大夫隐忍至极的逃亡智慧，于寂静深空中为人类文明孕育出全新的星舰火种。",
        "contemporaryValue": "作品对当代技术爆炸、AI治理、全球地缘博弈与星际生存探索提供了震撼的心智模型。它警示人类：在向未知前沿狂飙突进的同时，既要防范因傲慢引发的技术异化，也要深刻审视人类在极端危机面前理性与伦理道德的深层撕裂。",
        "readingGuide": {
            "targetAudience": "硬科幻文学爱好者、宏大叙事剧作创作者、宇宙哲学与社会学研究者",
            "keyPitfallsToAvoid": [
                "避免以非黑即白的扁平道德标准审判程心或维德，应从社会学博弈与群体选择的必然性审视其悲剧动因",
                "注意区分原著倒叙时序（Syuzhet）与客观宇宙年表（Fabula），叶文洁红岸岁月在危机初期的插叙具备强因果回响",
                "密切关注跨卷伏笔的草蛇灰线，阶梯计划、无工质推进与童话隐喻构成了贯穿三部曲的救赎之链"
            ],
            "recommendedReadingPacing": "建议分为四幕递进阅读：第一卷以汪淼的悬疑侦探视角切入；第二卷沉浸于四位面壁者与章北海的深谋远虑；第三卷体验宏大时空尺度下的哲学震撼与维度悲歌。"
        }
    }

def get_v31_chapters():
    return [
        {
            "id": "ch_01",
            "volumeOrAct": "Vol. Ⅰ 地球往事",
            "chapterIndex": 1,
            "title": "疯狂风暴与红岸幽影",
            "chronotopes": [
                {
                    "timeSpan": "1967–1971年",
                    "spatialAnchor": "清华附中操场 / 大兴安岭重刑林场 / 雷达峰红岸天线",
                    "focalization": "第三人称内聚焦 · 叶文洁"
                }
            ],
            "proseStory": "动乱的狂风撕碎了理性的尊严。清华附中批斗台上，理论物理学大师叶哲泰在红卫兵的皮带皮靴下坚守真理直至倒地气绝，台下亲眼目睹这一惨剧的叶文洁，精神支柱在血色黄昏中彻底崩塌。流放至大兴安岭寒夜林场后，记者白沐霖的背叛构陷更如致命重击，将身陷绝境死牢的她推向人间炼狱。然而命运在此陡然转向，军工总工杨卫宁顶住滔天政治压力，破例将其引渡至耸入云端的大兴安岭雷达峰。直升机引擎轰鸣声中，叶文洁踏入高耸入云的巨型天线阴影，在绝密国防工程深处，亲手推开直面未知星海的宿命之门。",
            "valueChargeShift": "+ ➔ --",
            "activeThemes": ["theme_morality", "theme_survival"],
            "keyQuote": "“上帝是个虚构的幻影，但物理学的定律是真实的！”",
            "hooks": [
                {
                    "hookId": "hk_red_coast_secret",
                    "type": "setup",
                    "description": "杨卫宁破例引荐叶文洁进入红岸基地接触国防绝密，埋下日后利用外星力量救赎人类的宿命种子"
                }
            ],
            "nodeIds": ["n01", "n02", "n03"]
        },
        {
            "id": "ch_02",
            "volumeOrAct": "Vol. Ⅰ 地球往事",
            "chapterIndex": 2,
            "title": "恒星火炬与灭顶初电",
            "chronotopes": [
                {
                    "timeSpan": "1971–1982年",
                    "spatialAnchor": "红岸基地主控室 / 悬崖绝壁检修缆",
                    "focalization": "第三人称内聚焦 · 叶文洁"
                }
            ],
            "proseStory": "在枯燥繁复的太阳辐射数据监测中，叶文洁敏锐捕捉到了日凌电离层能量暴涨的反常跃迁，惊异地破解了太阳对微弱电波具备上亿倍镜像放大的物理天机。人类终于掌握了向银河深处点燃星际火炬的超级权杖。八年孤寂守候的严冬深夜，监听终端突兀跳出三体世界1379号和平主义监听员的绝命警告：“不要回答！回答后你们的世界将被占领！”然而对人类文明劣根性已完全丧失信心的叶文洁没有片刻迟疑，决然按下发射主控电钮，向浩瀚死寂的宇宙发出了“请到这里来吧”的绝命引渡。为永远守死天机，她在悬崖检修时冷酷斩断安全绳，将杨卫宁与雷志成双双坠入深渊。",
            "valueChargeShift": "- ➔ --",
            "activeThemes": ["theme_survival", "theme_morality", "theme_cosmic_law"],
            "keyQuote": "“到这里来吧，我将帮助你们获得这个世界，我的文明已无力解决自己的问题。”",
            "hooks": [
                {
                    "hookId": "hk_sun_amplifier",
                    "type": "setup",
                    "description": "叶文洁发现太阳电离层对无线电波具备上亿倍镜像放大效应，奠定跨恒星广播能力"
                },
                {
                    "hookId": "hk_first_message",
                    "type": "setup",
                    "description": "叶文洁无视1379号监听员警告按下发射按钮招引三体舰队降临"
                }
            ],
            "nodeIds": ["n04", "n05", "n06"]
        },
        {
            "id": "ch_03",
            "volumeOrAct": "Vol. Ⅰ 地球往事",
            "chapterIndex": 3,
            "title": "荒滩盟誓与巨轮暗影",
            "chronotopes": [
                {
                    "timeSpan": "1980年代–2000年代初",
                    "spatialAnchor": "西北荒漠植树荒滩 / 巴拿马大西洋海域“审判日”号",
                    "focalization": "第三人称全知视角"
                }
            ],
            "proseStory": "离开红岸基地的叶文洁在黄河荒凉的干涸滩涂偶遇跨国石油巨鳄之子麦克·伊文斯。两位在不同文化语境中对人类自毁本能感到深重悲悯的灵魂产生剧烈共鸣，伊文斯誓言拯救濒临灭绝的野生褐颈燕，却目睹人类推土机残暴碾碎自然生态。在伊文斯万念俱灰之际，叶文洁向其道出了红岸发射外星信号的终极秘密。伊文斯斥巨资打造六万吨巨轮“审判日”号，在公海上架设第二红岸通信天线直接与三体主建立双向联络，并推戴叶文洁为精神统帅，地球三体组织ETO由此建立，将背叛全人类的狂热火种散播至全球精英网络。",
            "valueChargeShift": "- ➔ --",
            "activeThemes": ["theme_survival", "theme_morality"],
            "keyQuote": "“人类不配拥有地球，请主降临，毁灭我们。”",
            "hooks": [
                {
                    "hookId": "hk_eto_establishment",
                    "type": "setup",
                    "description": "叶文洁与伊文斯联合建立地球三体运动ETO与第二红岸巨轮审判日号"
                }
            ],
            "nodeIds": ["n07", "n08"]
        },
        {
            "id": "ch_04",
            "volumeOrAct": "Vol. Ⅰ 地球往事",
            "chapterIndex": 4,
            "title": "幽灵倒计与虚妄天机",
            "chronotopes": [
                {
                    "timeSpan": "2007年夏",
                    "spatialAnchor": "国家纳米中心 / 理论物理地下实验室 / 三体游戏虚拟世界",
                    "focalization": "第三人称内聚焦 · 汪淼"
                }
            ],
            "proseStory": "良湘高能加速器旁，理论物理学界的天才杨冬留下“物理学不存在了”的遗言服毒自尽，拉开全球顶尖科学家神秘自杀潮的惊悚序幕。丁仪在地下室用台球撞击向纳米科学家汪淼直观演示微观规律的混沌无序，宣告千百年来人类仰赖的客观物理定律已轰然瓦解。紧接着，幽灵般的冷光倒计时诡异烙印在汪淼视网膜上，申玉菲更以神迹般的宇宙微波背景辐射闪烁对其施加精神重压。在反恐刑警史强的激将下，汪淼穿上V装具潜入神秘的《三体》网游，目睹金字塔下脱水与浸泡的文明更迭，联手数学奇才魏成以天体力学推演，终在三星混沌无解的数学死刑判决中，惊骇窥破了三体星系不断毁灭重生的残酷真相。",
            "valueChargeShift": "+ ➔ --",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“物理学不存在了，一切都只是农场主撒下的火鸡饵料。”",
            "hooks": [
                {
                    "hookId": "hk_droplet_nature",
                    "type": "setup",
                    "description": "丁仪台球实验证明微观不变性破坏，物理学基石在神级文明面前崩溃"
                },
                {
                    "hookId": "hk_ghost_countdown",
                    "type": "setup",
                    "description": "汪淼视网膜幽灵倒计时与宇宙闪烁，引出三体微观智子封锁"
                }
            ],
            "nodeIds": ["n09", "n10", "n11", "n12", "n13"]
        },
        {
            "id": "ch_05",
            "volumeOrAct": "Vol. Ⅰ 地球往事",
            "chapterIndex": 5,
            "title": "古筝裂舰与虫子誓言",
            "chronotopes": [
                {
                    "timeSpan": "2007年秋",
                    "spatialAnchor": "通州化工厂废墟 / 巴拿马运河盖拉德水道 / 华北麦田",
                    "focalization": "第三人称内聚焦 · 史强 & 汪淼"
                }
            ],
            "proseStory": "通州化工厂废弃车间内，特警突袭缴获自制战术核弹，身居幕后的ETO最高统帅叶文洁从阴影中缓步走出，平息内讧并从容受俘。在巴拿马运河狭窄的盖拉德水道两岸，史强与汪淼布下由纳米“飞刃”丝编织的死亡竖琴，当庞大的“审判日”号巨轮悄然驶过，无坚不摧的微观超导丝瞬间将六万吨钢壳与伊文斯整齐切成千百层薄片，二十八万吉字节的三体通信绝密硬盘被完好缴获。智子微观二维展开的惊天真相被破译：两个被蚀刻成集成电路的超维度质子已潜伏地球，彻底锁死了人类基础物理进步的命门，并在视网膜打出冷酷判词——“你们是虫子”。绝望窒息的浓重阴云下，史强带着汪淼与丁仪驱车直奔华北麦田，将烈酒倾洒在遮天蔽日的飞蝗狂潮之中，发出振聋发聩的怒吼：虫子从诞生至今，从未被真正消灭过！",
            "valueChargeShift": "-- ➔ +",
            "activeThemes": ["theme_survival", "theme_morality"],
            "keyQuote": "“虫子从来就没有被真正战胜过！”",
            "hooks": [
                {
                    "hookId": "hk_first_message_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_first_message",
                    "description": "叶文洁统帅身份在化工厂被捕时彻底坐实，揭开三十年前向三体发送第一声啼鸣的因果"
                },
                {
                    "hookId": "hk_eto_establishment_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_eto_establishment",
                    "description": "审判日号在巴拿马运河被纳米飞刃切碎，伊文斯身亡，缴获全部三体绝密通信数据"
                },
                {
                    "hookId": "hk_sophon_lock",
                    "type": "setup",
                    "description": "智子二维展开锁死地球高能物理，宣告人类是虫子"
                }
            ],
            "nodeIds": ["n14", "n15", "n16", "n17"]
        },
        {
            "id": "ch_06",
            "volumeOrAct": "Vol. Ⅱ 黑暗森林",
            "chapterIndex": 6,
            "title": "墓前公理与面壁权杖",
            "chronotopes": [
                {
                    "timeSpan": "危机纪元3年",
                    "spatialAnchor": "杨冬公墓白桦林 / 联合国总部大会堂",
                    "focalization": "第三人称内聚焦 · 罗辑"
                }
            ],
            "proseStory": "落叶纷飞的深秋公墓前，叶文洁久久凝视着女儿杨冬的冰冷墓碑，在偶遇吊唁的荒诞学者罗辑时，意味深长地吐露了宇宙社会学的两项不移公理：生存是文明的第一需要，文明不断增长扩张但物质总量恒定，并叮嘱他深思猜疑链与技术爆炸的几何级跃迁。这几句看似随意的低语，在三体世界引发滔天惊恐，智子当即下达全人类唯独针对罗辑一人的必杀绝杀令。与此同时，身患肺癌晚期的孤僻青年云天明获得巨额意外馈赠，在安乐死前夕将所有资产匿名折换为恒星DX3906的所有权赠予同窗程心。联合国大会堂内，面对不可战胜的三体透明思维，最高防务机构正式启动面壁计划，授予四位面壁者动用全人类资源的绝对特权。",
            "valueChargeShift": "0 ➔ +",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“生存是文明的第一需要；文明不断增长和扩张，但宇宙中的物质总量保持不变。”",
            "hooks": [
                {
                    "hookId": "hk_cosmic_sociology",
                    "type": "setup",
                    "description": "叶文洁在杨冬墓前向罗辑点播宇宙社会学公理与猜疑链，成为挽救全人类的唯一伏线"
                },
                {
                    "hookId": "hk_dx3906_star",
                    "type": "setup",
                    "description": "身患绝症的云天明匿名倾囊买下恒星DX3906赠予程心"
                }
            ],
            "nodeIds": ["n18", "n19", "n20"]
        },
        {
            "id": "ch_07",
            "volumeOrAct": "Vol. Ⅱ 黑暗森林",
            "chapterIndex": 7,
            "title": "幽灵破壁与深空陨石",
            "chronotopes": [
                {
                    "timeSpan": "危机纪元8–12年",
                    "spatialAnchor": "泰勒庄园池塘 / 太空军近地轨道基地 / 希恩斯神经脑科学实验室",
                    "focalization": "第三人称全知视角"
                }
            ],
            "proseStory": "在智子全天候天眼监控下，ETO破壁人如同死神阴魂不散地降临在面壁者身旁。首位面壁者泰勒的宏原子量子幽灵舰队梦境被当面无情撕碎，绝望的将军在罗辑庄园池塘旁吞枪自戕；拉美硬汉雷迪亚兹企图引爆水星同归于尽绑架太阳系的狂想被破壁人识破后，遭母国民众暴怒的碎石雨当场砸死；脑科学家希恩斯表面上研制提升必胜信心的思想钢印机，暗中却改动神经元突触植入绝对失败主义，终被身为破壁人的妻子山杉惠子当场剥离伪装。唯有隐忍至深的太空军政委章北海，伪装成最狂热的胜利主义者，在深空漫步中巧借太空陨石雨将顽固阻挠核聚变工质推进的老航天专家全数暗杀，以冰冷铁血的手腕为人类星舰文明的未来生生劈开生路。",
            "valueChargeShift": "+ ➔ --",
            "activeThemes": ["theme_survival", "theme_morality"],
            "keyQuote": "“主不在乎。”",
            "hooks": [
                {
                    "hookId": "hk_zhang_beihai_escape",
                    "type": "setup",
                    "description": "章北海利用陨石雨暗杀老派化学航天专家，为无工质核聚变星舰扫清道路并立下逃亡决意"
                },
                {
                    "hookId": "hk_steel_stamp",
                    "type": "setup",
                    "description": "希恩斯思想钢印机潜伏信念逆转开关，暗中播下失败主义逃亡种子"
                }
            ],
            "nodeIds": ["n21", "n22", "n23", "n24"]
        },
        {
            "id": "ch_08",
            "volumeOrAct": "Vol. Ⅱ 黑暗森林",
            "chapterIndex": 8,
            "title": "恒星咒语与大低谷劫",
            "chronotopes": [
                {
                    "timeSpan": "危机纪元20–80年",
                    "spatialAnchor": "雪山静谧庄园 / 亚洲航天深空发射井 / 地下避难地底深渊",
                    "focalization": "第三人称内聚焦 · 罗辑"
                }
            ],
            "proseStory": "无心拯救人类的罗辑凭借面壁者的免检特权，在雪山环抱的静谧庄园中寻得虚幻梦中情人庄颜并诞下骨肉。然而在遭遇三体智子操控基因病毒的险恶暗杀后，重压之下的罗辑终于领悟了叶文洁墓前公理的深意：宇宙即是一座危机四伏的猎场。他动用太阳增益天线，向距离地球五十光年的恒星187J3X1发射了一道包含三幅图形的未知“咒语”，随后因身中致命生化病毒陷入长达近两百年的冬眠。在此期间，盲目转入战时管制的地球经济全面崩溃，生态灾难与全球大饥荒让人口从八十亿断崖跌至三十亿，人类在尸横遍野的“大低谷”深渊中痛苦挣扎，方才在“给岁月以文明”的人性觉醒中迎来第二次文艺复兴。",
            "valueChargeShift": "0 ➔ -",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“我给五十一光年外的恒星下了一道无解的咒语。”",
            "hooks": [
                {
                    "hookId": "hk_sun_amplifier_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_sun_amplifier",
                    "description": "罗辑利用叶文洁三十年前发现的太阳电离层增益放大，向深空恒星187J3X1发出不可逆的坐标咒语"
                },
                {
                    "hookId": "hk_star_curse",
                    "type": "setup",
                    "description": "187J3X1恒星咒语发射，等待半个世纪后的黑暗森林狙杀验证"
                }
            ],
            "nodeIds": ["n25", "n26", "n27"]
        },
        {
            "id": "ch_09",
            "volumeOrAct": "Vol. Ⅱ 黑暗森林",
            "chapterIndex": 9,
            "title": "两千飞舰与水滴狂屠",
            "chronotopes": [
                {
                    "timeSpan": "危机纪元205年",
                    "spatialAnchor": "地下发光森林城市 / 木星基地恒星舰队队列 / 柯伊伯带深空边缘",
                    "focalization": "第三人称内聚焦 · 章北海 & 丁仪"
                }
            ],
            "proseStory": "两百年后苏醒的罗辑目睹了令人目眩神迷的地下发光森林都市与太空电梯，人类坐拥两千艘由可控核聚变驱动的宏伟恒星战舰，沉醉在战无不胜的技术狂妄之中。唯有同为苏醒者的章北海在接管万米巨舰“自然选择”号指挥权的第一时间，冷峻识破了人类虚妄的胜局，毫不犹豫剥夺全舰控制权按下“前进四”，全速逃向太阳系边缘。柯伊伯带外，人类两千战舰排成傲慢的密集阵列迎接受降。老迈的丁仪乘穿梭机第一位登上三体水滴探测器，在显微镜下抚摸其绝对光滑无隙的反射镜面时，惊恐洞悉了强相互作用力将原子核死死钉住的绝对神级物理鸿沟。绝望的逃亡呼喊瞬间被水滴超高热光吞没，水滴化作死神光梭在几十分钟内如穿朽木般洞穿并蒸发了两千艘人类主力巨舰。而在孤寂深空边缘，五艘逃亡战舰在资源匮乏的死局中被迫打响次声波氢弹自残的“黑暗战役”，章北海坦然饮弹陨落，冰冷残酷的全新星舰文明由此浴血诞生。",
            "valueChargeShift": "++ ➔ --",
            "activeThemes": ["theme_survival", "theme_cosmic_law"],
            "keyQuote": "“傻孩子们，快跑啊！这不是外交信使，这是死神！”",
            "hooks": [
                {
                    "hookId": "hk_droplet_nature_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_droplet_nature",
                    "description": "丁仪抚摸水滴镜面验证强相互作用力微观严密，发出绝命警告后与舰队同归于尽"
                },
                {
                    "hookId": "hk_zhang_beihai_escape_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_zhang_beihai_escape",
                    "description": "章北海按下自然选择号前进四全速逃逸，在深空黑暗战役中催生独立星舰文明"
                }
            ],
            "nodeIds": ["n28", "n29", "n30", "n31", "n32"]
        },
        {
            "id": "ch_10",
            "volumeOrAct": "Vol. Ⅱ 黑暗森林",
            "chapterIndex": 10,
            "title": "咒语应验与雪地执剑",
            "chronotopes": [
                {
                    "timeSpan": "危机纪元208年",
                    "spatialAnchor": "杨冬墓地残雪荒丘 / 太阳系外层雪工程轨道",
                    "focalization": "第三人称内聚焦 · 罗辑"
                }
            ],
            "proseStory": "舰队覆灭的末日惊雷让全人类从自大的神坛重重跌落，水滴封死太阳无线电增益通道，地球陷入彻底绝望。此时深空天文台震撼观测到，两百年前罗辑发射“咒语”的恒星187J3X1早已被一颗未知光粒以近光速贯穿并彻底引爆摧毁，黑暗森林的残酷法则化作不可辩驳的冷血事实！被奉为救世主复又被唾弃为骗子的罗辑，在被剥夺一切特权后，孤身一人在杨冬墓旁挖土掘墓。寒风暴雪呼啸中，破旧冬衣下罗辑缓缓掏出手枪对准自己的心脏，平缓的声音通过胸口的心跳感应手环直通太阳系引力波雪工程阵列：“我对三体世界说话。”只要他心跳骤停，三体母星坐标将立刻响彻全银河！水滴急刹转向，三体舰队被迫全线撤退，一个凡人以一己之躯缔造了长达半世纪的威慑纪元。",
            "valueChargeShift": "-- ➔ ++",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“我对三体世界说话：如果我死了，摇篮系统的维持信号就会中断，向全宇宙广播三体母星的坐标。”",
            "hooks": [
                {
                    "hookId": "hk_star_curse_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_star_curse",
                    "description": "恒星187J3X1被未知神级文明光粒精准轰碎，黑暗森林法则被铁证坐实"
                },
                {
                    "hookId": "hk_cosmic_sociology_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_cosmic_sociology",
                    "description": "罗辑在杨冬墓前孤胆手枪自指逼退三体舰队，黑暗森林威慑正式建立"
                },
                {
                    "hookId": "hk_universe_broadcast",
                    "type": "setup",
                    "description": "雪地引力波广播机制确立，为日后三体坐标公布埋下引线"
                }
            ],
            "nodeIds": ["n33", "n34"]
        },
        {
            "id": "ch_11",
            "volumeOrAct": "Vol. Ⅲ 威慑与广播",
            "chapterIndex": 11,
            "title": "阶梯孤脑与剑柄交接",
            "chronotopes": [
                {
                    "timeSpan": "威慑纪元61年",
                    "spatialAnchor": "联合国PIA情报局 / 执剑人地下绝密地堡",
                    "focalization": "第三人称内聚焦 · 程心"
                }
            ],
            "proseStory": "回溯危机初年，PIA局长托马斯·维德以“只送大脑”的骇人方案推行阶梯计划，程心亲手将暗恋自己的云天明活体大脑送入浩瀚深空，飞向三体第一舰队。半个世纪过去，在引力波威慑守护下，人类社会享受着由智子和服茶道粉饰的虚假和平，文化整体走向柔弱女性化与极端人道主义，对守护人类五十四载、白发苍苍如同石雕的守护者罗辑产生嫌恶与恐惧。程心苏醒后被全人类如圣母般推戴为新任执剑人，维德在街头开枪试图刺杀以夺取执剑资格却功亏一篑。在地底深井交接仪式上，程心微颤的双手刚接过掌控全人类同归于尽生死的引爆把柄，静默蛰伏已久的水滴便自柯伊伯带暴起奇袭。程心无法下达毁灭两大星系的绝杀令，在交接仅仅五十四秒内，地球全部引力波天线被水滴彻底击碎，世界在圣母的慈悲中瞬间沦陷。",
            "valueChargeShift": "+ ➔ --",
            "activeThemes": ["theme_morality", "theme_survival"],
            "keyQuote": "“在这场长达五十四年的对决中，罗辑像一座永恒的雕像；而在接过剑柄的第五十四秒，人类就失去了世界。”",
            "hooks": [
                {
                    "hookId": "hk_brain_expedition",
                    "type": "setup",
                    "description": "维德主持阶梯计划发射云天明活体大脑，程心亲手送走挚友"
                },
                {
                    "hookId": "hk_wade_advance",
                    "type": "setup",
                    "description": "维德在威慑末期开枪狙杀程心争夺执剑人未遂，展现极端决绝意志"
                },
                {
                    "hookId": "hk_swordholder_collapse",
                    "type": "setup",
                    "description": "程心接任执剑人仅五十四秒因无法承受同归于尽弃剑，三体水滴奇袭彻底毁坏广播系统"
                }
            ],
            "nodeIds": ["n35", "n36", "n37", "n38"]
        },
        {
            "id": "ch_12",
            "volumeOrAct": "Vol. Ⅲ 威慑与广播",
            "chapterIndex": 12,
            "title": "澳洲饥荒与魔戒残骸",
            "chronotopes": [
                {
                    "timeSpan": "威慑纪元末期–广播纪元初",
                    "spatialAnchor": "澳洲荒原铁丝网收容所 / 万有引力号战舰四维空间翘曲泡",
                    "focalization": "第三人称内聚焦 · 关一帆"
                }
            ],
            "proseStory": "威慑破灭后，智子撕去温婉和服的面具展露嗜血獠牙，勒令全球四十亿人类在一年内限期强行迁入澳洲大陆贫瘠荒原，断水断电，冷酷宣告：“粮食？你们周围不都是粮食吗？”人间沦为易子而食的人间地狱。而在距离太阳系深远的深空，执行追击任务的人类“万有引力”号与被追击的“蓝色空间”号双双意外跌入四维空间翘曲碎片。年轻的随舰物理学家关一帆在无边无际的高维超现实空间中，亲眼目睹了神级文明遗留的墓碑——自称“魔戒”的环状金属遗迹。关一帆震撼领悟到，宏大宇宙并非生来便是三维，而是无数神级文明在旷日持久的星际大战中将维度武器化，致使高维海洋彻底干涸跌落的残破废墟。",
            "valueChargeShift": "-- ➔ +",
            "activeThemes": ["theme_survival", "theme_cosmic_law"],
            "keyQuote": "“生存本来就是一种幸运，过去的地球是如此，现在的这个冷酷宇宙也是如此。”",
            "hooks": [
                {
                    "hookId": "hk_four_dimension_ring",
                    "type": "setup",
                    "description": "万有引力号与蓝色空间号跌入四维碎片目睹墓碑魔戒，揭晓维度战争与宇宙海洋干涸天机"
                }
            ],
            "nodeIds": ["n39", "n40"]
        },
        {
            "id": "ch_13",
            "volumeOrAct": "Vol. Ⅲ 威慑与广播",
            "chapterIndex": 13,
            "title": "星际绝响与童话天机",
            "chronotopes": [
                {
                    "timeSpan": "广播纪元元年–7年",
                    "spatialAnchor": "蓝色空间号舰桥 / 拉格朗日点智子全息通话室",
                    "focalization": "第三人称内聚焦 · 程心"
                }
            ],
            "proseStory": "在四维空间神级优势协助下，“蓝色空间”号陆战队轻易摧毁了两枚三体水滴，并联手“万有引力”号全体官兵经民主公投，决然引爆船载引力波天线，将三体母星坐标彻底广播至全银河！三体舰队狼狈掉头仓皇逃窜，澳洲集中营的人类劫后余生。数年后，一道来自未知神级文明的近光速光粒精准贯穿三体三星系统，三颗太阳相继化作狂暴超新星将三体母星彻底蒸发为死寂尘埃。在此绝境关头，漂泊在三体远征舰队深处的云天明通过智子全息屏，与程心展开严密监控下的跨星际连线。云天明讲述了关于针眼画师、无重量纸船与深水王子的三个怪诞童话，以精妙绝伦的隐喻将曲率驱动光速航行与将太阳系化为黑域的安全声明玄机，深深刻入人类最后的希望之中。",
            "valueChargeShift": "++ ➔ +",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“三个童话里，藏着光速与生死的终极救赎。”",
            "hooks": [
                {
                    "hookId": "hk_universe_broadcast_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_universe_broadcast",
                    "description": "蓝色空间号利用四维空间摧毁水滴并协助万有引力号引爆引力波天线，广播三体母星坐标"
                },
                {
                    "hookId": "hk_brain_expedition_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_brain_expedition",
                    "description": "云天明在深入三体母舰多年后以绝密童话向程心传递曲率航行与降维打击玄机"
                },
                {
                    "hookId": "hk_curvature_engine",
                    "type": "setup",
                    "description": "童话中无重量纸船与折伞隐喻曲率光速引擎与安全声明黑域"
                }
            ],
            "nodeIds": ["n41", "n42", "n43"]
        },
        {
            "id": "ch_14",
            "volumeOrAct": "Vol. Ⅳ 掩体与归零",
            "chapterIndex": 14,
            "title": "掩体迷梦与曲率死誓",
            "chronotopes": [
                {
                    "timeSpan": "掩体纪元元年–67年",
                    "spatialAnchor": "木星背阳面太空城 / 冥王星地下博物馆 / 星环太空城",
                    "focalization": "第三人称内聚焦 · 程心"
                }
            ],
            "proseStory": "误判宇宙打击形式的人类将全文明迁入木星与土星背阳面的巨型太空城，构筑起避开光粒爆发的“掩体工程”。程心将庞大的星环集团全权托付给刑满释放的托马斯·维德，后者暗中研制出曲率光速引擎原型。当太阳系联邦政府以禁止逃亡主义为由派遣舰队封锁星环城时，维德手握反物质湮灭弹誓死一搏，唤醒程心决断。然而程心再次以不愿看到人类相残为由，命令维德缴械投降。维德凝视程心，最终信守诺言交出武器，坦然走上反物质死刑场，人类自断了曲率逃逸的唯一生机。已逾两百岁高龄的罗辑在严寒死寂的冥王星地下看守着全人类最后的艺术博物馆，手持工兵铲在一座座雕像前默默守墓，为注定覆灭的文明刻石留痕。",
            "valueChargeShift": "0 ➔ --",
            "activeThemes": ["theme_morality", "theme_entropy"],
            "keyQuote": "“失去人性，失去很多；失去兽性，失去一切。”",
            "hooks": [
                {
                    "hookId": "hk_wade_advance_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_wade_advance",
                    "description": "星环城对峙中程心再次选择放弃抵抗逼降维德，人类错失曲率光速拯救的最佳窗口"
                },
                {
                    "hookId": "hk_curvature_engine_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_curvature_engine",
                    "description": "维德星环集团秘密研制出唯一曲率驱动飞船星环号"
                }
            ],
            "nodeIds": ["n44", "n45", "n46"]
        },
        {
            "id": "ch_15",
            "volumeOrAct": "Vol. Ⅳ 掩体与归零",
            "chapterIndex": 15,
            "title": "歌者随掷与巨画坍缩",
            "chronotopes": [
                {
                    "timeSpan": "掩体纪元67–68年",
                    "spatialAnchor": "未知母舰清理站 / 冥王星轨道星环号飞船",
                    "focalization": "第三人称全知视角 · 歌者 & 程心"
                }
            ],
            "proseStory": "在漫步于星河边缘的未知神级母舰上，卑微的底层清理员“歌者”哼唱着古老短歌，扫视着死角中各星系文明的残渣。在发现太阳系拥有慢雾死角却未曾向宇宙宣示安全声明后，歌者随手抽出一片晶莹剔透、毫无厚度的长方形纸质薄膜——“二向箔”，漫不经心地掷向太阳系。这片薄膜在海王星轨道静默舒展，宏大至极的降维打击全面降临：三维空间的所有原子以光速无可逆转地跌入绝对平面的二维深渊，太阳、木星与八十亿人类的骸骨在狂暴的引力波激流中，被压平为一幅毫无厚度、绚烂壮丽的永恒抽象油画。冥王星旁，罗辑坦然谢绝登船，诀别送走程心与艾AA，指令唯一具备曲率推进的“星环”号以真正光速撕开空间涟漪，飞向云天明赠予的恒星DX3906。",
            "valueChargeShift": "0 ➔ --",
            "activeThemes": ["theme_cosmic_law", "theme_survival"],
            "keyQuote": "“我看到了我的爱恋，我飞到她的身边，我递给她二向箔，送给她一片蓝色的海洋。”",
            "hooks": [
                {
                    "hookId": "hk_dx3906_star_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_dx3906_star",
                    "description": "罗辑将唯有一艘曲率光速的星环号交给程心与艾AA，逃向云天明赠予的恒星DX3906"
                }
            ],
            "nodeIds": ["n47", "n48", "n49"]
        },
        {
            "id": "ch_16",
            "volumeOrAct": "Vol. Ⅳ 掩体与归零",
            "chapterIndex": 16,
            "title": "死线沧海与宇宙归零",
            "chronotopes": [
                {
                    "timeSpan": "银河纪元–时间尽头 (约公元1890万年)",
                    "spatialAnchor": "DX3906蓝星石壁 / 647号微型独立小宇宙",
                    "focalization": "第三人称内聚焦 · 程心"
                }
            ],
            "proseStory": "抵达恒星DX3906的程心在蓝星迎来随探索飞船赶来的关一帆，就在云天明穿梭机即将降落的前一刻，未知文明留下的“死线”光速陷阱意外破裂，整颗行星陷入光速骤降为每秒十几千米的绝望黑域。待程心与关一帆竭力脱困飞出黑域时，大宇宙的时间已沧海桑田般流逝了一千八百九十万年，云天明与艾AA早已化作岩石深处的永恒刻字。两人穿透门扉进入云天明赠予的647号世外桃源小宇宙，在此安度余生。然而，广播声突然跨越所有维度响起：因无数文明私造小宇宙窃取质量，大宇宙已无法停止膨胀步入永恒死寂，召唤所有低熵体归还物质重启宏大坍缩。程心与关一帆毅然运走小宇宙内全部土壤与物质，仅在空旷的大殿中央留存下一只装有清澈水流与活泼小鱼的微型玻璃生态球，随后关上重门，携手步入回归大宇宙春天的终极征途。",
            "valueChargeShift": "-- ➔ +",
            "activeThemes": ["theme_entropy", "theme_cosmic_law"],
            "keyQuote": "“给岁月以文明，给时光以生命。我们在大宇宙的春天相会。”",
            "hooks": [
                {
                    "hookId": "hk_four_dimension_ring_payoff",
                    "type": "payoff",
                    "relatedHookId": "hk_four_dimension_ring",
                    "description": "小宇宙质量归还呼应了四维魔戒关于维度与质量守恒的终极宇宙铁律"
                }
            ],
            "nodeIds": ["n50", "n51"]
        }
    ]

def upgrade_three_body():
    data_path = Path("test_outputs/three_body/story_data.json")
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # 1. Inject bookDossier
    data["bookDossier"] = get_v31_dossier()

    # 2. Inject chapters
    chapters = get_v31_chapters()
    data["chapters"] = chapters

    # 3. Create node-to-chapter index and inject chapterId into every node
    node_to_chap = {}
    for ch in chapters:
        cid = ch["id"]
        for nid in ch["nodeIds"]:
            node_to_chap[nid] = cid

    nodes = data.get("nodes", [])
    updated_nodes = 0
    for node in nodes:
        nid = node["id"]
        if nid in node_to_chap:
            node["chapterId"] = node_to_chap[nid]
            updated_nodes += 1
        else:
            print(f"Warning: node {nid} not covered in chapters!")

    print(f"Updated {updated_nodes} / {len(nodes)} nodes with chapterId.")

    # 4. Save to test_outputs/three_body/story_data.json
    with open(data_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Saved upgraded dataset to {data_path}")

    # 5. Also sync to visualize-story/assets/demo_three_body.json
    asset_path = Path("visualize-story/assets/demo_three_body.json")
    with open(asset_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Synced upgraded dataset to {asset_path}")

if __name__ == "__main__":
    upgrade_three_body()
