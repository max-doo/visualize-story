# 《百年孤独》亲族事实账本

本文档记录布恩迪亚家族各代人物、结合、超验关系与同名消歧事实，作为 `story_data.json` 中 `genealogy` 命名空间的人工审校底稿。人物 id 与全局 `characters` 花名册一致；代际从 0 的超验层起算，1 为始祖代。文中不记录任何像素坐标，卡片位置、母线与 SVG 路径全部由 Python 编译器生成。

## 一、代际总表

| 代际 | 标签 | 本代人物 | 叙事职能 |
| :--- | :--- | :--- | :--- |
| 0 | 超验先知与亡灵 | 梅尔基亚德斯、普鲁邓希奥·阿吉拉尔 | 超出日常时间的先知与亡魂，负责预言、见证与推动迁徙。 |
| 1 | 创世始祖 | 何塞·阿尔卡蒂奥·布恩迪亚、乌尔苏拉·伊瓜兰 | 离开故乡、翻山建立马孔多的始祖夫妇，家族百年血脉的起点。 |
| 2 | 上校与姑妈 | 庇拉尔·特尔内拉、何塞·阿尔卡蒂奥 (二代长子)、丽贝卡、阿玛兰妲、奥雷里亚诺·布恩迪亚上校、蕾梅黛丝·摩斯科特、皮埃特罗·克雷斯皮 | 战争、守贞与情欲并置的一代；上校、阿玛兰妲与养女丽贝卡构成主干冲突。 |
| 3 | 暴君与私生 | 桑塔索菲亚·德·拉·皮埃达、阿尔卡蒂奥、奥雷里亚诺·何塞、十七个奥雷里亚诺 | 私生子与暴君的一代；阿尔卡蒂奥执政，奥雷里亚诺·何塞痴恋姑妈。 |
| 4 | 双生与王后 | 佩特拉·科特斯、何塞·阿尔卡蒂奥第二、奥雷里亚诺第二、费尔南达·德尔·卡皮奥、俏姑娘蕾梅黛丝 | 双胞胎、王后与情妇同处一代；牲畜奇迹、香蕉公司与家族奢靡在此交汇。 |
| 5 | 黄蝶与归雁 | 何塞·阿尔卡蒂奥 (五代长子)、蕾娜塔·蕾梅黛丝 (梅梅)、马乌里肖·巴比伦、阿玛兰妲·乌尔苏拉 | 黄蝶之恋与欧洲归雁的一代；梅梅失语、何塞·阿尔卡蒂奥虚耗、阿玛兰妲·乌尔苏拉归来。 |
| 6 | 密室破译 | 奥雷里亚诺·巴比伦 | 被锁在密室中的破译者，承担羊皮卷终局。 |
| 7 | 猪尾终局 | 长猪尾巴的奥雷里亚诺 (末代婴儿) | 百年预言应验的猪尾巴男婴，家族血脉的终点。 |

## 二、人物表

### 2.1 基础身份

| ID | 人物 | 代际 | 性别 | 同代序 | 微缩父母 | 侧翼 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `melquiades` | 梅尔基亚德斯 | 0 | 男 | 1 | 父: 不详 · 母: 不详 | left |
| `prudencio` | 普鲁邓希奥·阿吉拉尔 | 0 | 男 | 2 | 父: 不详 · 母: 不详 | right |
| `jab1` | 何塞·阿尔卡蒂奥·布恩迪亚 | 1 | 男 | 1 | 父: 不详 · 母: 不详 | center |
| `ursula` | 乌尔苏拉·伊瓜兰 | 1 | 女 | 2 | 父: 不详 · 母: 不详 | center |
| `ja2` | 何塞·阿尔卡蒂奥 (二代长子) | 2 | 男 | 2 | 父: 始祖 · 母: 乌尔苏拉 | center |
| `aureliano_col` | 奥雷里亚诺·布恩迪亚上校 | 2 | 男 | 5 | 父: 始祖 · 母: 乌尔苏拉 | center |
| `amaranta` | 阿玛兰妲 | 2 | 女 | 4 | 父: 始祖 · 母: 乌尔苏拉 | center |
| `rebeca` | 丽贝卡 | 2 | 女 | 3 | 父: 始祖(养) · 母: 乌尔苏拉 | center |
| `pilar` | 庇拉尔·特尔内拉 | 2 | 女 | 1 | 父: 不详 · 母: 不详 | left |
| `remedios_moscote` | 蕾梅黛丝·摩斯科特 | 2 | 女 | 6 | 父: 不详 · 母: 不详 | right |
| `pietro` | 皮埃特罗·克雷斯皮 | 2 | 男 | 7 | 父: 不详 · 母: 不详 | right |
| `arcadio` | 阿尔卡蒂奥 | 3 | 男 | 2 | 父: 二代长子 · 母: 庇拉尔 | center |
| `aureliano_jose` | 奥雷里亚诺·何塞 | 3 | 男 | 3 | 父: 上校 · 母: 庇拉尔 | center |
| `seventeen_aurelianos` | 十七个奥雷里亚诺 | 3 | 男 | 4 | 父: 上校 · 母: 十七女子 | right |
| `santa_sofia` | 桑塔索菲亚·德·拉·皮埃达 | 3 | 女 | 1 | 父: 不详 · 母: 不详 | left |
| `remedios_bella` | 俏姑娘蕾梅黛丝 | 4 | 女 | 5 | 父: 阿尔卡蒂奥 · 母: 桑塔索菲亚 | center |
| `ja_segundo` | 何塞·阿尔卡蒂奥第二 | 4 | 男 | 2 | 父: 阿尔卡蒂奥 · 母: 桑塔索菲亚 | center |
| `aureliano_second` | 奥雷里亚诺第二 | 4 | 男 | 3 | 父: 阿尔卡蒂奥 · 母: 桑塔索菲亚 | center |
| `fernanda` | 费尔南达·德尔·卡皮奥 | 4 | 女 | 4 | 父: 不详 · 母: 不详 | right |
| `petra` | 佩特拉·科特斯 | 4 | 女 | 1 | 父: 不详 · 母: 不详 | left |
| `meme` | 蕾娜塔·蕾梅黛丝 (梅梅) | 5 | 女 | 2 | 父: 奥雷里亚诺第二 · 母: 费尔南达 | center |
| `mauricio` | 马乌里肖·巴比伦 | 5 | 男 | 3 | 父: 不详 · 母: 不详 | right |
| `ja_papal` | 何塞·阿尔卡蒂奥 (五代长子) | 5 | 男 | 1 | 父: 奥雷里亚诺第二 · 母: 费尔南达 | center |
| `amaranta_ursula` | 阿玛兰妲·乌尔苏拉 | 5 | 女 | 4 | 父: 奥雷里亚诺第二 · 母: 费尔南达 | center |
| `aureliano_babilonia` | 奥雷里亚诺·巴比伦 | 6 | 男 | 1 | 父: 马乌里肖 · 母: 梅梅 | center |
| `last_aureliano` | 长猪尾巴的奥雷里亚诺 (末代婴儿) | 7 | 男 | 1 | 父: 巴比伦 · 母: 阿玛兰妲·乌 | center |

