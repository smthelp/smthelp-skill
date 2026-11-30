# Batch 4 (Jason's "第3批", V022-V031): insertion machines, new themes. Facts: Drive "Odd FormInsertion Machine/AGENTS.md" v2 (copy ../batch3/sources/oddform_AGENTS.md).
V=[]
def vid(id,slug,title,triad,slogan,shots):
    V.append(dict(id=id,slug=slug,title=title,triad=triad,slogan=slogan,shots=shots+[{'kind':'end','en':'Send us your board and BOM on WhatsApp.','zh':'把板子和BOM发给我们，免费评估。'}]))
vid('V022','s-70dl-odd-form-inserter',('S-70DL 异形插件机','S-70DL odd-form inserter'),(('变压器','连接器','电感'),('Transformers','Connectors','Inductors')),'Odd shapes. Steady rhythm.',[
 dict(kind='hook',en='Transformers, connectors and inductors still go in by hand?',zh='变压器、连接器、电感，还在手工插？',items=[['insertion-head','multi-head']]),
 dict(kind='triad',items=[['gripper','insertion-head']]),
 dict(kind='normal',en='S-70DL takes odd-form parts from tube, tray, bulk or tape.',zh='S-70DL可从管装、托盘、散装、编带取异形件。',lab=('管装 · 托盘 · 散装 · 编带','Tube · tray · bulk · tape'),items=[['tube-feeder','tray-feeder'],['bowl-feeder','bulk']]),
 dict(kind='normal',en='Big capacitors, transformers, terminals and inductors, on one machine.',zh='大电容、变压器、端子、电感，一台机搞定。',lab=('大电容 · 变压器 · 端子 · 电感','Big caps · transformers · terminals · inductors'),items=[['capacitor'],['terminal-faston','connector']]),
 dict(kind='card',en='About 4000 parts an hour, or 0.9 seconds per part on average for evaluation.',zh='评估速率约每小时4000件，平均每件0.9秒。',card=('≈4000 CPH\\N平均 0.9 s/件（评估速率）','≈4000 CPH\\Navg 0.9 s/part (evaluation rate)'),items=[['insertion-head']]),
 dict(kind='normal',en='Heavy or large parts take 0.9 to 1.3 seconds each.',zh='重大件每件0.9到1.3秒。',lab=('重大件 0.9–1.3 s/件','Heavy parts 0.9–1.3 s each'),items=[['capacitor','insertion-head']]),
 dict(kind='normal',en='In an LED driver line case, the radial machine, not the odd-form machines, was the bottleneck.',zh='LED驱动板整线案例里，瓶颈在立式机，不在异形机。',lab=('客户案例：瓶颈在立式机','Case: radial was the bottleneck'),items=[['line','conveyor'],['radial-taped']]),
 dict(kind='list',en='Transformers. Connectors. Terminals. Large capacitors. Inductors.',zh='变压器、连接器、端子、大电容、电感。',
      labs=[('变压器','Transformers',['transformer','insertion-head']),('连接器','Connectors',['connector']),('端子','Terminals',['terminal-faston']),('大电容','Large capacitors',['capacitor']),('电感','Inductors',['multi-head','pcb-closeup'])]),
 dict(kind='normal',en='Send a photo of your board, and we estimate the line within plus or minus five percent.',zh='发来PCBA照片，整线产能估算误差约正负5%。',lab=('照片评估法 · 误差 ≈±5%','Photo evaluation · about ±5%'),items=[['finished-board','pcb-closeup']]),
])
vid('V023','s-3010-radial-inserter',('S-3010 立式插件机','S-3010 radial inserter'),(('2.5','5.0','7.5 / 10'),('2.5','5.0','7.5 / 10')),'Radial parts, right on pitch.',[
 dict(kind='hook',en='Radial capacitors and LEDs by the thousand, every shift.',zh='立式电容、LED，每个班成千上万颗。',items=[['radial-taped']]),
 dict(kind='triad',items=[['radial-taped','tape-feeder']]),
 dict(kind='normal',en='S-3010 inserts radial taped parts straight from the reel.',zh='S-3010直接从编带插立式元件。',lab=('立式编带直插','Straight from radial tape'),items=[['radial-taped'],['tape-feeder']]),
 dict(kind='normal',en='Pitch 2.5, 5.0, 7.5 or 10.0 millimetres.',zh='脚距2.5、5.0、7.5、10.0毫米。',lab=('脚距 2.5 / 5.0 / 7.5 / 10.0 mm','Pitch 2.5 / 5.0 / 7.5 / 10.0 mm'),items=[['radial-taped','pcb-closeup']]),
 dict(kind='card',en='About 9000 parts an hour, including board loading and fiducial marks.',zh='约每小时9000件，已含进出板和Mark识别。',card=('≈9000 CPH\\N含进出板 + Mark','≈9000 CPH\\Nincl. board load + marks'),items=[['radial-taped','conveyor']]),
 dict(kind='normal',en='Body height up to 20 millimetres and diameter up to 10.',zh='元件本体高度不超过20毫米，直径不超过10毫米。',lab=('本体高 ≤20 mm · 直径 ≤10 mm','Height ≤20 mm · diameter ≤10 mm'),items=[['radial-taped']]),
 dict(kind='normal',en='Inward or outward cut-clinch keeps short leads tight on dense LED boards.',zh='内弯或外弯剪脚，适合高密度LED板的短脚元件。',lab=('内 / 外弯剪脚 · 高密度 LED','In/out cut-clinch · dense LED'),items=[['clinch','pcb-closeup']]),
 dict(kind='list',en='Electrolytic capacitors. LEDs. Ceramic capacitors. Transistors.',zh='电解电容、LED、瓷片电容、三极管。',
      labs=[('电解电容','Electrolytic capacitors',['capacitor','radial-taped']),('LED','LEDs',['radial-taped','led']),('瓷片电容','Ceramic capacitors',['radial-taped']),('三极管','Transistors',['radial-taped','pcb-closeup'])]),
 dict(kind='normal',en='Pair it with odd-form machines, and balance the line to the slowest station.',zh='与异形机组线，按最慢工位做线平衡。',lab=('与异形机组线 · 线平衡','Pair with odd-form · balance the line'),items=[['line','conveyor']]),
])
vid('V024','feeders-by-packaging',('按包装选供料器','Pick the feeder by packaging'),(('振动盘','编带','管装'),('Bowl','Tape','Tube')),'Every package gets its own feeder.',[
 dict(kind='hook',en="Packaging, not shape, decides how a part gets fed.",zh='元件怎么供料，看包装，不看形状。',items=[['bowl-feeder']]),
 dict(kind='triad',items=[['bowl-feeder','tape-feeder']]),
 dict(kind='normal',en='Bulk parts go to a vibratory bowl, which can also sort polarity.',zh='散装元件用振动盘，还能识别极性。',lab=('散装 → 振动盘（可识别极性）','Bulk → bowl (polarity sorting)'),items=[['bowl-feeder'],['bulk']]),
 dict(kind='normal',en='Taped radial and axial parts go to tape feeders, up to 22.5 millimetre pitch.',zh='立式卧式编带用编带供料器，最大脚距22.5毫米。',lab=('编带 → 编带供料器 · ≤22.5 mm','Tape → tape feeder · ≤22.5 mm'),items=[['tape-feeder','radial-taped']]),
 dict(kind='card',en='Tube feeders take parts up to 30 by 30 by 30 millimetres, or 50 custom.',zh='管装供料器标准支持30×30×30毫米，定制可到50×50×50。',card=('管装 ≤30×30×30 mm\\N定制 50×50×50 mm','Tube ≤30×30×30 mm\\Ncustom 50×50×50 mm'),items=[['tube-feeder']]),
 dict(kind='normal',en='Trays carry large or delicate parts.',zh='托盘承载大件或易损件。',lab=('托盘 → 大件 / 易损件','Tray → large or delicate parts'),items=[['tray-feeder','overview']]),
 dict(kind='normal',en='Terminal reels feed faston and pin terminals.',zh='卷带端子供料器供快插端子和PIN针。',lab=('卷带端子 → 快插 / PIN','Reel → faston / PIN'),items=[['reel-terminal']]),
 dict(kind='list',en='Bowl. Tape. Tube. Tray. Terminal reel.',zh='振动盘、编带、管装、托盘、卷带端子。',
      labs=[('振动盘','Bowl',['bowl-feeder']),('编带','Tape',['tape-feeder','radial-taped']),('管装','Tube',['tube-feeder']),('托盘','Tray',['tray-feeder']),('卷带端子','Terminal reel',['reel-terminal'])]),
 dict(kind='normal',en='We design and build our own feeders, so spare parts never wait on a third party.',zh='供料器自己设计制造，备件不用等第三方。',lab=('供料器自主设计制造','Feeders built in-house'),items=[['bowl-feeder','tube-feeder']]),
])
vid('V025','quick-change-grippers',('快换夹爪 · 20 秒换型','Quick-change grippers'),(('夹取','吸取','快换'),('Clamp','Nozzle','Swap')),'Swap the gripper. Keep the line running.',[
 dict(kind='hook',en='New product on the line? Change the gripper, not the machine.',zh='换新产品？换夹爪，不用换机器。',items=[['gripper']]),
 dict(kind='triad',items=[['gripper','nozzle']]),
 dict(kind='normal',en='S7900 picks parts with a clamp gripper or a nozzle.',zh='S7900用夹爪或吸嘴取料。',lab=('夹爪 · 吸嘴 取料','Clamp or nozzle pickup'),items=[['gripper'],['nozzle','insertion-head']]),
 dict(kind='normal',en='Each gripper is profiled to the part body.',zh='每个夹爪都按元件外形仿形设计。',lab=('按元件外形仿形','Profiled to the part'),items=[['gripper','connector']]),
 dict(kind='card',en='Quick-plug design: a gripper change takes about 20 seconds.',zh='快插设计，换一次夹爪约20秒。',card=('快插夹爪\\N换型 ≈20 s','Quick-plug gripper\\Nchange ≈20 s'),items=[['gripper']]),
 dict(kind='normal',en='Bottom CCD cameras check every pick before insertion.',zh='底部CCD在插入前检查每一次取料。',lab=('底部 CCD 取料检查','Bottom CCD checks each pick'),items=[['ccd-vision','insertion-head']]),
 dict(kind='normal',en='Part size goes up to 30 to 50 millimetres across, depending on the model.',zh='元件尺寸上限30到50毫米，按型号不同。',lab=('元件 φ30–φ50 mm（按型号）','Parts up to φ30–φ50 mm (by model)'),items=[['multi-head','gripper']]),
 dict(kind='list',en='Connectors. Relays. Terminals. Buzzers. Switches.',zh='连接器、继电器、端子、蜂鸣器、开关。',
      labs=[('连接器','Connectors',['connector']),('继电器','Relays',['relay']),('端子','Terminals',['terminal-faston','pin']),('蜂鸣器','Buzzers',['buzzer']),('开关','Switches',['tact-switch'])]),
 dict(kind='normal',en='Grippers and nozzles are designed and made in-house, with a one-day spare-parts lead time.',zh='夹爪和吸嘴自己设计制造，备件交期1天。',lab=('夹爪自制 · 备件 1 天','Grippers in-house · spares in 1 day'),items=[['gripper','nozzle']]),
])
vid('V026','pcb-hole-design-rules',('PCB 孔径设计 · 插件更顺','PCB hole rules for auto insertion'),(('孔径','孔距','夹边'),('Hole','Pitch','Edge')),'Design the hole. Win the insertion.',[
 dict(kind='hook',en="Auto insertion starts on the PCB drawing, not on the machine.",zh='自动插件，从PCB设计就开始了。',items=[['pcb-closeup']]),
 dict(kind='triad',items=[['pcb-closeup','insertion-head']]),
 dict(kind='normal',en='For a round pin, make the hole 0.5 millimetres larger than the lead, plus or minus 0.05.',zh='圆针孔径＝引脚直径加0.5毫米，公差正负0.05。',lab=('圆针：孔径 = 引脚 + 0.5 mm ±0.05','Round pin: hole = lead + 0.5 mm ±0.05'),items=[['pin','pcb-closeup']]),
 dict(kind='normal',en='For a square or flat pin, use the side length plus 0.5 millimetres.',zh='方针或扁针，孔径＝边长加0.5毫米。',lab=('方 / 扁针：边长 + 0.5 mm','Square/flat pin: side + 0.5 mm'),items=[['terminal-faston','pcb-closeup']]),
 dict(kind='card',en='Keep hole pitch error under plus or minus 0.02 millimetres.',zh='孔距误差控制在正负0.02毫米以内。',card=('孔距误差 < ±0.02 mm','Hole pitch error < ±0.02 mm'),items=[['pcb-closeup']]),
 dict(kind='normal',en='Leave at least 5 millimetres of clamp edge, on boards 0.6 to 2.0 millimetres thick.',zh='夹边至少5毫米，板厚0.6到2.0毫米。',lab=('夹边 ≥5 mm · 板厚 0.6–2.0 mm','Clamp edge ≥5 mm · 0.6–2.0 mm thick'),items=[['conveyor','pcb-closeup']]),
 dict(kind='normal',en='For clinching, keep lead diameter under 1.0 millimetre and at least 2 millimetres exposed.',zh='需要弯脚的，线径小于1.0毫米，露脚至少2毫米。',lab=('弯脚：线径 <1.0 mm · 露脚 ≥2 mm','Clinch: lead <1.0 mm · ≥2 mm exposed'),items=[['clinch','pcb-closeup']]),
 dict(kind='list',en='Hole size. Hole pitch. Clamp edge. Board thickness. Lead length.',zh='孔径、孔距、夹边、板厚、露脚长度。',
      labs=[('孔径','Hole size',['pcb-closeup']),('孔距','Hole pitch',['pin','pcb-closeup']),('夹边','Clamp edge',['conveyor']),('板厚','Board thickness',['finished-board','pcb-closeup']),('露脚长度','Lead length',['clinch','pcb-closeup'])]),
 dict(kind='normal',en='Send your Gerber and BOM, and we check them before you order boards.',zh='发来Gerber和BOM，投板前我们先帮你检查。',lab=('投板前免费检查','Free check before you order boards'),items=[['finished-board']]),
])
vid('V027','s7900-iv-high-force',('S7900-IV · 高插入力','S7900-IV · high insertion force'),(('硬端子','粗脚','压接'),('Stiff pins','Thick leads','Press-fit')),'Stiff pins meet steady force.',[
 dict(kind='hook',en='Stiff terminals and thick transformer leads need real force to go in.',zh='硬端子、变压器粗脚，要足够的力才插得进。',items=[['terminal-faston','insertion-head']]),
 dict(kind='triad',items=[['4-head','insertion-head']]),
 dict(kind='normal',en='S7900-IV has four heads and up to 98 newtons of insertion force.',zh='S7900-IV有4个头，插入力最高98牛。',lab=('4 头 · 插入力 ≤98 N','4 heads · up to 98 N'),items=[['4-head'],['insertion-head']]),
 dict(kind='normal',en='The other S7900 models are rated at 29.4 newtons.',zh='其他S7900型号额定29.4牛。',lab=('其他型号 ≤29.4 N','Other models ≤29.4 N'),items=[['multi-head']]),
 dict(kind='card',en='Rated at 0.7 seconds per part, components up to 30 millimetres high.',zh='额定每件0.7秒，元件高度不超过30毫米。',card=('额定 0.7 s/件\\N元件高 ≤30 mm','Rated 0.7 s/part\\Nparts ≤30 mm high'),items=[['4-head','insertion-head']]),
 dict(kind='normal',en='In a four-head appliance case, one machine inserted a buzzer, a switch, a relay and a connector on each board.',zh='4头家电案例：一台机在每块板上插蜂鸣器、开关、继电器和连接器。',lab=('客户案例：4 头 4 种元件','Case: 4 heads, 4 part types'),items=[['buzzer','relay'],['tact-switch','connector']]),
 dict(kind='normal',en='PCB up to 410 by 500 millimetres, accuracy plus or minus 0.06 at CPK 1.0.',zh='PCB最大410×500毫米，精度正负0.06毫米（CPK≥1.0）。',lab=('PCB ≤410×500 mm · ±0.06 mm','PCB ≤410×500 mm · ±0.06 mm'),items=[['conveyor','pcb-closeup']]),
 dict(kind='list',en='Faston terminals. Pin terminals. Transformers. Relays.',zh='快插端子、PIN针、变压器、继电器。',
      labs=[('快插端子','Faston terminals',['terminal-faston']),('PIN 针','Pin terminals',['pin']),('变压器','Transformers',['transformer','insertion-head']),('继电器','Relays',['relay'])]),
 dict(kind='normal',en='Test your stiffest part on a free demo run.',zh='用你最难插的元件，免费上机试产。',lab=('最难插的元件 · 免费试产','Your stiffest part · free demo'),items=[['finished-board','insertion-head']]),
])
vid('V028','relay-insertion-case',('继电器插件 · 客户案例','Relay insertion · customer case'),(('手插','机插','对比'),('By hand','By machine','Compare')),'Let the machine take the relays.',[
 dict(kind='hook',en='Relays are heavy, have many pins, and slow down hand insertion.',zh='继电器又重、脚又多，手插慢。',items=[['relay']]),
 dict(kind='triad',items=[['relay','insertion-head']]),
 dict(kind='normal',en='In this customer case, hand insertion ran about 1000 relays an hour.',zh='这个客户案例里，手插约每小时1000个继电器。',lab=('客户案例：手插 ≈1000 /h','Case: by hand ≈1000/h'),items=[['relay','pcb-closeup']]),
 dict(kind='normal',en='The odd-form machine ran about 4700 an hour on the same part.',zh='异形机插同一种继电器，约每小时4700个。',lab=('客户案例：机插 ≈4700 /h','Case: by machine ≈4700/h'),items=[['relay','insertion-head'],['multi-head']]),
 dict(kind='card',en='Those are case results, not a guarantee. Your parts and boards set your numbers.',zh='这是案例结果，不是承诺，以你的元件和板子为准。',card=('案例：1000 → 4700 /h\\N以你的板实测为准','Case: 1000 → 4700/h\\Ntest on your board'),items=[['relay']]),
 dict(kind='normal',en='Payback is the investment divided by the monthly labour it frees. Use your own wages.',zh='回本月数＝投资除以每月节省的人工，用你自己的工资算。',lab=('回本 = 投资 ÷ 月省人工','Payback = investment ÷ monthly labour'),items=[['line','overview']]),
 dict(kind='normal',en='Bottom CCD checks each relay before insertion, so no part goes in the wrong way.',zh='底部CCD插前逐个检查，避免插反。',lab=('底部 CCD · 防插反','Bottom CCD · no reversed parts'),items=[['ccd-vision','insertion-head']]),
 dict(kind='list',en='Relays. Buzzers. Switches. Connectors.',zh='继电器、蜂鸣器、开关、连接器。',
      labs=[('继电器','Relays',['relay']),('蜂鸣器','Buzzers',['buzzer']),('开关','Switches',['tact-switch']),('连接器','Connectors',['connector'])]),
 dict(kind='normal',en='Send your relay and board for a free trial run.',zh='寄来继电器和板子，免费试产。',lab=('寄样 · 免费试产','Send samples · free trial'),items=[['finished-board']]),
])
vid('V029','faston-13-boards-one-machine',('13 种板 · 一台端子机','13 boards, one terminal machine'),(('换线','换料','不换机'),('New board','New terminal','Same machine')),'Thirteen boards. One machine.',[
 dict(kind='hook',en='Thirteen PCB types and three faston sizes. How many machines?',zh='13种PCB，3种快插端子，要几台机？',items=[['terminal-faston']]),
 dict(kind='triad',items=[['terminal-faston','reel-terminal']]),
 dict(kind='normal',en='In this customer case, the answer was one.',zh='这个客户案例的答案是：一台。',lab=('客户案例：1 台机','Customer case: one machine'),items=[['terminal-faston','insertion-head'],['overview']]),
 dict(kind='normal',en='Two or three faston types per board, switched by changing the feeder and gripper.',zh='每块板2到3种快插端子，换供料器和夹爪即可切换。',lab=('换供料器 + 夹爪 即可切换','Swap feeder + gripper to switch'),items=[['bowl-feeder','reel-terminal'],['gripper']]),
 dict(kind='card',en='About 1.62 million insertions a month, against about 1.25 million from three people by hand.',zh='每月约162万点，三人手插约125万点。',card=('≈1.62M 点/月（机器）\\N≈1.25M 点/月（3 人手插）','≈1.62M/month (machine)\\N≈1.25M/month (3 people)'),items=[['terminal-faston','insertion-head']]),
 dict(kind='normal',en='That is about 30 percent more output, with payback under 12 months in this case.',zh='产能约提高30%，该案例回本不到12个月。',lab=('案例：产能 +30% · 回本 <12 个月','Case: +30% output · payback <12 months'),items=[['finished-board','conveyor']]),
 dict(kind='normal',en='A 202 by 165 millimetre panel carried 222 terminals.',zh='202×165毫米拼板，每板222个端子。',lab=('202×165 mm · 222 个/板','202×165 mm · 222 per panel'),items=[['pcb-closeup','terminal-faston']]),
 dict(kind='list',en='Faston 187. Faston 250. Pin terminals. Bulk terminals.',zh='187快插、250快插、PIN针、散装端子。',
      labs=[('187 快插','Faston 187',['terminal-faston']),('250 快插','Faston 250',['terminal-faston','reel-terminal']),('PIN 针','Pin terminals',['pin']),('散装端子','Bulk terminals',['bulk','bowl-feeder'])]),
 dict(kind='normal',en='Results depend on your boards. We measure them in a free demo.',zh='结果取决于你的板，免费试产时实测。',lab=('以你的板实测为准','Measured on your boards'),items=[['finished-board']]),
])
vid('V030','s70xx-vs-s7900-selection',('S70xx 还是 S7900？','S70xx or S7900?'),(('单品类','多品种','整线'),('One part type','Mixed parts','Full line')),'The right machine, not the biggest one.',[
 dict(kind='hook',en='Two machine families. Which one fits your board?',zh='两个系列，哪个适合你的板？',items=[['multi-head','overview']]),
 dict(kind='triad',items=[['insertion-head']]),
 dict(kind='normal',en='One part type in high volume, like terminals, pins, eyelets or tact switches, goes to S70xx.',zh='单一品类大批量，端子、PIN针、铆钉、轻触开关，选S70xx。',lab=('单品类大批量 → S70xx','One part type, high volume → S70xx'),items=[['terminal-faston','pin'],['bowl-feeder']]),
 dict(kind='normal',en='S70xx is planned at 0.5 seconds per part.',zh='S70xx规划速度每件0.5秒。',lab=('S70xx · 规划 0.5 s/件','S70xx · planned 0.5 s/part'),items=[['2-head','insertion-head']]),
 dict(kind='card',en='Many part types in mixed packaging go to S7900.',zh='多品种、多包装混插，选S7900。',card=('多品种混插 → S7900','Mixed parts → S7900'),items=[['multi-head']]),
 dict(kind='normal',en='Need clinching? IV-P has it as standard. Need force? IV goes up to 98 newtons.',zh='要弯脚选IV-P标配；要大插入力选IV，最高98牛。',lab=('弯脚 → IV-P · 大力 → IV','Clinch → IV-P · force → IV'),items=[['clinch'],['4-head']]),
 dict(kind='normal',en="We don't over-specify. If a part stays manual, we say so.",zh='不过度配置，留手工的元件我们直说。',lab=('不过度配置 · 实话实说','No over-spec · straight talk'),items=[['pcb-closeup','finished-board']]),
 dict(kind='list',en='Terminals. Pins. Eyelets. Tact switches. Mixed odd-form.',zh='端子、PIN针、铆钉、轻触开关、混合异形。',
      labs=[('端子 → S70xx','Terminals → S70xx',['terminal-faston']),('PIN → S70xx','Pins → S70xx',['pin']),('铆钉 → S70xx','Eyelets → S70xx',['eyelet','bowl-feeder']),('轻触开关 → S70xx','Tact switches → S70xx',['tact-switch']),('混合异形 → S7900','Mixed odd-form → S7900',['multi-head'])]),
 dict(kind='normal',en='Send your THT BOM, and we recommend the model.',zh='发来THT BOM，我们推荐机型。',lab=('发 BOM · 推荐机型','Send BOM · get a recommendation'),items=[['overview','line']]),
])
vid('V031','software-programming-mes',('编程与 MES · 换线更快','Programming and MES'),(('可视化','Excel','MES'),('Visual','Excel','MES')),'Program on screen. Track in MES.',[
 dict(kind='hook',en='How long does it take to program a new board?',zh='新板子编程要多久？',items=[['touch-screen']]),
 dict(kind='triad',items=[['touch-screen','overview']]),
 dict(kind='normal',en='S7020 uses online visual programming, with Excel import and USB.',zh='S7020支持在线可视化编程、Excel导入和USB。',lab=('可视化编程 · Excel 导入 · USB','Visual programming · Excel · USB'),items=[['touch-screen'],['pcb-closeup']]),
 dict(kind='normal',en='Insertion angle from 0 to 360 degrees, in 1-degree steps.',zh='插入角度0到360度，1度一档。',lab=('0–360° · 1° 步进','0–360° in 1° steps'),items=[['insertion-head']]),
 dict(kind='card',en='S7900 runs on Windows, with SMEMA and MES as standard.',zh='S7900基于Windows，标配SMEMA和MES接口。',card=('Windows · SMEMA · MES（标配）','Windows · SMEMA · MES (standard)'),items=[['touch-screen','overview']]),
 dict(kind='normal',en='A top camera reads fiducial marks, and bottom cameras check each part.',zh='顶部相机识别Mark点，底部相机检查元件。',lab=('顶部 Mark CCD · 底部元件 CCD','Top mark CCD · bottom part CCD'),items=[['ccd-vision'],['insertion-head']]),
 dict(kind='normal',en='Boards flow left to right, ready to link with loaders and other inserters.',zh='PCB左进右出，可与上下板机和其他插件机联线。',lab=('左进右出 · 联线','Left to right · line-ready'),items=[['conveyor']]),
 dict(kind='list',en='Visual programming. Excel import. Mark camera. MES link.',zh='可视化编程、Excel导入、Mark相机、MES对接。',
      labs=[('可视化编程','Visual programming',['touch-screen']),('Excel 导入','Excel import',['touch-screen','overview']),('Mark 相机','Mark camera',['ccd-vision']),('MES 对接','MES link',['line','conveyor'])]),
 dict(kind='normal',en='Free installation and training are included.',zh='免费安装和培训。',lab=('免费安装 · 培训','Free installation and training'),items=[['overview','touch-screen']]),
])
