#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Full-scale Epic Reconstructor for The Three-Body Problem Trilogy (SOP V3.0)
Generates high-density, 51-node canon storyline with 5 tracks, 4 eras, 18 characters.
"""

import json
import sys
from pathlib import Path

# Add scripts/ to path for V3.1 modules
SCRIPTS_DIR = Path(__file__).resolve().parent.parent.parent / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

try:
    from upgrade_three_body_v31 import get_v31_dossier, get_v31_chapters
except ImportError:
    get_v31_dossier = None
    get_v31_chapters = None

def generate_full_three_body():
    title = "《三体》全三部：地球往事·黑暗森林·死神永生"
    subtitle = "刘慈欣著 · 跨越一千八百九十万年的宇宙文明多轨史诗图鉴"
    
    tracks = [
        {"id": 0, "name": "地球面壁威慑", "icon": "🛡️", "color": "#38bdf8", "badge": "bg-sky-500/15 text-sky-300 border-sky-500/35", "x": 280},
        {"id": 1, "name": "ETO降临监控", "icon": "👁️", "color": "#ef4444", "badge": "bg-red-500/15 text-red-300 border-red-500/35", "x": 480},
        {"id": 2, "name": "阶梯计划童话", "icon": "📜", "color": "#a855f7", "badge": "bg-purple-500/15 text-purple-300 border-purple-500/35", "x": 680},
        {"id": 3, "name": "星舰深渊文明", "icon": "🚀", "color": "#10b981", "badge": "bg-emerald-500/15 text-emerald-300 border-emerald-500/35", "x": 880},
        {"id": 4, "name": "宇宙黑暗森林", "icon": "🌌", "color": "#f59e0b", "badge": "bg-amber-500/15 text-amber-300 border-amber-500/35", "x": 1080}
    ]
    
    eras = [
        {"roman": "Ⅰ", "name": "地球往事", "sub": "1967–2007年 · 危机萌芽篇"},
        {"roman": "Ⅱ", "name": "黑暗森林", "sub": "危机纪元元年–208年 · 面壁与威慑篇"},
        {"roman": "Ⅲ", "name": "威慑与广播", "sub": "威慑纪元–广播纪元 · 错失执剑与母星毁灭"},
        {"roman": "Ⅳ", "name": "掩体与归零", "sub": "掩体纪元–时间尽头 · 二维坍缩与宇宙漂流"}
    ]
    
    characters = {
        "ye_wenjie": {
            "id": "ye_wenjie",
            "name": "叶文洁",
            "en": "Ye Wenjie",
            "faction": "ETO最高统帅 / 红岸天体物理学家",
            "arc": "人间绝望 (--) ➔ 呼唤异星降临 (-) ➔ 墓前点化宇宙社会学 (+)",
            "totem": "📡 红岸巨大抛物面天线 & 破旧《寂静的春天》",
            "tags": ["背叛全人类", "统帅", "火种点播者", "冷酷悲悯"],
            "quote": "“到这里来吧，我将帮助你们获得这个世界，我的文明已无力解决自己的问题。”",
            "bio": "清华大学天体物理学教授。亲眼目睹父亲在动乱中被残酷批斗致死，遭受知青背叛陷害，对人类文明彻底绝望。在红岸基地利用太阳电离层增益放大向宇宙发出第一声呼唤，直接引来三体舰队。晚年在杨冬墓前向罗辑道出宇宙社会学两公理与猜疑链，成为挽救人类的最后伏笔。",
            "relations": ["wang_miao", "evans", "luo_ji", "ding_yi"]
        },
        "wang_miao": {
            "id": "wang_miao",
            "name": "汪淼",
            "en": "Wang Miao",
            "faction": "纳米材料科学家 / 科学边界调查者",
            "arc": "真理崩塌恐慌 (--) ➔ 飞刃古筝攻坚 (+) ➔ 麦田重燃抗争信念 (++)",
            "totem": "🕸️ 超高强度纳米飞刃丝 & 视网膜幽灵倒计时",
            "tags": ["纳米之父", "游戏破局者", "古筝斩舰", "执著求真"],
            "quote": "“你们以为物理学不存在了？只要我手里的纳米丝还在，真理就还在！”",
            "bio": "国家纳米中心首席科学家，研发出分子级超高强度超导纳米材料飞刃。受智子干扰视网膜出现神秘倒计时，在史强激励下破解三体网游混沌运行规律，并在巴拿马运河主持古筝行动切片审判日号，奠定人类反抗ETO的第一块基石。",
            "relations": ["shi_qiang", "ding_yi", "ye_wenjie", "shen_yufei"]
        },
        "shi_qiang": {
            "id": "shi_qiang",
            "name": "史强",
            "en": "Shi Qiang (Da Shi)",
            "faction": "前反恐刑警队长 / PDC安全防卫顾问",
            "arc": "痞气草莽刑警 (0) ➔ 破壁心理大师 (+) ➔ 忠诚护道者 (++)",
            "totem": "🚬 劣质烟卷 & 华北麦田飞蝗",
            "tags": ["大史", "绝不信邪", "心理洞察", "人类守护神"],
            "quote": "“虫子从来就没有被真正战胜过！”",
            "bio": "反恐警察与危机对策专家。看似粗俗不羁，实则拥有超凡的直觉与洞察力。提出古筝行动飞刃切船构想，在华北麦田点化汪淼与丁仪；在危机纪元数次识破基因毒杀与刺杀，贴身护送罗辑渡过最险恶的暗杀与冬眠苏醒期。",
            "relations": ["wang_miao", "luo_ji", "ding_yi"]
        },
        "ding_yi": {
            "id": "ding_yi",
            "name": "丁仪",
            "en": "Ding Yi",
            "faction": "理论物理学家 / 太阳系舰队顾问",
            "arc": "杨冬之痛沉沦 (-) ➔ 物理圣殿守望者 (+) ➔ 水滴前绝命呼喊 (++)",
            "totem": "🎱 撞乱的台球 & 水滴探测器冷光",
            "tags": ["六角星", "物理泰斗", "第一接触者", "向死而生"],
            "quote": "“傻孩子们，快跑啊！这根本不是外交使节，这是死神！”",
            "bio": "中国理论物理学泰斗，杨冬未婚夫。以台球实验向汪淼阐释微观物理规律的混沌崩溃。冬眠两百年后苏醒，作为第一位近距离接触三体强相互作用力水滴探测器的学者，在抚摸水滴绝对光滑的镜面瞬间参透真相，发出绝望警告后被水滴超高热光蒸发身亡。",
            "relations": ["wang_miao", "shi_qiang", "ye_wenjie"]
        },
        "evans": {
            "id": "evans",
            "name": "麦克·伊文斯",
            "en": "Mike Evans",
            "faction": "地球三体运动 (ETO) 实际出资人与降临派领袖",
            "arc": "物种共产主义悲悯 (+) ➔ 极端反人类黑化 (--) ➔ 巨轮受诛身首异处 (--)",
            "totem": "🚢 审判日号六万吨油轮 & 三体第二红岸通信阵列",
            "tags": ["降临派领袖", "狂热信徒", "物种救赎", "血染巴拿马"],
            "quote": "“人类不配拥有地球，请主降临，毁灭我们。”",
            "bio": "跨国石油巨鳄之子，曾致力于拯救褐颈燕。因痛恨人类对自然界物种的灭绝暴行，遇叶文洁后斥巨资建造六万吨审判日号巨轮，建立第二红岸天线与三体通信并成立ETO降临派。在巴拿马运河古筝行动中被飞刃纳米丝切成数段身亡。",
            "relations": ["ye_wenjie", "wang_miao"]
        },
        "shen_yufei": {
            "id": "shen_yufei",
            "name": "申玉菲",
            "en": "Shen Yufei",
            "faction": "科学边界核心成员 / ETO拯救派代表",
            "arc": "物理学信徒 (+) ➔ 拯救派狂热求索 (0) ➔ 派系内讧枪杀身亡 (-)",
            "totem": "🖥️ 三体游戏V装具 & 魏成通宵算稿",
            "tags": ["拯救派", "科学边界", "佛音数学", "殉道者"],
            "quote": "“佛祖保佑我主，脱离苦海。”",
            "bio": "日籍华裔女物理学家，科学边界核心，实为ETO拯救派骨干。招揽数学奇才魏成试图算出三体恒星运动解析解以拯救三体文明。因拯救派主张与降临派发生不可调和的矛盾，在化工厂集会前夕被降临派核心潘寒枪杀身亡。",
            "relations": ["wang_miao", "ye_wenjie"]
        },
        "luo_ji": {
            "id": "luo_ji",
            "name": "罗辑",
            "en": "Luo Ji",
            "faction": "第四位面壁者 / 终极执剑人 / 地球文明守墓人",
            "arc": "浪荡学者 (0) ➔ 悟透黑暗森林绝望 (-) ➔ 孤胆执剑五十四年 (++) ➔ 冥王星守墓 (++)",
            "totem": "🔫 绝命对决的手枪 & 冥王星两百岁石雕工兵铲",
            "tags": ["面壁者", "执剑人", "执剑五十四载", "救世主与独裁者"],
            "quote": "“我对三体世界说话：如果我死了，引力波系统将立刻向全宇宙广播三体星系坐标。”",
            "bio": "天体物理与宇宙社会学学者。玩世不恭，却因叶文洁一句点拨成为全宇宙唯一被三体下达必杀令的人类。被联合国指定为第四位面壁者，悟透黑暗森林法则，在末日战役后以手枪自指与引线雪地工程逼退三体舰队，建立威慑纪元。独自执剑守护人类五十四年，晚年在冥王星以两百岁高龄看守地球文明博物馆。",
            "relations": ["ye_wenjie", "shi_qiang", "sophon", "cheng_xin"]
        },
        "tyler": {
            "id": "tyler",
            "name": "弗里德里克·泰勒",
            "en": "Frederick Tyler",
            "faction": "第一位面壁者 / 前美国国防部长",
            "arc": "雄心战略统帅 (+) ➔ 量子幽灵破壁 (--) ➔ 绝望吞枪自尽 (--)",
            "totem": "👻 量子化宏原子幽灵战舰",
            "tags": ["第一面壁者", "幽灵舰队", "破壁而亡", "殉道残影"],
            "quote": "“我所设想的无畏军团，只有在自己舰队全军覆没化作量子幽灵后，才能获得真正的胜利。”",
            "bio": "第一位面壁者。设想以球状闪电和宏原子武器攻击己方舰队，使其转化为无法被杀死的量子幽灵军队抵抗三体。被破壁人一号当面识破残酷算计，向罗辑倾诉无望后于未名湖畔开枪自杀。",
            "relations": ["luo_ji"]
        },
        "rey_diaz": {
            "id": "rey_diaz",
            "name": "曼努尔·雷迪亚兹",
            "en": "Manuel Rey Diaz",
            "faction": "第二位面壁者 / 前委内瑞拉总统",
            "arc": "反霸拉美硬汉 (+) ➔ 水星核同归于尽狂想 (-) ➔ 被本国人民碎石砸死 (--)",
            "totem": "💣 水星表面百万枚千万吨级恒星氢弹",
            "tags": ["第二面壁者", "水星自爆", "恐核狂人", "民众石刑"],
            "quote": "“我们没有别的筹码，我只能把整个人类文明和太阳绑在一起做人质。”",
            "bio": "第二位面壁者。战略是通过超大规模氢弹群炸碎水星公转轨道，引发连锁反应让太阳系内行星坠入太阳同归于尽。被破壁人二号揭穿后，因绑架全人类被联合国剥夺资格，返回委内瑞拉首都后被愤怒的民众用乱石活活砸死。",
            "relations": ["luo_ji"]
        },
        "hines": {
            "id": "hines",
            "name": "比尔·希恩斯",
            "en": "Bill Hines",
            "faction": "第三位面壁者 / 英国神经学与脑科学家",
            "arc": "理性脑科学家 (+) ➔ 思想钢印私藏私逃心 (-) ➔ 妻子破壁梦碎 (0)",
            "totem": "🧠 潜意识绝对信念思维机器 (思想钢印)",
            "tags": ["第三面壁者", "思想钢印", "隐秘逃亡", "夫妻反目"],
            "quote": "“理智告诉我，人类不可能战胜神级文明；唯有将失败主义烙印在灵魂里，火种才能逃脱。”",
            "bio": "第三位面壁者。研发出通过神经元突触干预注入绝对信念的思想钢印机。表面上提升人类抗争信心，暗中却改动神经回路注入绝对失败主义，企图暗度陈仓组织太空逃亡。最终其妻子山杉惠子当众亮出破壁人身份，宣告其计划彻底破产。",
            "relations": ["luo_ji"]
        },
        "zhang_beihai": {
            "id": "zhang_beihai",
            "name": "章北海",
            "en": "Zhang Beihai",
            "faction": "中国海军政委 / 太空军特战军官 / 星舰文明之父",
            "arc": "伪装狂热胜利者 (+) ➔ 陨石暗杀扫除旧障 (0) ➔ 决然逃亡创立星舰新文明 (++)",
            "totem": "🚀 自然选择号万米巨舰 & 陨石暗杀枪弹",
            "tags": ["第五位面壁者", "星舰之父", "万古隐忍", "前进四"],
            "quote": "“没关系的，都一样……自然选择号，前进四！”",
            "bio": "中国海军政委，后调入太空军。全人类最坚定的隐忍逃亡主义者。伪装成极端的胜利主义者骗过所有人，在太空以陨石雨暗杀老派化学航天学者确立辐射推进。冬眠苏醒获任自然选择号执行舰长，在三体水滴抵达前夕决然劫持战舰全速逃亡，催生星舰文明，在黑暗战役中为保护他人牺牲。",
            "relations": ["shi_qiang", "ding_yi"]
        },
        "cheng_xin": {
            "id": "cheng_xin",
            "name": "程心",
            "en": "Cheng Xin",
            "faction": "第二任执剑人 / 阶梯计划负责人 / 星环集团总裁",
            "arc": "纯善母爱圣母 (+) ➔ 弃剑导致世界沦陷 (--) ➔ 逼降维德断送曲率生机 (--) ➔ 归还质量漂流宇宙 (0)",
            "totem": "🗡️ 执剑人红色引爆柄 & 小宇宙生态小鱼球",
            "tags": ["第二任执剑人", "圣母之泪", "两度灭世抉择", "终焉见证者"],
            "quote": "“我选择爱，哪怕这爱将把全人类推向深渊。”",
            "bio": "航天工程学者。提出阶梯计划将云天明大脑射向三体舰队。威慑纪元末期受全人类推戴为执剑人，接替罗辑仅54秒因无法承受同归于尽之重而犹豫弃剑，直接导致水滴毁灭发射台、人类沦陷流放澳洲。掩体纪元唤醒后逼迫维德投降放弃曲率飞船，最终见证太阳系二维坍缩，乘星环号逃入深空与关一帆漂流至时间尽头。",
            "relations": ["yun_tianming", "thomas_wade", "luo_ji", "guan_yifan", "ai_aa"]
        },
        "yun_tianming": {
            "id": "yun_tianming",
            "name": "云天明",
            "en": "Yun Tianming",
            "faction": "阶梯计划孤脑信使 / 三体母舰人类文明卧底",
            "arc": "绝症孤僻自杀 (-) ➔ 孤脑深入三体虎穴 (0) ➔ 三个童话传天机 (++) ➔ 赠予小宇宙终局 (++)",
            "totem": "🌟 DX3906专属恒星产权证 & 针眼画师无重量小船",
            "tags": ["孤脑远征", "群星馈赠", "三个童话", "至深挚爱"],
            "quote": "“我在三体世界为你们编织了三个童话，里面藏着整个宇宙的航海图。”",
            "bio": "程心大学同学。身患绝症前夕获赠巨款，匿名买下恒星DX3906赠予程心。在即将安乐死时被程心动员加入阶梯计划，取出活体大脑射入深空被三体舰队捕获并克隆复活。在三体文明内部卧底数百年，在智子严密监视下为程心讲述三个隐喻童话，秘密揭露光速曲率推进与黑域维度奥秘；晚年为程心留下647号小宇宙。",
            "relations": ["cheng_xin", "thomas_wade"]
        },
        "thomas_wade": {
            "id": "thomas_wade",
            "name": "托马斯·维德",
            "en": "Thomas Wade",
            "faction": "行星防御理事会战略情报局 (PIA) 局长 / 星环集团领导人",
            "arc": "冷酷铁血特务狂 (+) ➔ 研制曲率光速拯救人类 (++) ➔ 践行诺言缴械赴死 (--)",
            "totem": "🚬 冰冷雪茄 & 星环城反物质湮灭弹枪口",
            "tags": ["前进前进不择手段", "铁血执剑人", "光速飞船之父", "悲情枭雄"],
            "quote": "“失去人性，失去很多；失去兽性，失去一切！前进！前进！不择手段地前进！”",
            "bio": "PIA局长，极端冷酷、决断与坚毅的代名词。发起阶梯计划发射云天明大脑；曾试图刺杀程心以夺取执剑人资格拯救人类。掩体纪元接受程心托付组建星环集团，在木星轨道暗中成功研制出曲率光速引擎飞船。在程心苏醒下令投降时，坚守当年对程心的诺言放弃抵抗，被联邦法庭判处极刑在反物质激光中化为飞灰。",
            "relations": ["cheng_xin", "yun_tianming"]
        },
        "sophon": {
            "id": "sophon",
            "name": "智子",
            "en": "Sophon",
            "faction": "三体文明全息智能微观探测器 / 人形机器人使者",
            "arc": "冷酷锁死微观物理 (-) ➔ 和服茶道迷惑人类 (0) ➔ 澳洲大屠杀展露獠牙 (--) ➔ 终焉告别礼 (0)",
            "totem": "👘 刺绣和服 & 闪着寒光的东洋武士刀",
            "tags": ["智子工程", "全息监控", "澳洲屠夫", "文明传声筒"],
            "quote": "“你们是虫子！……在澳洲，粮食确实不够，但粮食就在你们身边，每个人都是粮食。”",
            "bio": "三体人将质子进行十一维展开并蚀刻集成电路制成的超级微观智能体，光速抵地锁死地球基础物理并全天候监控全球。威慑纪元化身为身穿和服、精通茶道的人形女性机器人迷惑人类。执剑人交接失败后瞬间斩杀反抗军，冷酷主持四十亿人流放澳洲大饥荒大屠杀。广播纪元母星被毁后随三体残存舰队飞离太阳系。",
            "relations": ["luo_ji", "cheng_xin", "ye_wenjie"]
        },
        "guan_yifan": {
            "id": "guan_yifan",
            "name": "关一帆",
            "en": "Guan Yifan",
            "faction": "万有引力号随舰理论物理学家 / 宇宙黑域探索者",
            "arc": "引力波随舰探索者 (+) ➔ 四维空间遗迹见证者 (++) ➔ 蓝星归零相伴者 (++)",
            "totem": "🪐 四维翘曲点与蓝色空间号战舰",
            "tags": ["四维接触者", "魔戒对话", "黑域幸存者", "终极相伴"],
            "quote": "“海干了，鱼也就死了；维度落下了，宇宙也就成了如今的模样。”",
            "bio": "万有引力号上的年轻理论物理学家。在追击蓝色空间号过程中随队进入四维空间翘曲点，目睹神级文明遗迹魔戒与维度海洋干涸的残酷真相。后在蓝星与程心相遇，在死线破裂导致的光速飞船黑域中与程心跨越一千八百九十万年，进入小宇宙共度余生。",
            "relations": ["cheng_xin", "ai_aa"]
        },
        "singer": {
            "id": "singer",
            "name": "歌者",
            "en": "The Singer",
            "faction": "宇宙神级未知母舰清理员 (低熵体)",
            "arc": "冷漠日常漫步 (0) ➔ 随手抛掷二向箔 (--) ➔ 宇宙终焉吟唱 (--)",
            "totem": "📜 晶莹剔透的长方形薄膜 (二向箔)",
            "tags": ["随手灭世", "清理死角", "藏好自己做好清理", "降维神级"],
            "quote": "“我看到了我的爱恋，我飞到她的身边，我递给她这一块二向箔，她把它放在梳妆台上。”",
            "bio": "未知高维母舰上的卑微底层清理员。一边哼唱古老的歌谣，一边在母舰漫步清理宇宙死角中的文明坐标。在发现太阳系虽未发射引力波却有微慢光速慢区死角后，向种子仓库申请了一片二向箔，随手向太阳系扔去，轻易抹杀整个太阳系文明。",
            "relations": ["luo_ji", "cheng_xin"]
        },
        "ai_aa": {
            "id": "ai_aa",
            "name": "艾AA",
            "en": "Ai AA",
            "faction": "星环集团副总裁 / 天体物理与太阳系引力波学者",
            "arc": "活泼灵动天才少女 (+) ➔ 忠诚商业帝王护卫 (++) ➔ 蓝星刻石相守万年 (++)",
            "totem": "🚀 曲率推进星环号逃逸飞船",
            "tags": ["程心守护者", "星环执舵", "蓝星刻石", "灵动果敢"],
            "quote": "“程心，不要怕，我们有星环号，我们还能飞到宇宙的尽头！”",
            "bio": "威慑纪元出生的天才天体物理学者与商业奇才，程心的挚友与保护者。协助程心掌控庞大的星环集团，支持维德研制光速飞船。太阳系降维毁灭时驾驶星环号带程心成功逃往DX3906。在程心困入死线黑域的一千八百九十万年里，在蓝星地面与云天明相守度过余生，并留下镌刻在岩石上的深情遗言。",
            "relations": ["cheng_xin", "yun_tianming", "guan_yifan"]
        }
    }
    
    # Complete 51 Nodes covering all three books
    nodes = [
        # === ERA Ⅰ: 地球往事 (Nodes 1 - 17) ===
        {
            "id": "n01", "fabulaOrder": 1, "syuzhetOrder": 2, "eraIndex": 0, "timeLabel": "1967年冬",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "清华批斗狂热风暴", "title": "清华大学批斗狂潮：叶哲泰惨遭武斗致死，叶文洁信仰破碎",
            "valueCharge": "+ ➔ --", "totem": "🩸 染血的皮带与旧物理学讲义",
            "summary": "动乱狂潮中，理论物理学大师叶哲泰在清华附中批斗台上坚守相对论真理，被红卫兵活活打死。亲眼目睹惨剧的叶文洁精神世界彻底崩溃，对人类社会的良知与理性丧失最后信任。",
            "quote": "“上帝是个虚构的幻影，但物理学的定律是真实的！”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n02", "fabulaOrder": 2, "syuzhetOrder": 3, "eraIndex": 0, "timeLabel": "1969年春",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "大兴安岭陷害沉沦", "title": "大兴安岭林场陷害：白沐霖背叛，叶文洁身陷绝境牢狱",
            "valueCharge": "- ➔ --", "totem": "📖 《寂静的春天》与告密信稿",
            "summary": "在大兴安岭建设兵团，记者白沐霖借《寂静的春天》套取叶文洁信任抄写信件，事发后将罪责全盘推给叶文洁。军代表严刑逼供逼其构陷亡父未果，叶文洁被判死罪押赴重牢。",
            "quote": "“大自然在向人类发出警报，而人类却自以为是地球的主宰。”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n03", "fabulaOrder": 3, "syuzhetOrder": 4, "eraIndex": 0, "timeLabel": "1971年秋",
            "lod": 2, "hostTrack": 1, "tracks": [0, 1],
            "shortTitle": "红岸绝密工程入局", "title": "直升机降落红岸基地：杨卫宁破例引荐，叶文洁接手国防绝密",
            "valueCharge": "-- ➔ +", "totem": "📡 耸入云端的巨大抛物面天线",
            "summary": "杨卫宁总工顶住政治压力将叶文洁调入大兴安岭雷达峰红岸绝密国防基地。叶文洁凭借精湛的天体物理学造诣逐步接触到基地发射与接收系统的真正秘密——寻找地外文明。",
            "quote": "“进入红岸基地，你可能一辈子也无法再离开这座山峰。”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n04", "fabulaOrder": 4, "syuzhetOrder": 5, "eraIndex": 0, "timeLabel": "1971年冬",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "太阳辐射增益发现", "title": "太阳超级天线奇迹：叶文洁发现日凌电离层能量放大倍率",
            "valueCharge": "+ ➔ ++", "totem": "☀️ 暴烈爆发的太阳黑子波形",
            "summary": "叶文洁在分析太阳辐射监测数据时，惊异地发现太阳对特定频段无线电波具备高达上亿倍的镜像放大效应。人类终于拥有了向全银河系跨星际广播的“超级放大器”。",
            "quote": "“整个太阳系就是人类向宇宙广播的一支巨大火炬！”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n05", "fabulaOrder": 5, "syuzhetOrder": 6, "eraIndex": 0, "timeLabel": "1979年秋",
            "lod": 1, "hostTrack": 1, "tracks": [1, 4],
            "shortTitle": "不要回答按键呼唤", "title": "红岸初电引发狂澜：1379号警告不要回答，叶文洁按键招引三体",
            "valueCharge": "- ➔ --", "totem": "🔴 闪烁绝密红光的发射主控电钮",
            "summary": "八年后叶文洁在监听机前接收到三体世界1379号和平主义监听员的绝命警告：“不要回答！回答后你们的世界将被占领！”叶文洁毫不犹豫按下发射键，向三体发出“请到这里来吧”的绝唱。",
            "quote": "“到这里来吧，我将帮助你们获得这个世界，我的文明已无力解决自己的问题。”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n06", "fabulaOrder": 6, "syuzhetOrder": 7, "eraIndex": 0, "timeLabel": "1982年夏",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "悬崖斩绳灭口守秘", "title": "悬崖斩断安全绳：叶文洁谋杀杨卫宁与雷志成，深锁红岸天机",
            "valueCharge": "-- ➔ --", "totem": "🪢 铰断的悬崖尼龙安全绳",
            "summary": "雷志成政委私自发现外星信号记录，企图以此邀功。叶文洁在悬崖检修设备时，冷静斩断安全绳，将杨卫宁与雷志成双双坠入百丈深渊摔死，彻底将外星接触秘密锁死在自己一人心中。",
            "quote": "“为了伟大的降临，任何渺小的牺牲都是必须承担的代价。”", "characters": ["ye_wenjie"]
        },
        {
            "id": "n07", "fabulaOrder": 7, "syuzhetOrder": 8, "eraIndex": 0, "timeLabel": "198X年春",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "黄河荒滩遇伊文斯", "title": "黄河荒滩物种救赎：叶文洁偶遇伊文斯，播下反人类ETO火种",
            "valueCharge": "- ➔ -", "totem": "🦅 濒危鸟巢与简陋帐篷",
            "summary": "平反重返大学任教的叶文洁在西北荒原考察，偶遇为拯救褐颈燕在此植树的跨国亿万富豪麦克·伊文斯。叶文洁向绝望的伊文斯透露了红岸与三体的真实存在，点燃物种共产主义的狂火。",
            "quote": "“人类不配拥有地球，我们需要外部的高维力量来重塑公理。”", "characters": ["ye_wenjie", "evans"]
        },
        {
            "id": "n08", "fabulaOrder": 8, "syuzhetOrder": 9, "eraIndex": 0, "timeLabel": "199X年",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "审判日号第二红岸", "title": "第二红岸审判日号起航：伊文斯建巨轮，地球三体组织ETO成立",
            "valueCharge": "- ➔ --", "totem": "🚢 六万吨审判日号油轮巨舰",
            "summary": "伊文斯继承巨额遗产，购入六万吨远洋油轮改装为“审判日号”，架设卫星天线接收三体信息，成立地球三体组织（ETO），叶文洁被公推为最高精神统帅，降临派与拯救派暗中博弈。",
            "quote": "“消灭人类暴政，世界属于三体！”", "characters": ["ye_wenjie", "evans"]
        },
        {
            "id": "n09", "fabulaOrder": 9, "syuzhetOrder": 1, "eraIndex": 0, "timeLabel": "2007年夏",
            "lod": 2, "hostTrack": 0, "tracks": [0, 1],
            "shortTitle": "杨冬自尽物理死绝", "title": "良湘加速器悲歌：杨冬服毒自尽，遗言宣判“物理学不存在了”",
            "valueCharge": "+ ➔ --", "totem": "💊 绿草坪上的安眠药瓶与遗书",
            "summary": "（原著开篇引子）国际顶尖基础理论物理学家相继离奇自杀，粒子对撞机实验结果彻底陷入混沌无序。叶文洁之女杨冬服毒自尽，留下震颤科学界的绝笔遗书。",
            "quote": "“物理学从来就没有存在过，将来的物理学也不会存在了。”", "characters": ["ye_wenjie", "ding_yi", "wang_miao"]
        },
        {
            "id": "n10", "fabulaOrder": 10, "syuzhetOrder": 10, "eraIndex": 0, "timeLabel": "2007年秋",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "台球对决规律崩塌", "title": "丁仪台球实验启示：微观粒子规律崩溃，物理学圣殿轰然倒塌",
            "valueCharge": "- ➔ --", "totem": "🎱 随意撞击变轨的黑白台球",
            "summary": "汪淼拜访颓废买醉的丁仪。丁仪在台球桌上将黑球在不同时间、不同位置撞入球袋，以常识反衬全球九座高能加速器中基本粒子对撞实验彻底背离因果律的恐怖现实。",
            "quote": "“在任何时间和地点，规律都是不变的——可现在，这块基石被粉碎了。”", "characters": ["ding_yi", "wang_miao"]
        },
        {
            "id": "n11", "fabulaOrder": 11, "syuzhetOrder": 11, "eraIndex": 0, "timeLabel": "2007年秋",
            "lod": 2, "hostTrack": 0, "tracks": [0, 1],
            "shortTitle": "视网膜倒计时惊现", "title": "视网膜幽灵倒计时：汪淼眼前倒计时跳动，申玉菲令宇宙闪烁",
            "valueCharge": "+ ➔ --", "totem": "⏱️ 视网膜跳动的绿色幽灵荧光",
            "summary": "纳米专家汪淼拍照冲洗时发现相片出现神秘倒计时，随后倒计时直接投射入其视网膜神经营养层。申玉菲向其预告宇宙背景辐射在凌晨按莫尔斯电码为之闪烁，神迹降临击溃汪淼心智。",
            "quote": "“倒计时到零时会发生什么？也许是整个世界的毁灭，也许只是针对你。”", "characters": ["wang_miao", "shen_yufei", "shi_qiang"]
        },
        {
            "id": "n12", "fabulaOrder": 12, "syuzhetOrder": 12, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 3, "hostTrack": 1, "tracks": [0, 1],
            "shortTitle": "三体游戏脱水浸泡", "title": "三体V装具虚拟浸润：汪淼通关游戏，窥破三恒星乱纪元浩劫",
            "valueCharge": "- ➔ +", "totem": "🥽 幻境感应头盔与干瘪脱水人皮",
            "summary": "汪淼穿上V装具进入《三体》网络游戏，在金字塔、周文王、牛顿与爱因斯坦的文明交替中，目睹三颗飞星与三日凌空，逐步推导出三体星系是由三颗无规则运行恒星组成的死局。",
            "quote": "“脱水！脱水！浸泡！浸泡！这就是三体文明在烈火与严寒中的轮回。”", "characters": ["wang_miao", "shen_yufei"]
        },
        {
            "id": "n13", "fabulaOrder": 13, "syuzhetOrder": 13, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 2, "hostTrack": 1, "tracks": [1],
            "shortTitle": "魏成算法揭示无解", "title": "天才魏成算尽天机：三体混沌无解，申玉菲遭降临派狙杀",
            "valueCharge": "+ ➔ -", "totem": "📝 堆积如山的万页演草纸稿",
            "summary": "数学天才魏成以概率论与进化算法企图计算三体运行轨道，得出从数学物理本质上该问题绝对不可解。降临派核心潘寒为扑灭拯救派希望，开枪射杀申玉菲，ETO内部残忍火并。",
            "quote": "“没有解，三体系统在物理上是严格的混沌，除了逃离，别无选择。”", "characters": ["shen_yufei", "wang_miao", "ye_wenjie"]
        },
        {
            "id": "n14", "fabulaOrder": 14, "syuzhetOrder": 14, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 2, "hostTrack": 1, "tracks": [0, 1],
            "shortTitle": "化工厂收网擒统帅", "title": "化工厂ETO大会收网：叶文洁统帅身份曝光，特警突袭缴获核弹",
            "valueCharge": "- ➔ +", "totem": "☢️ 悬挂在吊车上的微型核弹头",
            "summary": "汪淼受邀参加化工厂ETO大会，叶文洁亲临现场主持大局，其三体统帅身份终大白于天下。史强率领精锐特警破窗突袭，击毙反抗分子，顶着核爆威胁强行擒获叶文洁全员。",
            "quote": "“我点燃了火，却控制不了它燃烧的方向。”", "characters": ["ye_wenjie", "wang_miao", "shi_qiang"]
        },
        {
            "id": "n15", "fabulaOrder": 15, "syuzhetOrder": 15, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 1, "hostTrack": 0, "tracks": [0, 1],
            "shortTitle": "古筝行动飞刃斩舰", "title": "巴拿马运河古筝行动：飞刃纳米丝斩切审判日号，伊文斯伏诛",
            "valueCharge": "-- ➔ ++", "totem": "🕸️ 盖拉德水道两端紧绷的纳米飞刃丝",
            "summary": "史强献计在巴拿马运河架设28根汪淼研发的纳米飞刃丝。审判日号驶过时，重型钢板与伊文斯等人被神不知鬼不觉切成薄片。军方完整缴获三体世界与降临派通信核心硬盘。",
            "quote": "“谢谢你，大史，你的主意虽然卑鄙，但拯救了文明。”",
            "terminateTracks": [{"trackId": 1, "label": "ETO阵营覆灭"}],
            "characters": ["wang_miao", "shi_qiang", "evans"]
        },
        {
            "id": "n16", "fabulaOrder": 16, "syuzhetOrder": 16, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 1, "hostTrack": 0, "tracks": [0, 4],
            "shortTitle": "智子锁死虫子宣示", "title": "微观质子二维展开：智子锁死地球科技，向全人类宣告你们是虫子",
            "valueCharge": "++ ➔ --", "totem": "👁️ 笼罩全球夜空的无形智子之眼",
            "summary": "硬盘数据解密，揭示三体母星通过高维展开在两个质子上雕刻集成电路制成超级“智子”，已潜入地球全面扰乱粒子对撞机。全人类军政首脑视网膜同时显现恐怖大字：“你们是虫子！”",
            "quote": "“你们是虫子！你们所有的秘密在主面前都无所遁形！”", "characters": ["wang_miao", "ding_yi", "shi_qiang"]
        },
        {
            "id": "n17", "fabulaOrder": 17, "syuzhetOrder": 17, "eraIndex": 0, "timeLabel": "2007年冬",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "华北麦田飞蝗启示", "title": "华北麦田飞蝗狂欢：史强泼洒烈酒，宣示虫子从未被消灭过",
            "valueCharge": "-- ➔ +", "totem": "🦗 漫天飞舞顽强繁衍的蝗虫群",
            "summary": "汪淼与丁仪陷入绝望泥潭。史强驱车将二人带到华北平原广袤麦田，面对漫天扑面而来的飞蝗痛饮烈酒。史强高喊：人类用尽毒药与技术，但虫子从未被灭绝！人类抗争之火重新点燃。",
            "quote": "“看看吧，这就是虫子！它们弱小，没有科技，但它们从来就没有被真正战胜过！”", "characters": ["shi_qiang", "wang_miao", "ding_yi"]
        },

        # === ERA Ⅱ: 黑暗森林 (Nodes 18 - 34) ===
        {
            "id": "n18", "fabulaOrder": 18, "syuzhetOrder": 18, "eraIndex": 1, "timeLabel": "危机纪元元年",
            "lod": 1, "hostTrack": 0, "tracks": [0, 4],
            "shortTitle": "杨冬墓前宇宙公理", "title": "杨冬墓前低语点化：叶文洁向罗辑传授宇宙社会学两大公理",
            "valueCharge": "- ➔ +", "totem": "🐜 墓碑上缓缓爬行的褐蚁",
            "summary": "被保释就医的叶文洁在女儿杨冬墓前偶遇罗辑，向其建议建立“宇宙社会学”，抛出两条不证自明的公理：生存是文明的第一需要、文明不断增长但宇宙物质总量恒定，并提及猜疑链与技术爆炸。",
            "quote": "“去研究宇宙社会学吧，这门学问也许在将来会派上大用场。”", "characters": ["ye_wenjie", "luo_ji"]
        },
        {
            "id": "n19", "fabulaOrder": 19, "syuzhetOrder": 19, "eraIndex": 1, "timeLabel": "危机纪元3年",
            "lod": 3, "hostTrack": 2, "tracks": [2],
            "shortTitle": "群星相赠纸船誓言", "title": "DX3906绝症馈赠：云天明匿名买星，为挚爱程心送上旷世群星",
            "valueCharge": "- ➔ +", "totem": "🌟 联合国群星产权证书与小纸船",
            "summary": "身患肺癌晚期的云天明大学毕业后穷困落魄，在执行安乐死前意外获得胡文赠予的三百万元巨款。云天明瞒下所有人，匿名买下距离地球286光年的死星DX3906，作为永恒礼物赠予程心。",
            "quote": "“我送你一颗星星，在银河深处，永远照亮你的夜空。”", "characters": ["yun_tianming", "cheng_xin"]
        },
        {
            "id": "n20", "fabulaOrder": 20, "syuzhetOrder": 20, "eraIndex": 1, "timeLabel": "危机纪元3年",
            "lod": 1, "hostTrack": 0, "tracks": [0],
            "shortTitle": "面壁计划大典启动", "title": "联合国PDC面壁计划启动：泰勒/雷迪亚兹/希恩斯与罗辑入选",
            "valueCharge": "+ ➔ +", "totem": "🏛️ 联合国大会堂金碧辉煌的主席台",
            "summary": "面对智子无孔不入的微观监听，联合国PDC利用三体人无法看透人类思维的致命缺陷，启动“面壁计划”。选出泰勒、雷迪亚兹、希恩斯三位战略巨擘，而平平无奇的罗辑作为第四位面壁者赫然在列。",
            "quote": "“面壁者，我们为你提供调动全人类战略资源的一切特权，而你必须对自己的心灵闭锁真相。”", "characters": ["luo_ji", "tyler", "rey_diaz", "hines"]
        },
        {
            "id": "n21", "fabulaOrder": 21, "syuzhetOrder": 21, "eraIndex": 1, "timeLabel": "危机纪元3年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "量子幽灵破壁自尽", "title": "泰勒幽灵计划破壁：冯·诺依曼残忍揭露，首位面壁者吞枪自尽",
            "valueCharge": "+ ➔ --", "totem": "🔫 未名湖畔绝望倒下的手枪",
            "summary": "泰勒苦心经营宏原子核弹摧毁本方战舰以制造量子幽灵军团的设想，被ETO破壁人当面拆穿。泰勒发现自己的绝对欺诈在智子面前只是透明的儿戏，于未名湖畔饮弹自尽，成为第一位陨落的面壁者。",
            "quote": "“主不在乎，面壁者泰勒，你的计划从一开始就是透明的自欺欺人。”", "characters": ["tyler", "luo_ji"]
        },
        {
            "id": "n22", "fabulaOrder": 22, "syuzhetOrder": 22, "eraIndex": 1, "timeLabel": "危机纪元4年",
            "lod": 2, "hostTrack": 3, "tracks": [0, 3],
            "shortTitle": "陨石暗杀确立工质", "title": "深空假借陨石暗杀：章北海清除化学老航天，确立辐射推进方向",
            "valueCharge": "- ➔ +", "totem": "🪨 伪装成微陨石的钨合金穿甲子弹",
            "summary": "章北海洞察老派航天学者死守化学工质飞船将导致人类必败。他暗中购买史前陨石自制无后坐力手枪，在太空以微陨石撞击假象残忍暗杀三位老院士，使辐射聚变发动机成为未来太空军唯一路线。",
            "quote": "“未来的太空战舰必须具备无限航程，为了胜利，历史会原谅我的罪恶。”", "characters": ["zhang_beihai"]
        },
        {
            "id": "n23", "fabulaOrder": 23, "syuzhetOrder": 23, "eraIndex": 1, "timeLabel": "危机纪元5年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "水星炸弹民众砸死", "title": "雷迪亚兹水星反冲破壁：绑架太阳做人质，遭母国民众乱石砸死",
            "valueCharge": "+ ➔ --", "totem": "🪨 街头雨点般砸落的复仇石块",
            "summary": "雷迪亚兹以数百万枚恒星氢弹炸毁水星企图引爆太阳系给三体陪葬的同归于尽设想被破壁人识破。人类社会惊恐万状将其定罪放逐，刚踏上故土委内瑞拉首都，便被愤怒的本国同胞以乱石活活砸死。",
            "quote": "“主不在乎，面壁者雷迪亚兹，你所建造的不是防线，而是一座全人类的地狱。”", "characters": ["rey_diaz", "luo_ji"]
        },
        {
            "id": "n24", "fabulaOrder": 24, "syuzhetOrder": 24, "eraIndex": 1, "timeLabel": "危机纪元6年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "思维钢印潜植逃亡", "title": "希恩斯思想钢印机：潜意识烙印失败主义，妻子山杉惠子破壁",
            "valueCharge": "+ ➔ -", "totem": "🧠 散发神经微电流的电子头盔",
            "summary": "希恩斯研制出篡改大脑逻辑回路的思想钢印机，暗中给大批军官注入“人类必败”的潜意识病毒以组织未来逃亡。然而其深爱的妻子山杉惠子当场向其鞠躬亮明破壁人身份，宣告计划彻底失效。",
            "quote": "“面壁者希恩斯，我是你的破壁人，也是你的妻子。”", "characters": ["hines", "luo_ji"]
        },
        {
            "id": "n25", "fabulaOrder": 25, "syuzhetOrder": 25, "eraIndex": 1, "timeLabel": "危机纪元7年",
            "lod": 3, "hostTrack": 0, "tracks": [0],
            "shortTitle": "雪地庄园梦中情人", "title": "卢浮宫名画与虚幻爱人：罗辑动用面壁特权筑梦，险遭毒蚊刺杀",
            "valueCharge": "- ➔ +", "totem": "🖼️ 卢浮宫蒙娜丽莎与雪山壁炉",
            "summary": "不信责任的罗辑滥用联合国无上限预算，在瑞士雪山打造世外桃源庄园并找寻到符合心灵幻想的妻子庄颜度过神仙眷侣时光。不久罗辑遭遇ETO基因变异病毒蚊绝密刺杀，被大史救下送入急救冬眠。",
            "quote": "“在这个荒诞的世界里，只有她是我唯一活下去的理由。”", "characters": ["luo_ji", "shi_qiang"]
        },
        {
            "id": "n26", "fabulaOrder": 26, "syuzhetOrder": 26, "eraIndex": 1, "timeLabel": "危机纪元8年",
            "lod": 1, "hostTrack": 0, "tracks": [0, 4],
            "shortTitle": "恒星咒语发射冬眠", "title": "恒星咒语射向深空：罗辑锁定187J3X1坐标，身中剧毒沉睡两百年",
            "valueCharge": "+ ➔ +", "totem": "✨ 太阳火炬扩散的恒星三体坐标",
            "summary": "参透叶文洁公理真谛的罗辑，动用全太阳系射电望远镜阵列，借助太阳增益向银河系广播了包含50颗恒星的187J3X1星系坐标作为测试咒语。随后罗辑病重被迫冬眠跨越两百年。",
            "quote": "“这是一条试探宇宙的咒语，如果它是真的，百年之后我们便知分晓。”", "characters": ["luo_ji", "shi_qiang"]
        },
        {
            "id": "n27", "fabulaOrder": 27, "syuzhetOrder": 27, "eraIndex": 1, "timeLabel": "危机纪元50-100年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "大低谷大饥荒劫难", "title": "大低谷五十年劫难：战时经济生态崩溃，全人类人口暴跌至三十亿",
            "valueCharge": "+ ➔ --", "totem": "🏜️ 沙漠化死寂的枯竭大地",
            "summary": "全面转入战时轨道导致全球生态和民生经济崩溃。极端大饥荒、瘟疫与战乱蔓延，半数人类死于非命，全球人口自八十亿腰斩至三十亿。最终人类在废墟上反思“给岁月以文明，给时光以生命”。",
            "quote": "“给岁月以文明，而不是给文明以岁月！”", "characters": ["luo_ji"]
        },
        {
            "id": "n28", "fabulaOrder": 28, "syuzhetOrder": 28, "eraIndex": 1, "timeLabel": "危机纪元200年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "地下发光森林繁盛", "title": "第二次文艺复兴与地下森林：两千艘恒星战舰傲世，罗辑苏醒被贬",
            "valueCharge": "-- ➔ +", "totem": "🌲 倒挂在地下城天花板的发光巨树",
            "summary": "战后爆发第二次文艺复兴，科技爆炸建立宏大地下发光森林城市与两千艘万米恒星级无敌战舰。人类狂妄认定三体已不足为惧，苏醒的罗辑被当做骗子剥夺面壁者头衔下放当小区居委会巡查员。",
            "quote": "“三体舰队还有两百年才到，而我们现在的战舰速度已能反攻三体！”", "characters": ["luo_ji", "shi_qiang"]
        },
        {
            "id": "n29", "fabulaOrder": 29, "syuzhetOrder": 29, "eraIndex": 1, "timeLabel": "危机纪元205年",
            "lod": 2, "hostTrack": 3, "tracks": [0, 3],
            "shortTitle": "章北海苏醒掌巨舰", "title": "冬眠苏醒掌自然选择号：章北海识破迷梦，深空必败铁律",
            "valueCharge": "+ ➔ +", "totem": "⚓ 自然选择号万米巨型舰桥控制台",
            "summary": "章北海作为特战增援军人苏醒，受命登舰出任主力战舰“自然选择号”执行舰长。面对全舰队沉醉在狂妄必胜中的同僚，章北海神色凝重，深知两百年前确立的逃亡信念已到了最终关头。",
            "quote": "“这场战争从一开始就是没有悬念的自杀。”", "characters": ["zhang_beihai", "ding_yi"]
        },
        {
            "id": "n30", "fabulaOrder": 30, "syuzhetOrder": 30, "eraIndex": 1, "timeLabel": "危机纪元205年",
            "lod": 1, "hostTrack": 3, "tracks": [0, 3],
            "shortTitle": "自然选择全速前进四", "title": "自然选择号深空叛逃：章北海按下前进四，星舰独立文明诞生",
            "valueCharge": "+ ➔ ++", "totem": "🚀 倒灌入人体的深海吸液保护液",
            "summary": "在全人类准备欢庆捕获三体探测器前夕，章北海锁死全舰控制系统，下令注入深海保护液，悍然推下“全速前进四”，战舰以最大过载呼啸逃离太阳系。四艘追踪舰追随而去，诞生了星舰文明火种。",
            "quote": "“自然选择号，前进四！原谅我，同志们，我必须为人类留下唯一的后裔！”",
            "spawnTracks": [{"trackId": 3, "fromTrack": 0, "label": "星舰文明分支"}],
            "characters": ["zhang_beihai"]
        },
        {
            "id": "n31", "fabulaOrder": 31, "syuzhetOrder": 31, "eraIndex": 1, "timeLabel": "危机纪元205年",
            "lod": 1, "hostTrack": 0, "tracks": [0, 4],
            "shortTitle": "水滴狂屠两千战舰", "title": "末日战役强相互水滴：丁仪灰飞烟灭，单挑三体横扫全歼联合舰队",
            "valueCharge": "++ ➔ --", "totem": "💧 3.5米绝对光滑无瑕的强相互作用力水滴",
            "summary": "丁仪近距离检视水滴发觉其为强相互作用力圣物，言未毕水滴骤起！以万分之几秒将丁仪蒸发，随后化作死神流星，在半小时内以不可思议的角速度连环撞穿太阳系两大舰队两千艘恒星级战舰，舰队化作连绵火海。",
            "quote": "“傻孩子们，快跑啊！……这不是礼物，这是死神的镰刀！”", "characters": ["ding_yi"]
        },
        {
            "id": "n32", "fabulaOrder": 32, "syuzhetOrder": 32, "eraIndex": 1, "timeLabel": "危机纪元205年",
            "lod": 1, "hostTrack": 3, "tracks": [3, 4],
            "shortTitle": "深空黑暗战役惨烈", "title": "深空黑暗战役自相残杀：次声波氢弹自残，冷血星舰文明催生",
            "valueCharge": "-- ➔ --", "totem": "☠️ 次声波氢弹无形致死的致命脉冲",
            "summary": "逃亡深空的五艘战舰因燃料与配件不足陷入黑暗森林死局。章北海犹豫迟疑片刻，终极号战舰抢先发动次声波氢弹偷袭。自然选择号全员阵亡，章北海临终叹息“都一样”，幸存舰整合为冷血深空星舰文明。",
            "quote": "“没关系的，都一样……终究有人活下去了。”", "characters": ["zhang_beihai"]
        },
        {
            "id": "n33", "fabulaOrder": 33, "syuzhetOrder": 33, "eraIndex": 1, "timeLabel": "危机纪元208年",
            "lod": 2, "hostTrack": 4, "tracks": [0, 4],
            "shortTitle": "咒语应验恒星被爆", "title": "187J3X1恒星咒语应验：未知光粒摧毁目标星，黑森理论彻底坐实",
            "valueCharge": "- ➔ ++", "totem": "💥 被光粒击穿引爆的炽热恒星残片",
            "summary": "天文学家惊骇发现罗辑当年咒语锁定的恒星187J3X1在几天前被一枚接近光速的微小粒子击中并引爆成白矮星。黑暗森林法则被铁一般的事实证实，被全人类唾弃的罗辑再次被神化接回指挥中枢。",
            "quote": "“那个星星被摧毁了！罗辑的咒语真的把一颗恒星给杀死了！”", "characters": ["luo_ji", "shi_qiang"]
        },
        {
            "id": "n34", "fabulaOrder": 34, "syuzhetOrder": 34, "eraIndex": 1, "timeLabel": "危机纪元208年",
            "lod": 1, "hostTrack": 0, "tracks": [0, 1, 4],
            "shortTitle": "雪地孤胆执剑对决", "title": "杨冬墓前孤胆手枪自指：罗辑雪地逼退三体，黑暗森林威慑确立",
            "valueCharge": "-- ➔ ++", "totem": "🔫 对准自己心脏的手枪与雪地手摇发射引线",
            "summary": "罗辑借开辟雪地工程在火星轨道部署核弹与油污，借手枪心跳传感器连接引线。在杨冬墓前罗辑举枪对准自己心脏：“我对三体世界说话！”三体智子退缩，水滴急刹转向，威慑纪元由此开启。",
            "quote": "“我，面壁者罗辑，现在对三体世界说话……如果我死了，引力波将立刻广播你们的世界！”", "characters": ["luo_ji", "sophon"]
        },

        # === ERA Ⅲ: 威慑与广播 (Nodes 35 - 43) ===
        {
            "id": "n35", "fabulaOrder": 35, "syuzhetOrder": 35, "eraIndex": 2, "timeLabel": "危机纪元4年",
            "lod": 2, "hostTrack": 2, "tracks": [0, 2],
            "shortTitle": "阶梯计划孤脑远征", "title": "PIA阶梯计划孤脑远征：托马斯·维德断然决断，程心送走云天明",
            "valueCharge": "+ ➔ -", "totem": "🧠 冷冻容器中漂浮的云天明活体大脑",
            "summary": "PIA局长维德提出以连续核爆光帆将人类信使加速至光速1%拦截三体舰队。因载荷限制只能剥离大脑。程心亲手推动安乐死状态下的云天明割取大脑射入深空，不久光帆偏航失联。",
            "quote": "“只送大脑！人类必须把一只眼睛插进三体世界的心脏！”", "characters": ["thomas_wade", "cheng_xin", "yun_tianming"]
        },
        {
            "id": "n36", "fabulaOrder": 36, "syuzhetOrder": 36, "eraIndex": 2, "timeLabel": "威慑纪元初",
            "lod": 3, "hostTrack": 1, "tracks": [0, 1],
            "shortTitle": "智子茶道女性化蜕变", "title": "和服智子精研茶道：人类社会女性化蜕变，和平麻痹丧失警惕",
            "valueCharge": "+ ➔ -", "totem": "🍵 细腻白瓷茶盏与柔美和服披肩",
            "summary": "威慑纪元下三体传输大量文化与艺术，智子化身为柔美日本艺妓传授茶道。两代和平后人类全面女性化与娇柔化，将罗辑视为冷酷凶残的暴君，迫切渴望一位慈爱的母性接班人。",
            "quote": "“宇宙是温柔的，三体人也是和平的艺术家，战争已是古老的荒诞。”", "characters": ["sophon", "luo_ji", "cheng_xin"]
        },
        {
            "id": "n37", "fabulaOrder": 37, "syuzhetOrder": 37, "eraIndex": 2, "timeLabel": "威慑纪元61年",
            "lod": 2, "hostTrack": 2, "tracks": [0, 2],
            "shortTitle": "维德街头狙杀未遂", "title": "执剑人竞选暗杀风云：维德街头开枪阻程心，失手被捕入狱",
            "valueCharge": "- ➔ -", "totem": "🔫 藏在风衣下的装配反物质子弹手枪",
            "summary": "程心苏醒并当选执剑人呼声最高。维德洞悉程心圣母性格必将招致灭顶之灾，在街头公然狙杀程心，程心重伤幸存，维德被捕判刑三十年。维德在牢中冷笑人类自掘坟墓。",
            "quote": "“你会毁了全人类的！你根本不知道自己面对的是什么！”", "characters": ["thomas_wade", "cheng_xin"]
        },
        {
            "id": "n38", "fabulaOrder": 38, "syuzhetOrder": 38, "eraIndex": 2, "timeLabel": "威慑纪元61年",
            "lod": 1, "hostTrack": 2, "tracks": [0, 1, 2],
            "shortTitle": "五十四秒弃剑沦陷", "title": "执剑人交接五十四秒奇袭：程心犹豫弃剑，水滴闪电击碎全人类发射台",
            "valueCharge": "++ ➔ --", "totem": "🗡️ 冰冷沉重的红色引力波发射开关控制柄",
            "summary": "82岁的罗辑在地下深处将执剑人开关交予程心。仅仅54秒后三颗水滴以光速扑来，程心绝望中无法承受同归于尽将全人类送葬的道德重负，痛哭弃剑！水滴闪电穿透并毁灭所有引力波发射台。",
            "quote": "“罗辑守了五十四年，而她只接手了五十四秒，全人类就成了奴隶。”", "characters": ["luo_ji", "cheng_xin", "sophon"]
        },
        {
            "id": "n39", "fabulaOrder": 39, "syuzhetOrder": 39, "eraIndex": 2, "timeLabel": "威慑后第1年",
            "lod": 2, "hostTrack": 1, "tracks": [1, 2],
            "shortTitle": "澳洲荒原绝境迁徙", "title": "四十亿大迁徙绝境：智子逼迁澳洲大屠杀，冷血宣判人皆粮食",
            "valueCharge": "-- ➔ --", "totem": "🇦🇺 荒无人烟断水断电的澳洲红土地",
            "summary": "三体彻底卸下伪装。智子挥舞武士刀斩首反抗军，强令全球四十亿人类全部迁入贫瘠的澳洲大陆，断水断电。智子在大典上狞笑宣告：“粮食确实不够，但粮食就在你们身边！”人相食地狱降临。",
            "quote": "“生存本来就是一种恩赐。在澳洲，你们自己就是粮食。”", "characters": ["sophon", "cheng_xin"]
        },
        {
            "id": "n40", "fabulaOrder": 40, "syuzhetOrder": 40, "eraIndex": 2, "timeLabel": "威慑纪元61年",
            "lod": 2, "hostTrack": 3, "tracks": [3, 4],
            "shortTitle": "四维空间翘曲魔戒", "title": "万有引力追击遭遇战：跌落四维空间碎片，关一帆目睹魔戒残骸",
            "valueCharge": "+ ➔ +", "totem": "🪐 展开在四维宏观世界中的墓碑巨环 (魔戒)",
            "summary": "万有引力号与两艘随行水滴追杀蓝色空间号。蓝色空间号进入四维翘曲点，关一帆惊叹于无限细节的四维宇宙，并与早已死亡的神级文明四维残骸“魔戒”对话，得知宇宙维度正在被不可逆降维打击。",
            "quote": "“海干了，鱼也就死了……把海弄干的鱼爬上了陆地，成了现在的你们。”", "characters": ["guan_yifan"]
        },
        {
            "id": "n41", "fabulaOrder": 41, "syuzhetOrder": 41, "eraIndex": 2, "timeLabel": "威慑纪元61年",
            "lod": 1, "hostTrack": 3, "tracks": [0, 3, 4],
            "shortTitle": "万有引力终极广播", "title": "万有引力号天线引爆：蓝色空间破坏水滴，向宇宙发出三体母星坐标",
            "valueCharge": "-- ➔ ++", "totem": "📡 穿越星际虚空激荡的引力波脉冲阵列",
            "summary": "蓝色空间号借助四维空间神出鬼没摧毁两颗水滴，并夺取万有引力号控制权。全体舰员以压倒性公投启动引力波天线，将三体星系三合坐标射向全宇宙！地球澳洲的屠杀戛然而止，三体舰队全线撤离。",
            "quote": "“坐标已发射！主的世界完了，我们的世界也完了，大家一起坠入深渊吧！”", "characters": ["guan_yifan", "sophon", "cheng_xin"]
        },
        {
            "id": "n42", "fabulaOrder": 42, "syuzhetOrder": 42, "eraIndex": 2, "timeLabel": "广播纪元3年",
            "lod": 1, "hostTrack": 4, "tracks": [1, 4],
            "shortTitle": "未知光粒轰碎母星", "title": "光粒贯穿三体母星：未知神级文明狙杀，三体三星化为死寂尘埃",
            "valueCharge": "- ➔ --", "totem": "☄️ 近光速贯穿恒星核心的致命光粒",
            "summary": "引力波广播后仅三年，未知神级文明的高速光粒贯穿三体星系的一颗恒星引爆大超新星。炽热物质席卷母星将其化为焦炭，三体文明母星毁灭，残存舰队化作无根幽灵流窜深空。",
            "quote": "“毁灭你，与你有何相干？三体母星已不复存在。”", "characters": ["sophon", "cheng_xin"]
        },
        {
            "id": "n43", "fabulaOrder": 43, "syuzhetOrder": 43, "eraIndex": 2, "timeLabel": "广播纪元7年",
            "lod": 1, "hostTrack": 2, "tracks": [0, 2],
            "shortTitle": "云端童话深奥天机", "title": "智子监视云端通话：云天明为程心讲三个童话，暗藏曲率光速玄机",
            "valueCharge": "- ➔ ++", "totem": "📖 《针眼画师》《饕餮鱼》与无重量小船",
            "summary": "云天明在智子全程严密监听下，通过全息视频向程心讲述了精心构思百年的三个童话故事。童话中以无重量小船暗喻光速曲率驱动推进，以针眼画师将人画入画中暗喻降维打击黑域法则。",
            "quote": "“我只能讲童话……程心，记住每一个字，记住无重量的肥皂小船。”", "characters": ["yun_tianming", "cheng_xin", "ai_aa"]
        },

        # === ERA Ⅳ: 掩体与归零 (Nodes 44 - 51) ===
        {
            "id": "n44", "fabulaOrder": 44, "syuzhetOrder": 44, "eraIndex": 3, "timeLabel": "掩体纪元11年",
            "lod": 2, "hostTrack": 0, "tracks": [0],
            "shortTitle": "木星背阳太空城建", "title": "巨行星掩蔽误判工程：全人类迁移至木星土星背阳面太空城",
            "valueCharge": "- ➔ +", "totem": "🏙️ 悬浮在木星巨大阴影中的太空巨城",
            "summary": "人类误判宇宙打击手段必为毁灭恒星的光粒，遂举全人类财富在木星、土星与海王星巨大背阳面建造数十座宏伟的太空浮空城，自以为找到高枕无忧的避难所，集体沉沦在虚妄安乐中。",
            "quote": "“只要木星庞大的身躯挡在身前，太阳就算爆炸也伤不到我们分毫！”", "characters": ["cheng_xin", "ai_aa"]
        },
        {
            "id": "n45", "fabulaOrder": 45, "syuzhetOrder": 45, "eraIndex": 3, "timeLabel": "掩体纪元35年",
            "lod": 1, "hostTrack": 2, "tracks": [0, 2],
            "shortTitle": "星环城对峙维德死", "title": "星环城反物质对峙：程心逼降维德，人类错失曲率光速生机",
            "valueCharge": "++ ➔ --", "totem": "⚡ 瞄准星环城的反物质反冲飞弹与激光行刑台",
            "summary": "维德暗中突破曲率引擎，武装星环城对抗联邦政府。被唤醒的程心行使终极否决权命令维德解除武装。维德履行多年前对程心的诺言放弃抵抗，被联邦法庭判处极刑激光蒸发，人类曲率生机断绝。",
            "quote": "“失去兽性，失去一切！程心，你又一次把人类推向了深渊……”", "characters": ["thomas_wade", "cheng_xin", "ai_aa"]
        },
        {
            "id": "n46", "fabulaOrder": 46, "syuzhetOrder": 46, "eraIndex": 3, "timeLabel": "掩体纪元67年",
            "lod": 3, "hostTrack": 0, "tracks": [0],
            "shortTitle": "两百岁罗辑冥王星", "title": "文明终极刻石留痕：两百岁罗辑冥王星守墓，看守地球艺术博物馆",
            "valueCharge": "+ ➔ +", "totem": "⛏️ 冰冻冥王星坚硬岩石上的石雕工兵铲",
            "summary": "人类唯一能保存信息十亿年的手段只有最古老的“把字刻在石头上”。两百岁高龄的罗辑独自坐镇极寒的冥王星地下，看守收纳了达·芬奇《蒙娜丽莎》与人类全套艺术品的地下博物馆。",
            "quote": "“把字刻在石头上。这就是文明唯一的墓志铭。”", "characters": ["luo_ji", "cheng_xin", "ai_aa"]
        },
        {
            "id": "n47", "fabulaOrder": 47, "syuzhetOrder": 47, "eraIndex": 3, "timeLabel": "掩体纪元67年",
            "lod": 2, "hostTrack": 4, "tracks": [4],
            "shortTitle": "歌者随手抛二向箔", "title": "未知母舰低熵体清理：歌者漫步哼唱短歌，随手向太阳系投掷二向箔",
            "valueCharge": "- ➔ --", "totem": "📜 一片长八厘米厚度为零晶莹剔透的二向箔薄片",
            "summary": "漫游在银河系边缘的低熵清理员歌者，在母舰档案中发现太阳系死角坐标。歌者发现该星系存在慢光速黑域潜质，顺手向仓库申请了一张最廉价的维度清理工具二向箔，轻轻抛向太阳系。",
            "quote": "“我看到了我的爱恋，我飞到她的身边，我递给她这一块二向箔，藏好自己，做好清理。”", "characters": ["singer"]
        },
        {
            "id": "n48", "fabulaOrder": 48, "syuzhetOrder": 48, "eraIndex": 3, "timeLabel": "掩体纪元68年",
            "lod": 1, "hostTrack": 0, "tracks": [0, 4],
            "shortTitle": "太阳系跌入二向箔", "title": "降维打击末日降临：太阳系三维跌入二维，化作无边宏伟画卷",
            "valueCharge": "-- ➔ --", "totem": "🌌 失去厚度绝对扁平的浩瀚水墨星系画卷",
            "summary": "木星背阳面避难所毫无作用！二向箔引力势阱将三维空间连绵不绝跌落为零厚度的二维平面。太阳、木星、地球与数十亿人类在光速二维化坍缩中失去了厚度，化作一幅壮绝宇宙的永恒水墨画卷。",
            "quote": "“这不是灾难，这是一场宏大的艺术创作。太阳系正在变成一张画。”", "characters": ["luo_ji", "cheng_xin", "ai_aa"]
        },
        {
            "id": "n49", "fabulaOrder": 49, "syuzhetOrder": 49, "eraIndex": 3, "timeLabel": "掩体纪元68年",
            "lod": 1, "hostTrack": 2, "tracks": [2],
            "shortTitle": "星环号曲率遁深空", "title": "唯一曲率星环号启航：罗辑诀别送走程心与艾AA，逃逸奔向DX3906",
            "valueCharge": "-- ➔ ++", "totem": "🚀 尾迹荡漾出空间曲率熨平波纹的星环号",
            "summary": "罗辑揭秘冥王星地下藏有维德当年秘密建成的唯一一艘曲率光速飞船星环号。罗辑坦然留守冥王星与太阳系一同二维化，程心与艾AA含泪登船，以光速突破二向箔逃逸速度，奔向DX3906恒星。",
            "quote": "“走吧，孩子们，替全人类把生命延续下去。”", "characters": ["luo_ji", "cheng_xin", "ai_aa"]
        },
        {
            "id": "n50", "fabulaOrder": 50, "syuzhetOrder": 50, "eraIndex": 3, "timeLabel": "银河纪元409年",
            "lod": 1, "hostTrack": 2, "tracks": [2, 3, 4],
            "shortTitle": "死线扩散错失沧海", "title": "DX3906死线破裂黑域：关一帆与程心坠入慢光速，错失云天明万年",
            "valueCharge": "++ ➔ --", "totem": "⌛ 每秒十几米极慢光速的幽暗死线黑洞",
            "summary": "程心与艾AA抵达DX3906行星偶遇关一帆，云天明飞船即将抵达。附近未知飞船触发死线破裂，光速骤降至每秒十几米形成黑域！程心飞船进入光速慢区，在时间膨胀中跨越了一千八百九十万年，终生与云天明错过。",
            "quote": "“我们在石头上留下了字，但我们终究错过了沧海桑田的一千八百九十万年。”", "characters": ["cheng_xin", "guan_yifan", "ai_aa", "yun_tianming"]
        },
        {
            "id": "n51", "fabulaOrder": 51, "syuzhetOrder": 51, "eraIndex": 3, "timeLabel": "时间尽头",
            "lod": 1, "hostTrack": 2, "tracks": [2, 4],
            "shortTitle": "六四七号小宇宙归零", "title": "终极宇宙归零之门：程心关一帆归还五公斤质量，留存小鱼生态球",
            "valueCharge": "- ➔ ++", "totem": "🐟 漂浮在虚空小宇宙中的发光金鱼玻璃生态球",
            "summary": "程心与关一帆进入云天明赠予的647号独立小宇宙避难。面对全宇宙归零者以百万种语言发出的宏大广播，程心毅然决定将小宇宙全部质量物质归还大宇宙以助其归零重生，仅留存一个装有游鱼与青草的五公斤玻璃生态球。",
            "quote": "“把质量交还给大宇宙吧，愿大宇宙能再次拥有新的坍缩与新生。”", "characters": ["cheng_xin", "guan_yifan", "yun_tianming"]
        }
    ]

    # SOP V3.1 Extensions: bookDossier and chapters
    chapters = get_v31_chapters() if get_v31_chapters else []
    dossier = get_v31_dossier() if get_v31_dossier else {}

    # Map chapterId to nodes
    node_to_chap = {}
    for ch in chapters:
        cid = ch["id"]
        for nid in ch["nodeIds"]:
            node_to_chap[nid] = cid

    for node in nodes:
        if node["id"] in node_to_chap:
            node["chapterId"] = node_to_chap[node["id"]]

    dataset = {
        "id": "three_body_epic",
        "title": title,
        "subtitle": subtitle,
        "topologyType": "git-polyphony",
        "defaultChronology": "fabula",
        "tracks": tracks,
        "eras": eras,
        "nodes": nodes,
        "characters": characters,
        "bookDossier": dossier,
        "chapters": chapters
    }

    out_dir = Path("d:/Project/VisualizeStory/test_outputs/three_body")
    out_dir.mkdir(parents=True, exist_ok=True)
    
    # 1. Write story_data.json
    json_path = out_dir / "story_data.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(dataset, f, ensure_ascii=False, indent=2)
    print(f"✅ Generated full story_data.json with {len(nodes)} nodes, {len(characters)} characters, {len(tracks)} tracks.")

    # 2. Write plot_ledger.md
    md_path = out_dir / "plot_ledger.md"
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# 《{title}》中间态结构化剧情账本 (Canonical Plot Ledger)\n\n")
        f.write(f"> **版本规格**：SOP V3.0 全景高密度版本（全书 51 个核心叙事节拍，覆盖《地球往事》《黑暗森林》《死神永生》三部曲全部核心脉络）\n\n")
        f.write("## 0. 叙事轨道设定 (Tracks)\n")
        f.write("| 轨道ID | 轨道名称 | 图标 | 主题色彩HEX | 叙事维度说明 |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- |\n")
        for t in tracks:
            f.write(f"| {t['id']} | {t['name']} | {t['icon']} | {t['color']} | 承载{t['name']}核心冲突与转折 |\n")
        
        f.write("\n## 1. 全局人物与信物对齐注册表 (Entity Registry)\n")
        f.write("| 唯一ID (`char_id`) | 标准名称 | 常见别名/外号 | 所属阵营/代际 | 核心信物 (`Totem`) | 弧光起点 ➔ 弧光终点 | 生平定位与因果作用 |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n")
        for cid, c in characters.items():
            f.write(f"| `{cid}` | {c['name']} | {c['en']} | {c['faction']} | {c['totem']} | {c['arc']} | {c['bio'][:60]}... |\n")
        
        f.write("\n## 2. 按篇章/纪元划分的核事件流水账 (Chronological & Narrative Beat Sheet)\n")
        for e_idx, era in enumerate(eras):
            f.write(f"\n### 纪元 {era['roman']}：{era['name']}（对应原著范围：{era['sub']}）\n")
            era_nodes = [n for n in nodes if n["eraIndex"] == e_idx]
            for n in era_nodes:
                f.write(f"* **[{n['id'].upper()}]**\n")
                f.write(f"  * **叙事序 (`syuzhetOrder`)**：{n['syuzhetOrder']} | **故事客观序 (`fabulaOrder`)**：{n['fabulaOrder']}\n")
                f.write(f"  * **时间刻度**：{n['timeLabel']}\n")
                f.write(f"  * **核心动作与不可逆转折**：{n['title']}\n")
                f.write(f"  * **价值负荷转换**：`{n['valueCharge']}`\n")
                f.write(f"  * **涉及人物 ID**：`[{', '.join(n['characters'])}]`\n")
                f.write(f"  * **视觉信物**：{n['totem']}\n")
                f.write(f"  * **原著金句**：“{n['quote']}”\n")
                f.write(f"  * **因果梗概**：{n['summary']}\n")
                f.write(f"  * **LOD**：{n['lod']}\n")

    print(f"✅ Generated full plot_ledger.md ({md_path.stat().st_size:,} bytes).")

if __name__ == '__main__':
    generate_full_three_body()