代号说明：`left` / `right` 为侧翼槽位，`center` 为主干中央通道。微缩父母只用于卡片底行，完整姓名与生平收在原位名片中。

### 2.2 双轨与墓志铭

| ID | 表层原型 | 灵魂原型 | 信物 | 墓志铭 |
| :--- | :--- | :--- | :--- | :--- |
| `melquiades` | 超验先知/亡灵 | 超验先知/亡灵 | 梵文羊皮卷与炼金实验室 | 写下家族百年预言 · 死后仍居老宅书房 |
| `prudencio` | 超验先知/亡灵 | 超验先知/亡灵 | 塞着茅草的咽喉伤口 | 斗鸡场被长矛穿喉 · 亡魂促使始祖远走 |
| `jab1` | 阿尔卡蒂奥系 | 阿尔卡蒂奥系 | 冰块、放大镜、星盘与栗子树 | 因斗鸡杀人而远走 · 晚年被捆栗子树下 · 黄花雨送葬 |
| `ursula` | 家族女性基石 | 家族女性基石 | 小糖动物与帆布贞操裤 | 撑起百年家业 · 失明后仍洞察轮回 · 缩成婴儿般死去 |
| `ja2` | 阿尔卡蒂奥系 | 阿尔卡蒂奥系 | 全身刺青、猎枪与寻母血迹 | 随吉普赛人远走 · 归来娶养妹 · 离奇枪声身亡 |
| `aureliano_col` | 奥雷里亚诺系 | 奥雷里亚诺系 | 纯金小金鱼与三米白粉笔圈 | 发动三十二场起义皆败 · 晚年熔铸小金鱼 · 栗树下死去 |
| `amaranta` | 家族女性基石 | 家族女性基石 | 黑纱绷带与亲手编织的寿衣 | 误杀童妻 · 拒婚致琴师自尽 · 织完寿衣当晚离世 |
| `rebeca` | 家族女性基石 | 家族女性基石 | 父母骨殖袋与花园湿泥土 | 携骨殖袋而来 · 嫁养兄后自我幽闭 · 孤独老死 |
| `pilar` | 外围配偶/情人 | 外围配偶/情人 | 占卜纸牌与黄金动物妓院 | 纸牌占卜见证百年 · 为两兄弟各生一子 · 活过一百四十五岁 |
| `remedios_moscote` | 外围配偶/情人 | 外围配偶/情人 | 白色百合花与洋娃娃 | 九岁被爱上 · 十四岁怀双胎误饮毒咖啡而死 |
| `pietro` | 外围配偶/情人 | 外围配偶/情人 | 自动钢琴与发条玩具 | 两度求婚皆落空 · 亡灵节割腕自尽 |
| `arcadio` | 阿尔卡蒂奥系 | 阿尔卡蒂奥系 | 自封元帅制服与行刑队墙垣 | 私生子不知身世 · 执政暴虐 · 行刑队前从容赴死 |
| `aureliano_jose` | 奥雷里亚诺系 | 奥雷里亚诺系 | 姑妈的蚊帐与宿命子弹 | 恋姑成痴 · 剧院门口中弹身亡 |
| `seventeen_aurelianos` | 奥雷里亚诺系 | 奥雷里亚诺系 | 额头永远洗不掉的圣灰十字 | 额头灰烬十字成索命标记 · 一夜之间尽遭暗杀 |
| `santa_sofia` | 外围配偶/情人 | 外围配偶/情人 | 沉默的家务与小包袱 | 无声侍奉四代 · 老宅衰败时拎包袱离去 |
| `remedios_bella` | 家族女性基石 | 家族女性基石 | 洁白亚麻床单与致命体香 | 不属尘世的美人 · 抓着床单白日飞升 |
| `ja_segundo` | 阿尔卡蒂奥系 | 奥雷里亚诺系 | 装满三千具尸体的两百节车厢 | 亲历三千工人屠杀 · 密室研读羊皮卷 · 与孪生兄弟同秒死去 |
| `aureliano_second` | 奥雷里亚诺系 | 阿尔卡蒂奥系 | 手风琴与糊满钞票的墙壁 | 牲畜暴增成巨富 · 与佩特拉相守 · 与孪生兄弟同秒死去 |
| `fernanda` | 外围配偶/情人 | 外围配偶/情人 | 黄金便盆与王后斗篷 | 以王后礼教囚禁大宅 · 晚年穿破旧王后礼服死去 |
| `petra` | 外围配偶/情人 | 外围配偶/情人 | 摇奖彩券与疯狂繁殖的牲畜 | 与双胞胎兄弟同度半生 · 牲畜奇迹之源 · 晚年以彩券供养旧家 |
| `meme` | 家族女性基石 | 家族女性基石 | 成群结队的黄蝴蝶与古钢琴 | 与马乌里肖相恋 · 被囚修道院 · 终生失语 |
| `mauricio` | 外围配偶/情人 | 外围配偶/情人 | 永不消散的黄蝴蝶群 | 黄蝶环绕的技工 · 被枪击碎脊椎 · 瘫痪后死去 |
| `ja_papal` | 阿尔卡蒂奥系 | 阿尔卡蒂奥系 | 乌尔苏拉床底的黄金窖藏 | 罗马虚耗而归 · 掘出黄金 · 浴池中被害 |
| `amaranta_ursula` | 家族女性基石 | 家族女性基石 | 丝绸项圈与红蚂蚁废墟中的玫瑰 | 自欧洲归来重振旧宅 · 与外甥乱伦 · 产下猪尾男婴后血崩而死 |
| `aureliano_babilonia` | 奥雷里亚诺系 | 奥雷里亚诺系 | 梅尔基亚德斯的梵文羊皮卷 | 密室破译羊皮卷 · 读到末行时随飓风消失 |
| `last_aureliano` | 宿命终局 | 宿命终局 | 卷曲的猪尾巴与红蚂蚁洪流 | 百年唯一的爱情结晶 · 生有猪尾巴 · 被红蚂蚁吃掉 |

第四代双胞胎的表层原型与灵魂原型刻意相反：何塞·阿尔卡蒂奥第二外表属于阿尔卡蒂奥系，灵魂却偏向奥雷里亚诺式的内省；奥雷里亚诺第二外表承袭奥雷里亚诺之名，灵魂却沉溺于阿尔卡蒂奥式的肉体狂欢。两人的名字自童年起就被互换，死亡后棺木又被错葬，双轨设计即是对这场身份错位的可视化。

## 三、结合表

| 结合 ID | 代 | 性质 | 双方 | 子女 | 铭牌 | 可信度 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `u_g1_jab1_ursula` | 1 | 明媒正娶 | 何塞·阿尔卡蒂奥·布恩迪亚 × 乌尔苏拉·伊瓜兰 | 何塞·阿尔卡蒂奥 (二代长子)、奥雷里亚诺·布恩迪亚上校、阿玛兰妲 | 表兄妹近亲通婚 · 猪尾恐惧 | 原著明确 |
| `u_g1_jab1_ursula_adoptive` | 1 | 收养 | 何塞·阿尔卡蒂奥·布恩迪亚 × 乌尔苏拉·伊瓜兰 | 丽贝卡 | 收养远亲孤女丽贝卡 | 原著明确 |
| `u_g2_ja2_rebeca` | 2 | 明媒正娶 | 何塞·阿尔卡蒂奥 (二代长子) × 丽贝卡 | 无 | 养兄妹成婚 · 狂欲 | 原著明确 |
| `u_g2_ja2_pilar` | 2 | 私通/同居 | 何塞·阿尔卡蒂奥 (二代长子) × 庇拉尔·特尔内拉 | 阿尔卡蒂奥 | 少年私情 · 生长子 | 原著明确 |
| `u_g2_aureliano_pilar` | 2 | 私通/同居 | 奥雷里亚诺·布恩迪亚上校 × 庇拉尔·特尔内拉 | 奥雷里亚诺·何塞 | 兄弟共用情人 · 生次子 | 原著明确 |
| `u_g2_aureliano_remedios` | 2 | 明媒正娶 | 奥雷里亚诺·布恩迪亚上校 × 蕾梅黛丝·摩斯科特 | 无 | 童妻早逝 · 双胎未生 | 原著明确 |
| `u_g3_amaranta_aureliano_jose` | 3 | 乱伦宿命 | 阿玛兰妲 × 奥雷里亚诺·何塞 | 无 | 姑侄畸恋 · 终未结合 | 原著明确 |
| `u_g3_arcadio_santa_sofia` | 3 | 私通/同居 | 阿尔卡蒂奥 × 桑塔索菲亚·德·拉·皮埃达 | 俏姑娘蕾梅黛丝、何塞·阿尔卡蒂奥第二、奥雷里亚诺第二 | 庇拉尔撮合 · 无名夫妻 | 原著明确 |
| `u_g4_aureliano_second_fernanda` | 4 | 明媒正娶 | 奥雷里亚诺第二 × 费尔南达·德尔·卡皮奥 | 何塞·阿尔卡蒂奥 (五代长子)、蕾娜塔·蕾梅黛丝 (梅梅)、阿玛兰妲·乌尔苏拉 | 狂欢节联姻 · 王后囚笼 | 原著明确 |
| `u_g4_aureliano_second_petra` | 4 | 私通/同居 | 奥雷里亚诺第二 × 佩特拉·科特斯 | 无 | 半生情妇 · 牲畜奇迹 | 原著明确 |
| `u_g4_ja_segundo_petra` | 4 | 私通/同居 | 何塞·阿尔卡蒂奥第二 × 佩特拉·科特斯 | 无 | 孪生共用情人 · 难辨彼此 | 原著明确 |
| `u_g5_meme_mauricio` | 5 | 私通/同居 | 蕾娜塔·蕾梅黛丝 (梅梅) × 马乌里肖·巴比伦 | 奥雷里亚诺·巴比伦 | 黄蝶幽会 · 雨夜枪声 | 原著明确 |
| `u_g6_amaranta_ursula_aureliano_babilonia` | 6 | 乱伦宿命 | 阿玛兰妲·乌尔苏拉 × 奥雷里亚诺·巴比伦 | 长猪尾巴的奥雷里亚诺 (末代婴儿) | 姨甥乱伦 · 百年终局 | 原著明确 |

### 未登记为结合实体的关系

- 皮埃特罗·克雷斯皮先后与丽贝卡、阿玛兰妲订婚，但两段婚约都未成婚，也无子女，因此不进入 `unions`。他的感情线只保留在人物资料中，避免把婚约误记为婚姻。
- 阿玛兰妲·乌尔苏拉与加斯东在小说中确有婚姻，但加斯东不在现有 `characters` 花名册中，二人也没有子女。为不破坏既有 id 引用、也不擅自扩写花名册，本次不登记该结合；阿玛兰妲·乌尔苏拉的生平字段仍保留“留欧归来”的事实。
- 十七个奥雷里亚诺由十七位未具名女子所生。母亲们没有角色 id，无法构成合法结合实体，故只在人物覆盖与消歧组中记录父系关系，不虚构配偶 id。
- 梅尔基亚德斯、普鲁邓希奥、庇拉尔、桑塔索菲亚、费尔南达、佩特拉、马乌里肖等人物在原著中没有可靠父母记载，微缩父母记为“不详”。
- 始祖夫妇名下有两个结合实体：一个登记三名亲生子女，另一个以 `adoptive` 登记养女丽贝卡。二者刻意分开，避免把收养关系写成血缘关系；校验器会对同一对配偶的多次出现给出提示，这是预期行为。

## 四、元叙事边表

| 边 ID | 源 | 目标 | 类型 | 铭牌 | 叙事含义 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `edge_ouroboros_curse` | 长猪尾巴的奥雷里亚诺 (末代婴儿) (`last_aureliano`) | 表兄妹近亲通婚 · 猪尾恐惧 (`u_g1_jab1_ursula`) | 宿命回环 | 猪尾男婴 → 始祖近亲原罪 | 百年预言应验：末代被红蚂蚁吃掉，家族随飓风抹去。 |
| `edge_prophecy_oracle` | 长猪尾巴的奥雷里亚诺 (末代婴儿) (`last_aureliano`) | 梅尔基亚德斯 (`melquiades`) | 先知预言 | 末代应验羊皮卷 | 奥雷里亚诺·巴比伦破译末行时，飓风抹去马孔多。 |
| `edge_fatal_duel_ghost` | 普鲁邓希奥·阿吉拉尔 (`prudencio`) | 何塞·阿尔卡蒂奥·布恩迪亚 (`jab1`) | 决斗亡魂 | 斗鸡一矛 · 亡魂促迁徙 | 普鲁邓希奥的亡魂迫使始祖夫妇翻山建立马孔多。 |

## 五、双胞胎反讽连接

| 连接 ID | A | B | 铭牌 |
| :--- | :--- | :--- | :--- |
| `twin_g4` | 何塞·阿尔卡蒂奥第二 (`ja_segundo`) | 奥雷里亚诺第二 (`aureliano_second`) | 童年换名游戏 · 错葬棺木 |

这条连接只用于第四代同代相邻的两张卡片，编译器会绘制一条莫比乌斯式弧线，提示两人自幼互换名字、死后又被错葬的身份悖论。

## 六、同名消歧组

### 奥雷里亚诺

- `aureliano_col` ① 上校 (G2)：发动32场起义
- `aureliano_jose` ② 上校长子 (G3)：痴恋姑妈 · 剧院中弹
- `seventeen_aurelianos` ③ 十七私生子 (G3)：额印灰烬十字 · 一夜被杀
- `aureliano_second` ④ 享乐大亨 (G4)：牲畜暴增狂欢
- `aureliano_babilonia` ⑤ 密室学者 (G6)：羊皮卷终局破译
- `last_aureliano` ⑥ 猪尾巴男婴 (G7)：百年终局被蚂蚁吃掉

### 何塞·阿尔卡蒂奥

- `jab1` ① 创世始祖 (G1)：建马孔多 · 捆于栗树
- `ja2` ② 二代长子 (G2)：刺青巨人 · 枪声身亡
- `ja_papal` ③ 五代长子 (G5)：伪神学博士 · 浴池溺亡

### 阿玛兰妲

- `amaranta` ① 姑妈 (G2)：黑纱寿衣 · 终生未嫁
- `amaranta_ursula` ② 留欧归雁 (G5)：留欧归雁 · 乱伦产子

### 蕾梅黛丝

- `remedios_moscote` ① 童妻 (G2)：十四岁中毒早逝
- `remedios_bella` ② 俏姑娘 (G4)：床单飞升
- `meme` ③ 梅梅 (G5)：黄蝶之恋 · 修道院失语

## 机器可读快照

下方 JSON 是完整的 `genealogy` 对象，不含 `layout`。`genealogy-import` 会优先提取该代码块合并回 `story_data.json`，再执行契约校验。

```json
{
  "version": "3.2",
  "dualTrackSystem": "buendia",
  "trackLabels": {
    "aureliano": "智识",
    "arcadio": "炽烈",
    "matriarch": "守护",
    "outsider": "外缘",
    "prophet": "先知",
    "destiny_climax": "终局"
  },
  "genZeroLabel": "超验层",
  "generations": [
    {
      "index": 0,
      "label": "超验先知与亡灵"
    },
    {
      "index": 1,
      "label": "创世始祖"
    },
    {
      "index": 2,
      "label": "上校与姑妈"
    },
    {
      "index": 3,
      "label": "暴君与私生"
    },
    {
      "index": 4,
      "label": "双生与王后"
    },
    {
      "index": 5,
      "label": "黄蝶与归雁"
    },
    {
      "index": 6,
      "label": "密室破译"
    },
    {
      "index": 7,
      "label": "猪尾终局"
    }
  ],
  "unions": {
    "u_g1_jab1_ursula": {
      "id": "u_g1_jab1_ursula",
      "generation": 1,
      "nature": "formal_marriage",
      "spouses": [
        "jab1",
        "ursula"
      ],
      "children": [
        "ja2",
        "aureliano_col",
        "amaranta"
      ],
      "label": "表兄妹近亲通婚 · 猪尾恐惧",
      "credibility": "canonical"
    },
    "u_g1_jab1_ursula_adoptive": {
      "id": "u_g1_jab1_ursula_adoptive",
      "generation": 1,
      "nature": "adoptive",
      "spouses": [
        "jab1",
        "ursula"
      ],
      "children": [
        "rebeca"
      ],
      "label": "收养远亲孤女丽贝卡",
      "credibility": "canonical"
    },
    "u_g2_ja2_rebeca": {
      "id": "u_g2_ja2_rebeca",
      "generation": 2,
      "nature": "formal_marriage",
      "spouses": [
        "ja2",
        "rebeca"
      ],
      "children": [],
      "label": "养兄妹成婚 · 狂欲",
      "credibility": "canonical"
    },
    "u_g2_ja2_pilar": {
      "id": "u_g2_ja2_pilar",
      "generation": 2,
      "nature": "illicit_liaison",
      "spouses": [
        "ja2",
        "pilar"
      ],
      "children": [
        "arcadio"
      ],
      "label": "少年私情 · 生长子",
      "credibility": "canonical"
    },
    "u_g2_aureliano_pilar": {
      "id": "u_g2_aureliano_pilar",
      "generation": 2,
      "nature": "illicit_liaison",
      "spouses": [
        "aureliano_col",
        "pilar"
      ],
      "children": [
        "aureliano_jose"
      ],
      "label": "兄弟共用情人 · 生次子",
      "credibility": "canonical"
    },
    "u_g2_aureliano_remedios": {
      "id": "u_g2_aureliano_remedios",
      "generation": 2,
      "nature": "formal_marriage",
      "spouses": [
        "aureliano_col",
        "remedios_moscote"
      ],
      "children": [],
      "label": "童妻早逝 · 双胎未生",
      "credibility": "canonical"
    },
    "u_g3_amaranta_aureliano_jose": {
      "id": "u_g3_amaranta_aureliano_jose",
      "generation": 3,
      "nature": "incestuous_passion",
      "spouses": [
        "amaranta",
        "aureliano_jose"
      ],
      "children": [],
      "label": "姑侄畸恋 · 终未结合",
      "credibility": "canonical"
    },
    "u_g3_arcadio_santa_sofia": {
      "id": "u_g3_arcadio_santa_sofia",
      "generation": 3,
      "nature": "illicit_liaison",
      "spouses": [
        "arcadio",
        "santa_sofia"
      ],
      "children": [
        "remedios_bella",
        "ja_segundo",
        "aureliano_second"
      ],
      "label": "庇拉尔撮合 · 无名夫妻",
      "credibility": "canonical"
    },
    "u_g4_aureliano_second_fernanda": {
      "id": "u_g4_aureliano_second_fernanda",
      "generation": 4,
      "nature": "formal_marriage",
      "spouses": [
        "aureliano_second",
        "fernanda"
      ],
      "children": [
        "ja_papal",
        "meme",
        "amaranta_ursula"
      ],
      "label": "狂欢节联姻 · 王后囚笼",
      "credibility": "canonical"
    },
    "u_g4_aureliano_second_petra": {
      "id": "u_g4_aureliano_second_petra",
      "generation": 4,
      "nature": "illicit_liaison",
      "spouses": [
        "aureliano_second",
        "petra"
      ],
      "children": [],
      "label": "半生情妇 · 牲畜奇迹",
      "credibility": "canonical"
    },
    "u_g4_ja_segundo_petra": {
      "id": "u_g4_ja_segundo_petra",
      "generation": 4,
      "nature": "illicit_liaison",
      "spouses": [
        "ja_segundo",
        "petra"
      ],
      "children": [],
      "label": "孪生共用情人 · 难辨彼此",
      "credibility": "canonical"
    },
    "u_g5_meme_mauricio": {
      "id": "u_g5_meme_mauricio",
      "generation": 5,
      "nature": "illicit_liaison",
      "spouses": [
        "meme",
        "mauricio"
      ],
      "children": [
        "aureliano_babilonia"
      ],
      "label": "黄蝶幽会 · 雨夜枪声",
      "credibility": "canonical"
    },
    "u_g6_amaranta_ursula_aureliano_babilonia": {
      "id": "u_g6_amaranta_ursula_aureliano_babilonia",
      "generation": 6,
      "nature": "incestuous_passion",
      "spouses": [
        "amaranta_ursula",
        "aureliano_babilonia"
      ],
      "children": [
        "last_aureliano"
      ],
      "label": "姨甥乱伦 · 百年终局",
      "credibility": "canonical"
    }
  },
  "metanarrativeEdges": [
    {
      "id": "edge_ouroboros_curse",
      "source": "last_aureliano",
      "target": "u_g1_jab1_ursula",
      "type": "curse_ouroboros_loop",
      "label": "猪尾男婴 → 始祖近亲原罪",
      "narrativeMeaning": "百年预言应验：末代被红蚂蚁吃掉，家族随飓风抹去。",
      "visualStyle": {
        "strokePattern": "pulsing_solid",
        "colorToken": "crimson",
        "glowRadius": 6
      }
    },
    {
      "id": "edge_prophecy_oracle",
      "source": "last_aureliano",
      "target": "melquiades",
      "type": "prophecy_oracle",
      "label": "末代应验羊皮卷",
      "narrativeMeaning": "奥雷里亚诺·巴比伦破译末行时，飓风抹去马孔多。",
      "visualStyle": {
        "strokePattern": "dotted",
        "colorToken": "violet",
        "glowRadius": 4
      }
    },
    {
      "id": "edge_fatal_duel_ghost",
      "source": "prudencio",
      "target": "jab1",
      "type": "fatal_duel_ghost",
      "label": "斗鸡一矛 · 亡魂促迁徙",
      "narrativeMeaning": "普鲁邓希奥的亡魂迫使始祖夫妇翻山建立马孔多。",
      "visualStyle": {
        "strokePattern": "wavy_dash",
        "colorToken": "teal",
        "glowRadius": 3
      }
    }
  ],
  "twinLinks": [
    {
      "id": "twin_g4",
      "a": "ja_segundo",
      "b": "aureliano_second",
      "label": "童年换名游戏 · 错葬棺木"
    }
  ],
  "characterOverrides": {
    "melquiades": {
      "generation": 0,
      "gender": "male",
      "birthOrder": 1,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "prophet",
      "soulTrack": "prophet",
      "flankSide": "left",
      "totemSymbol": "梵文羊皮卷与炼金实验室",
      "epitaph": "写下家族百年预言 · 死后仍居老宅书房",
      "signatureQuote": "“家族的第一个人被捆在树上，最后一个人正被蚂蚁吃掉。”"
    },
    "prudencio": {
      "generation": 0,
      "gender": "male",
      "birthOrder": 2,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "prophet",
      "soulTrack": "prophet",
      "flankSide": "right",
      "totemSymbol": "塞着茅草的咽喉伤口",
      "epitaph": "斗鸡场被长矛穿喉 · 亡魂促使始祖远走",
      "signatureQuote": "“两个昔日的仇敌在死亡与疯癫的荒漠中成了最亲密的旅伴。”"
    },
    "jab1": {
      "generation": 1,
      "gender": "male",
      "birthOrder": 1,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "arcadio",
      "soulTrack": "arcadio",
      "flankSide": "center",
      "totemSymbol": "冰块、放大镜、星盘与栗子树",
      "epitaph": "因斗鸡杀人而远走 · 晚年被捆栗子树下 · 黄花雨送葬",
      "signatureQuote": "“世界上正在发生不可思议的事情，就在河对岸已经有各种魔法机器，而我们却还像驴子一样生活。”"
    },
    "ursula": {
      "generation": 1,
      "gender": "female",
      "birthOrder": 2,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "小糖动物与帆布贞操裤",
      "epitaph": "撑起百年家业 · 失明后仍洞察轮回 · 缩成婴儿般死去",
      "signatureQuote": "“时间不是在流逝，而是在原地打转。”"
    },
    "ja2": {
      "generation": 2,
      "gender": "male",
      "birthOrder": 2,
      "microParents": {
        "father": "始祖",
        "mother": "乌尔苏拉"
      },
      "apparentTrack": "arcadio",
      "soulTrack": "arcadio",
      "flankSide": "center",
      "totemSymbol": "全身刺青、猎枪与寻母血迹",
      "epitaph": "随吉普赛人远走 · 归来娶养妹 · 离奇枪声身亡",
      "signatureQuote": "“一条鲜血的细流从门下涌出，穿过街道和客厅，一直流到乌尔苏拉脚边。”"
    },
    "aureliano_col": {
      "generation": 2,
      "gender": "male",
      "birthOrder": 5,
      "microParents": {
        "father": "始祖",
        "mother": "乌尔苏拉"
      },
      "apparentTrack": "aureliano",
      "soulTrack": "aureliano",
      "flankSide": "center",
      "totemSymbol": "纯金小金鱼与三米白粉笔圈",
      "epitaph": "发动三十二场起义皆败 · 晚年熔铸小金鱼 · 栗树下死去",
      "signatureQuote": "“骄傲把你引向了歧途，你现在比以往任何时候都更害怕孤独。”"
    },
    "amaranta": {
      "generation": 2,
      "gender": "female",
      "birthOrder": 4,
      "microParents": {
        "father": "始祖",
        "mother": "乌尔苏拉"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "黑纱绷带与亲手编织的寿衣",
      "epitaph": "误杀童妻 · 拒婚致琴师自尽 · 织完寿衣当晚离世",
      "signatureQuote": "“她对丽贝卡的恨，比她对皮埃特罗·克雷斯皮的爱还要深沉持久。”"
    },
    "rebeca": {
      "generation": 2,
      "gender": "female",
      "birthOrder": 3,
      "microParents": {
        "father": "始祖(养)",
        "mother": "乌尔苏拉"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "父母骨殖袋与花园湿泥土",
      "epitaph": "携骨殖袋而来 · 嫁养兄后自我幽闭 · 孤独老死",
      "signatureQuote": "“每当陷入绝望的思念，她便偷偷去花园里大把吞吃潮湿的泥土和墙皮。”"
    },
    "pilar": {
      "generation": 2,
      "gender": "female",
      "birthOrder": 1,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "left",
      "totemSymbol": "占卜纸牌与黄金动物妓院",
      "epitaph": "纸牌占卜见证百年 · 为两兄弟各生一子 · 活过一百四十五岁",
      "signatureQuote": "“百年来的纸牌秘密告诉她，这个家族的历史不过是一连串不可逆转的重复。”"
    },
    "remedios_moscote": {
      "generation": 2,
      "gender": "female",
      "birthOrder": 6,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "right",
      "totemSymbol": "白色百合花与洋娃娃",
      "epitaph": "九岁被爱上 · 十四岁怀双胎误饮毒咖啡而死",
      "signatureQuote": "“她像一缕最温柔的微风吹进了这座充满疯癫与怨恨的宅院。”"
    },
    "pietro": {
      "generation": 2,
      "gender": "male",
      "birthOrder": 7,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "right",
      "totemSymbol": "自动钢琴与发条玩具",
      "epitaph": "两度求婚皆落空 · 亡灵节割腕自尽",
      "signatureQuote": "“他金黄的卷发和忧郁的礼仪，在布恩迪亚家的女人们心中掀起了一场毁灭性的风暴。”"
    },
    "arcadio": {
      "generation": 3,
      "gender": "male",
      "birthOrder": 2,
      "microParents": {
        "father": "二代长子",
        "mother": "庇拉尔"
      },
      "apparentTrack": "arcadio",
      "soulTrack": "arcadio",
      "flankSide": "center",
      "totemSymbol": "自封元帅制服与行刑队墙垣",
      "epitaph": "私生子不知身世 · 执政暴虐 · 行刑队前从容赴死",
      "signatureQuote": "“告诉我的妻子，给女儿取名乌尔苏拉，给儿子取名何塞·阿尔卡蒂奥……自由党万岁！”"
    },
    "aureliano_jose": {
      "generation": 3,
      "gender": "male",
      "birthOrder": 3,
      "microParents": {
        "father": "上校",
        "mother": "庇拉尔"
      },
      "apparentTrack": "aureliano",
      "soulTrack": "aureliano",
      "flankSide": "center",
      "totemSymbol": "姑妈的蚊帐与宿命子弹",
      "epitaph": "恋姑成痴 · 剧院门口中弹身亡",
      "signatureQuote": "“哪怕去到罗马向教皇下跪，我也要娶阿玛兰妲为妻。”"
    },
    "seventeen_aurelianos": {
      "generation": 3,
      "gender": "male",
      "birthOrder": 4,
      "microParents": {
        "father": "上校",
        "mother": "十七女子"
      },
      "apparentTrack": "aureliano",
      "soulTrack": "aureliano",
      "flankSide": "right",
      "totemSymbol": "额头永远洗不掉的圣灰十字",
      "epitaph": "额头灰烬十字成索命标记 · 一夜之间尽遭暗杀",
      "signatureQuote": "“他们的额头上都被画上了一个永远洗不掉的灰烬十字，那是死神辨认猎物的记号。”"
    },
    "santa_sofia": {
      "generation": 3,
      "gender": "female",
      "birthOrder": 1,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "left",
      "totemSymbol": "沉默的家务与小包袱",
      "epitaph": "无声侍奉四代 · 老宅衰败时拎包袱离去",
      "signatureQuote": "“她仿佛根本不存在，只有在需要她干活的时候人们才会想起她。”"
    },
    "remedios_bella": {
      "generation": 4,
      "gender": "female",
      "birthOrder": 5,
      "microParents": {
        "father": "阿尔卡蒂奥",
        "mother": "桑塔索菲亚"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "洁白亚麻床单与致命体香",
      "epitaph": "不属尘世的美人 · 抓着床单白日飞升",
      "signatureQuote": "“俏姑娘蕾梅黛丝并不是一个属于这个世界的人，她游离于一切世俗规矩之外。”"
    },
    "ja_segundo": {
      "generation": 4,
      "gender": "male",
      "birthOrder": 2,
      "microParents": {
        "father": "阿尔卡蒂奥",
        "mother": "桑塔索菲亚"
      },
      "apparentTrack": "arcadio",
      "soulTrack": "aureliano",
      "flankSide": "center",
      "totemSymbol": "装满三千具尸体的两百节车厢",
      "epitaph": "亲历三千工人屠杀 · 密室研读羊皮卷 · 与孪生兄弟同秒死去",
      "signatureQuote": "“记住，他们一共是三千多人，全都被扔进了大海！”"
    },
    "aureliano_second": {
      "generation": 4,
      "gender": "male",
      "birthOrder": 3,
      "microParents": {
        "father": "阿尔卡蒂奥",
        "mother": "桑塔索菲亚"
      },
      "apparentTrack": "aureliano",
      "soulTrack": "arcadio",
      "flankSide": "center",
      "totemSymbol": "手风琴与糊满钞票的墙壁",
      "epitaph": "牲畜暴增成巨富 · 与佩特拉相守 · 与孪生兄弟同秒死去",
      "signatureQuote": "“请让开吧，母牛们，生命短暂啊！”"
    },
    "fernanda": {
      "generation": 4,
      "gender": "female",
      "birthOrder": 4,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "right",
      "totemSymbol": "黄金便盆与王后斗篷",
      "epitaph": "以王后礼教囚禁大宅 · 晚年穿破旧王后礼服死去",
      "signatureQuote": "“她把高原城市阴冷墓室般的礼教规矩带进了马孔多，关上了老宅所有的窗户。”"
    },
    "petra": {
      "generation": 4,
      "gender": "female",
      "birthOrder": 1,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "left",
      "totemSymbol": "摇奖彩券与疯狂繁殖的牲畜",
      "epitaph": "与双胞胎兄弟同度半生 · 牲畜奇迹之源 · 晚年以彩券供养旧家",
      "signatureQuote": "“她那美洲豹般炽热躯体的爱，让母马一胎生三驹，母鸡一天下两次蛋。”"
    },
    "meme": {
      "generation": 5,
      "gender": "female",
      "birthOrder": 2,
      "microParents": {
        "father": "奥雷里亚诺第二",
        "mother": "费尔南达"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "成群结队的黄蝴蝶与古钢琴",
      "epitaph": "与马乌里肖相恋 · 被囚修道院 · 终生失语",
      "signatureQuote": "“从她爱上马乌里肖的那一刻起，无论她走到哪里，身边总有成群的黄蝴蝶翩翩飞舞。”"
    },
    "mauricio": {
      "generation": 5,
      "gender": "male",
      "birthOrder": 3,
      "microParents": {
        "father": "不详",
        "mother": "不详"
      },
      "apparentTrack": "outsider",
      "soulTrack": "outsider",
      "flankSide": "right",
      "totemSymbol": "永不消散的黄蝴蝶群",
      "epitaph": "黄蝶环绕的技工 · 被枪击碎脊椎 · 瘫痪后死去",
      "signatureQuote": "“他翻开浴室屋顶瓦片准备见心上人时，被一颗子弹打碎了脊梁，余生从未喊过一声疼。”"
    },
    "ja_papal": {
      "generation": 5,
      "gender": "male",
      "birthOrder": 1,
      "microParents": {
        "father": "奥雷里亚诺第二",
        "mother": "费尔南达"
      },
      "apparentTrack": "arcadio",
      "soulTrack": "arcadio",
      "flankSide": "center",
      "totemSymbol": "乌尔苏拉床底的黄金窖藏",
      "epitaph": "罗马虚耗而归 · 掘出黄金 · 浴池中被害",
      "signatureQuote": "“乌尔苏拉藏了半个世纪的黄金，最终成了溺死他的催命符。”"
    },
    "amaranta_ursula": {
      "generation": 5,
      "gender": "female",
      "birthOrder": 4,
      "microParents": {
        "father": "奥雷里亚诺第二",
        "mother": "费尔南达"
      },
      "apparentTrack": "matriarch",
      "soulTrack": "matriarch",
      "flankSide": "center",
      "totemSymbol": "丝绸项圈与红蚂蚁废墟中的玫瑰",
      "epitaph": "自欧洲归来重振旧宅 · 与外甥乱伦 · 产下猪尾男婴后血崩而死",
      "signatureQuote": "“他们在摇摇欲坠、红蚂蚁横行的老宅里，用疯狂的爱欲对抗着整个世界的毁灭。”"
    },
    "aureliano_babilonia": {
      "generation": 6,
      "gender": "male",
      "birthOrder": 1,
      "microParents": {
        "father": "马乌里肖",
        "mother": "梅梅"
      },
      "apparentTrack": "aureliano",
      "soulTrack": "aureliano",
      "flankSide": "center",
      "totemSymbol": "梅尔基亚德斯的梵文羊皮卷",
      "epitaph": "密室破译羊皮卷 · 读到末行时随飓风消失",
      "signatureQuote": "“在读到羊皮卷最后一页之前，他已经明白自己永远走不出这间房间了。”"
    },
    "last_aureliano": {
      "generation": 7,
      "gender": "male",
      "birthOrder": 1,
      "microParents": {
        "father": "巴比伦",
        "mother": "阿玛兰妲·乌"
      },
      "apparentTrack": "destiny_climax",
      "soulTrack": "destiny_climax",
      "flankSide": "center",
      "totemSymbol": "卷曲的猪尾巴与红蚂蚁洪流",
      "epitaph": "百年唯一的爱情结晶 · 生有猪尾巴 · 被红蚂蚁吃掉",
      "signatureQuote": "“他是百年里唯一一个由于爱情而非傲慢或怨恨受孕诞生的布恩迪亚，却注定终结整个家族。”"
    }
  },
  "disambiguationHub": [
    {
      "groupName": "奥雷里亚诺",
      "members": [
        {
          "id": "aureliano_col",
          "label": "① 上校 (G2)",
          "summary": "发动32场起义"
        },
        {
          "id": "aureliano_jose",
          "label": "② 上校长子 (G3)",
          "summary": "痴恋姑妈 · 剧院中弹"
        },
        {
          "id": "seventeen_aurelianos",
          "label": "③ 十七私生子 (G3)",
          "summary": "额印灰烬十字 · 一夜被杀"
        },
        {
          "id": "aureliano_second",
          "label": "④ 享乐大亨 (G4)",
          "summary": "牲畜暴增狂欢"
        },
        {
          "id": "aureliano_babilonia",
          "label": "⑤ 密室学者 (G6)",
          "summary": "羊皮卷终局破译"
        },
        {
          "id": "last_aureliano",
          "label": "⑥ 猪尾巴男婴 (G7)",
          "summary": "百年终局被蚂蚁吃掉"
        }
      ]
    },
    {
      "groupName": "何塞·阿尔卡蒂奥",
      "members": [
        {
          "id": "jab1",
          "label": "① 创世始祖 (G1)",
          "summary": "建马孔多 · 捆于栗树"
        },
        {
          "id": "ja2",
          "label": "② 二代长子 (G2)",
          "summary": "刺青巨人 · 枪声身亡"
        },
        {
          "id": "ja_papal",
          "label": "③ 五代长子 (G5)",
          "summary": "伪神学博士 · 浴池溺亡"
        }
      ]
    },
    {
      "groupName": "阿玛兰妲",
      "members": [
        {
          "id": "amaranta",
          "label": "① 姑妈 (G2)",
          "summary": "黑纱寿衣 · 终生未嫁"
        },
        {
          "id": "amaranta_ursula",
          "label": "② 留欧归雁 (G5)",
          "summary": "留欧归雁 · 乱伦产子"
        }
      ]
    },
    {
      "groupName": "蕾梅黛丝",
      "members": [
        {
          "id": "remedios_moscote",
          "label": "① 童妻 (G2)",
          "summary": "十四岁中毒早逝"
        },
        {
          "id": "remedios_bella",
          "label": "② 俏姑娘 (G4)",
          "summary": "床单飞升"
        },
        {
          "id": "meme",
          "label": "③ 梅梅 (G5)",
          "summary": "黄蝶之恋 · 修道院失语"
        }
      ]
    }
  ]
}
```
