# -*- coding: utf-8 -*-
"""Multi-page site generator. Structure mirrors cybernetic-being.org:
Home / About / Team / Works / Activities / Publications / Articles / Contact, JP + EN.
Run: python build.py  ->  site/*.html and site/en/*.html
"""
import pathlib
from html import escape

ROOT = pathlib.Path(__file__).parent
NAV = [("about", "About"), ("team", "Team"), ("works", "Works"), ("activities", "Activities"),
       ("publications", "Publications"), ("articles", "Articles"), ("contact", "Contact")]

T = {"ja": {}, "en": {}}
J, E = T["ja"], T["en"]

# ------------------------------------------------------------ common strings
J.update(title="Project BAKEBAKE",
         full="大規模伝承データを用いた妖怪伝承の計算論的解析と、生成AIを媒介とした現代の『不可解な経験』の共有・意味形成基盤の創出",
         program="日本財団 HUMAI プログラム",
         fund="日本財団 HUMAI プログラムの支援を受けて活動しています",
         hero_sub="大規模伝承データを用いた<br>妖怪伝承の計算論的解析と、<br>生成AIを媒介とした現代の<br>『不可解な経験』の共有・意味形成基盤の創出",
         whats_h="What's Project BAKEBAKE?",
         whats="国際日本文化研究センターの怪異・妖怪伝承データベースに収められた 3 万 5 千件超の記録を計算論的な観点から分析し、伝承の分布や偏り、類型を読み直す。あわせて、現代の人が自分の悩みや違和感を外に出して眺めるためのインターフェースとして妖怪を用い、体験から名前と図像を生成する装置を作って展示する。筑波大学と日本女子大学のメンバーで構成し、日本財団 HUMAI プログラムの支援を受けて活動している。",
         more="View More", pickup="Pick Up", members_h="Members", contact_h="Contact",
         contact_p="研究内容、共同研究、取材に関するお問い合わせは、下記までご連絡ください。",
         get_in_touch="Get in Touch", copyright="© Project BAKEBAKE",
         data="データ: 怪異・妖怪伝承データベース（国際日本文化研究センター）")
E.update(title="Project BAKEBAKE",
         full="Computational analysis of yōkai folklore from large-scale archives, and a generative-AI-mediated platform for sharing and making sense of contemporary inexplicable experiences",
         program="The Nippon Foundation HUMAI Program",
         fund="Supported by the Nippon Foundation HUMAI Program",
         hero_sub="Computational analysis of yōkai folklore<br>from large-scale archives, and<br>a generative-AI-mediated platform<br>for sharing and making sense of<br>contemporary inexplicable experiences",
         whats_h="What's Project BAKEBAKE?",
         whats="We analyze the more than 35,000 records of the Database of Folktales of Mysterious Phenomena and Yōkai (International Research Center for Japanese Studies) computationally, re-reading the distribution, biases, and types of transmitted tales. In parallel, we use yōkai as an interface through which people today can externalize and look at their own worries and unease, building and exhibiting an apparatus that generates a name and an image from a personal account. The team is based at the University of Tsukuba and Japan Women's University and is supported by the Nippon Foundation HUMAI Program.",
         more="View More", pickup="Pick Up", members_h="Members", contact_h="Contact",
         contact_p="For inquiries about the research, collaboration, or press, please contact us below.",
         get_in_touch="Get in Touch", copyright="© Project BAKEBAKE",
         data="Data: Database of Folktales of Mysterious Phenomena and Yōkai (International Research Center for Japanese Studies)")

# ------------------------------------------------------------ team
LINK = {"Kosuke Shimizu": "https://ksk432.com", "Hiroki Ichikura": "https://x.com/icchy_yakumo", "Mirai Hoshikawa": "https://miraihoshikawa.github.io/"}
PHOTO = {"Kosuke Shimizu": "m_shimizu.jpg", "Hiroki Ichikura": "m_ichikura.jpg", "Riri Ikebe": "m_ikebe.jpg", "Mirai Hoshikawa": "m_hoshikawa.jpg"}
J["groups"] = [("Members", "メンバー", [
    ("Kosuke Shimizu", "清水 紘輔", "HCI / バーチャルリアリティ / 数理モデリング", "筑波大学 情報学群 情報メディア創成学類", "ヒューマン・コンピュータ・インタラクションを中心に、音響・触覚による知覚拡張、人間拡張の研究に取り組む。"),
    ("Hiroki Ichikura", "一倉 弘毅", "フィールドワーク / 3 次元空間構成", "個人事業主（日置市地域おこし協力隊）", "XR や三次元空間技術を中心に、音響表現やフィールドワークを組み合わせた研究・制作に取り組む。実空間の記録とデジタル空間での再構成を通じて、場所の持つ文化的・感覚的な情報を捉え直すことに関心を持つ。"),
    ("Riri Ikebe", "池辺 莉々", "文献史料学 / デジタルアーカイブ", "日本女子大学 文学部 歴史文化学科", "歴史学・モノ資料学を専門とし、刀剣を中心とした文化財の調査・復元に取り組む。失われた刀剣の来歴や復元資料の価値を探究するとともに、モノと人の間に生まれる意味や物語、文化の継承に関心を持つ。準デジタルアーキビスト。"),
    ("Mirai Hoshikawa", "干川 未来", "インタラクティブコンテンツ / ロボティクス", "筑波大学大学院 知能機能システム学位プログラム", "ロボティクスや生体情報を活用したシステム開発を専門とする。生体情報を用いた生活支援システムの研究に加え、XR やインタラクティブ表現、映像・音響・照明を統合したライブ演出システムなど、多様な技術を用いた体験の設計・制作に取り組む。"),
])]
E["groups"] = [("Members", "", [
    ("Kosuke Shimizu", "清水 紘輔", "HCI / Virtual Reality / Mathematical Modeling", "College of Media Arts, Science and Technology, University of Tsukuba", "Works on human-computer interaction, with a focus on perceptual and human augmentation through sound and touch."),
    ("Hiroki Ichikura", "一倉 弘毅", "Fieldwork / 3D Spatial Composition", "Independent (Hioki City community revitalization cooperator)", "Works on research and creative projects centered on XR and 3D spatial technologies, combined with sound design and fieldwork. Interested in rethinking the cultural and sensory information that places hold, by recording real spaces and reconstructing them digitally."),
    ("Riri Ikebe", "池辺 莉々", "Historical Documents / Digital Archives", "Department of History and Culture, Faculty of Letters, Japan Women's University", "Specializes in history and material culture studies, surveying and restoring cultural properties with a focus on Japanese swords. Explores the provenance of lost swords and the value of reconstructions, and is interested in the meanings and stories that arise between objects and people, and in how culture is passed on. Associate Digital Archivist."),
    ("Mirai Hoshikawa", "干川 未来", "Interactive Content / Robotics", "Degree Programs in Systems and Information Engineering, Intelligent and Mechanical Interaction Systems, University of Tsukuba", "Specializes in system development using robotics and biosignals. Alongside research on daily-life support systems using biosignals, designs and produces experiences with a wide range of technologies, including XR, interactive media, and live performance systems that integrate video, sound, and lighting."),
])]

# ------------------------------------------------------------ works (year, image, tags, title en, title ja, body)
J["works"] = [
    ("","interface.png", ["Generative Apparatus"], "Yōkai-Generating Apparatus", "妖怪生成装置",
     "夜道で感じた気配や、なぜか心に残る出来事。妖怪生成装置は、あなたの不思議な体験をもとに、名前と物語、姿を持つ妖怪をつくる仕組みです。言葉にしにくかった感覚を、誰かに見せたり語ったりできる形にしていきます。\n\n"
     "まず、何が起きたか、そのときどう感じたかを入力します。装置は昔から伝わる妖怪の話から似たものを探し、あなたの体験と組み合わせて名前や物語を提案します。候補を選ぶことも、自分で名付けることもできます。\n\n"
     "続いて、外見や画風を選んで妖怪の姿を描きます。水墨画・絵巻・浮世絵・漫画・電脳という五つの表現から、自分の感覚に合うものを選べます。展示会場では、できあがった妖怪を感熱紙のお札に印刷して持ち帰る体験も用意しています。\n\n"
     "この制作では、人々が不思議な出来事を語り、名付け、描いてきた営みに着目しています。自分の中にあった曖昧な感覚が、一体の妖怪になる。その過程を、現代の技術で体験してもらうことを目指しています。",
     ("receipts.jpg", "体験によって生成された妖怪の札"), None),
    ("","race.jpg", ["Archive Analysis", "Game"], "Yōkai Archive Race", "妖怪アーカイブレース",
     "怪異・妖怪伝承データベースの話を、似ている話から似ている話へとたどって、目的の話にたどり着くゲーム。重複する話をまとめた 31,898 話のそれぞれを内容の近い話と結び、その網の上で遊ぶ。一手ごとに 6 枚の候補が出て、いまの話と共通する言葉が本文の中に示される。滋賀のガタロウから鹿児島の水神へというように、話の近さをたどる道は、地図の上では思いがけず遠くへ跳ぶ。\n\n"
     "段階が進むと、途中で通る県（寄り道）が決められ、移動した距離も数えられる。着いたあとは、自分の道を最短の道や案内役の道と地図の上で見比べる。検索語を入れるのではなく、読んで選ぶことを繰り返してアーカイブの中を歩く。\n\n"
     "このサイトでは、15 問とその道のまわりの 2,893 話を収めた版を公開している。サーバーを使わずブラウザだけで動き、操作の記録はどこにも送られない。",
     None, None),
    ("","geo_record.png", ["Archive Analysis", "Map"], "Yōkai Map / Geospatial Support", "妖怪マップ / 地理的支持の表現",
     "伝承データベースの 33,378 件について、行政的な支持範囲、地名候補、地名ではない場所の記述、地理的近接、人間の状態を表す語、派生的な境界、表示用アンカー、出所を分けて保持する。代表点を出来事の位置として扱わず、県と市町村のポリゴンを支持範囲として持つ。市町村支持を割り当てた 1,231 件では、県支持と比べて支持面積が中央値で 97.5% 縮小する。地形や水系と重ねた妖怪マップの基盤となる。",
     None, ("m6Qd-kOV1Ds?start=22", "妖怪マップのプロトタイプ")),
    ("","subspace.png", ["Archive Analysis", "Retrieval"], "Related-Yōkai Search", "関連妖怪検索",
     "基盤モデルの凍結埋め込みに対して、メタデータに基づくコントラスト学習を後付けで適用し、妖怪資料間の類似性を「話題」「地域」「現象」の複数軸に分解して扱う。単一の類似度では捉えにくい関係を軸ごとに見ることができ、展示では利用者が関心に応じて関連妖怪を探索できる。妖怪生成装置の検索段階もこの上で動く。",
     None, None),
    ("","xr_front.jpg", ["XR"], "Bakebake XR", "Bakebake XR",
     "日本各地に残る妖怪の伝承を、多感覚の刺激を通じて身体で追体験する XR 作品。体験者は土地を選び、そこにまつわる怪異・妖怪の伝承を、伝承の舞台を 3D で再構成した空間の中で体験する。立体音響に合わせて空気砲の風を首すじに届け、何かに触れられたような、ぞわっとする感覚を生み出す。場面をつくるときには、もとの文献の記述と食い違わないかを確かめながら、身体の感覚をどう表すかを設計している。IEEE VR 2027 の XR Gallery に採択された。\n\n"
     "最初のプロトタイプは、伝承の場面を XR で体験するシステムとして制作した。怪異が語られた土地の古地図の上に伝承の映像を重ね、暗がりの中で気配を感じ取ることで伝承を身体的に学ぶ。会場では投影と VR ヘッドセット（Meta Quest 3）の両方で体験できる。\n\n"
     "最初の題材は、東京・赤坂の紀伊國坂に伝わる「むじな」。夜道で泣く女に声をかけると顔のないのっぺらぼうだった――という、小泉八雲『怪談』にも収められた話である。妖怪生成装置、妖怪マップと合わせて TSUKUBA CONNÉCT、TOKYO NODE XR HACKATHON、XR Meetup Aichi、XR Kaigi で展示した。",
     ("xr_dome.jpg", "古地図の上に投影された「妖怪×都市」"), ("aHgcSVWnUmc", "XR 伝承体験システムの映像プロトタイプ")),
    ("2026", "hyakki.jpg", ["Archive Analysis", "Game"], "Hyakki Yagyō", "百鬼夜行",
     "百鬼夜行は、各地に伝わる妖怪を仲間にして、自分の町へ妖怪の行列をよぶゲームです。国際日本文化研究センターの「怪異・妖怪伝承データベース」の記録をもとにしています。\n\n"
     "まず地方と自分の町を選び、地図にうかぶ雲の中から気になる妖怪を 5 体さそいます。次に、その 5 体と同じ話をもつ仲間を、ほかの土地からよび集めます。集まった妖怪たちは行列になって、あなたの町へ向かいます。\n\n"
     "行列の妖怪をタップすると、もとになった伝承の記録を読むことができます。遊びながら、よく似た話が離れた土地にも伝わっていることに出会える仕組みです。",
     None, None),
]
E["works"] = [
    ("","interface.png", ["Generative Apparatus"], "Yōkai-Generating Apparatus", "妖怪生成装置",
     "A strange presence on a dark road, or a moment you cannot quite explain: this apparatus turns your experience into a yōkai with a name, story, and image that you can share.\n\n"
     "Describe what happened and how you felt. The apparatus finds related folklore and suggests names and stories. Choose a suggestion or name the yōkai yourself, then select its appearance and an artistic style. At exhibitions, the result can also become a printed paper talisman to take home.\n\n"
     "The project explores how people give form to mysterious experiences through storytelling, naming, and drawing. It invites you to take part in that process using today's technology.",
     ("receipts.jpg", "Receipts generated from visitors' experiences"), None),
    ("","race.jpg", ["Archive Analysis", "Game"], "Yōkai Archive Race", "妖怪アーカイブレース",
     "A game played on the Database of Folktales of Mysterious Phenomena and Yōkai: move from one tale to a similar tale until you reach a target tale. The 31,898 tales that remain after merging duplicates are each linked to the tales closest to them in content, and the game is played on that network. Every move offers six cards, with the words shared with the current tale marked in the text. A route that follows similarity, such as from a Gatarō tale in Shiga to a water-deity tale in Kagoshima, often jumps unexpectedly far on the map.\n\n"
     "In later levels the route must pass through given prefectures, and the distance travelled is counted. After arriving, the player compares their own route with the shortest route and the guide's route on the map. Instead of typing a query, the player walks through the archive by reading and choosing.\n\n"
     "The edition published on this site holds 15 puzzles and the 2,893 tales around their routes. It runs in the browser with no server, and nothing the player does is sent anywhere. The game text is in Japanese.",
     None, None),
    ("","geo_record.png", ["Archive Analysis", "Map"], "Yōkai Map / Geospatial Support", "妖怪マップ / 地理的支持の表現",
     "For 33,378 records in the database, administrative support areas, candidate toponyms, non-toponymic place descriptions, geographic proximity, human-condition terms, derived interfaces, display anchors, and provenance are kept as separate fields. A representative point is never treated as an event location; prefecture and municipality polygons are held as support areas. For the 1,231 records assigned municipality support, the support area shrinks by a median of 97.5% relative to prefecture support. This is the basis for the yōkai map overlaid on terrain and water systems.",
     None, ("m6Qd-kOV1Ds?start=22", "Yōkai map prototype")),
    ("","subspace.png", ["Archive Analysis", "Retrieval"], "Related-Yōkai Search", "関連妖怪検索",
     "Metadata-based contrastive learning is applied post hoc to frozen foundation-model embeddings so that similarity between records can be decomposed into topic, region, and phenomenon axes. Relations that a single similarity score obscures can be inspected axis by axis, and exhibition visitors can explore related yōkai according to their interest. The retrieval stage of the apparatus runs on the same basis.",
     None, None),
    ("","xr_front.jpg", ["XR"], "Bakebake XR", "Bakebake XR",
     "An XR work in which visitors relive yōkai folklore from across Japan through multisensory stimulation. Visitors choose a place and experience the yōkai stories told there inside a 3D reconstruction of the setting. Puffs of air from air cannons reach the back of the neck in time with spatial audio, creating the shiver of being touched by something unseen. Each scene is designed by checking it against the original written records while working out how to express bodily sensations. Selected for the IEEE VR 2027 XR Gallery.\n\n"
     "The first prototype was a system for experiencing scenes from folklore in XR. Imagery of a tale is layered onto old maps of the place where it was told, so that the visitor learns the tale bodily by sensing a presence in the dark. At venues it is shown both as a projection and through a VR headset (Meta Quest 3).\n\n"
     "The first subject is the “Mujina” of Kii-no-kuni-zaka in Akasaka, Tokyo — the tale, also told by Lafcadio Hearn in Kwaidan, of a traveller who speaks to a weeping woman on a night road and finds she has no face. Exhibited together with the apparatus and the yōkai map at TSUKUBA CONNÉCT, TOKYO NODE XR HACKATHON, XR Meetup Aichi, and XR Kaigi.",
     ("xr_dome.jpg", "“Yōkai × City” projected over an old map"), ("aHgcSVWnUmc", "XR folklore experience prototype")),
    ("2026", "hyakki.jpg", ["Archive Analysis", "Game"], "Hyakki Yagyō", "百鬼夜行",
     "Hyakki Yagyō, the night parade of one hundred demons, is a game in which you gather yōkai from across Japan and call their parade to your own town. It is built on records from the Kaii-Yokai Folklore Database maintained by the International Research Center for Japanese Studies.\n\n"
     "Choose a region and your town, then invite five yōkai from the clouds drifting over the map. Each of the five calls companions from other places that share the same story, and the gathered yōkai march to your town as a parade.\n\n"
     "Tap any yōkai in the parade to read the folklore record behind it. Through play, you discover that similar stories have been handed down in places far apart.",
     None, None),
]

# ------------------------------------------------------------ activities (label, date, image, title, body, link)
J["acts"] = [
    ('Event', '2027/03/13', 'symposium-2027-teaser.png', '文化的デジタルアーカイブ活用シンポジウムを開催します', '2027年3月13日（土）、筑波大学 東京キャンパス文京校舎（茗荷谷）にて「文化的デジタルアーカイブ活用シンポジウム」を開催します。参加は無料です（要申込）。\n\n各地で語り継がれてきた妖怪の話は、いまデジタルアーカイブとして数万件が記録されています。その記録をどう読み解き、どう今の体験につなげていけるのか。妖怪と伝承、アーカイブとテクノロジーをめぐって、いろいろな角度から語り合う一日にします。\n\nプログラムは、3本の招待講演と、Project BAKEBAKEによる妖怪伝承データの研究成果報告会です。会場ではデモもご用意しますので、実際に触れて楽しんでいただけます。終了後には懇親会（16:45〜17:30）も予定しています。\n\n登壇者と申込方法は追ってお知らせします。お楽しみに！\n\n日時：2027年3月13日（土）10:00〜17:30\n\n会場：筑波大学 東京キャンパス文京校舎（茗荷谷）\n\n参加費：無料（要申込）', None),
    ('Exhibition', '2027/02', 'ieee-vr-2027.jpg', 'BAKEBAKE in IEEE VR!', 'BAKEBAKEがIEEE VR 2027のXR Galleryに採択されました！ さらに、渡航を支援する$500のトラベルアワードにも選んでいただきました。IEEE VRは、バーチャルリアリティやXRの研究を扱う国際会議です。2027年は2月27日〜3月3日に、オーストラリア・メルボルンで開催されます。\n\n国際日本文化研究センターの「怪異・妖怪伝承データベース」には、日本各地で語られてきた妖怪の話が数万件記録されています。私たちはこれまで、その記録を解析し、どんな話がどこで、どんな形で伝わってきたのかを読み解いてきました。今回の展示では、その解析から見えてきた伝承の姿を、XRの体験として表現します。伝承が語る場所を3Dで再構成した空間に、立体音響と、首すじにそっと届く空気砲の風が重なります。データの中に眠っていた妖怪たちが、目の前の空間に立ち現れたらどうなるのか。解析から表現まで、面白い展示になるよう鋭意制作中です。\n\n審査では、2名の査読者からいずれも4/5の評価をいただきました。物語に合わせて首すじに空気を当てる触覚の仕掛けが、没入感や不思議な気配を高めている点。伝承の舞台となる建物を再構成した最初の場面の、細部まで行き届いた空間デザイン。日本の伝承と物語を軸にした体験として、今年のXR Galleryのテーマ「Sharing Realities: Immersive Experiences Across Boundaries」によく合っている点。そして、来場者どうしの会話が生まれそうな体験である点を評価していただきました。いただいたコメントをもとに、海外の方にも妖怪の背景が伝わるよう、展示をさらに磨いていきます。\n\n作品名：<span lang="en">Bakebake XR: Returning Archived Yokai Legends to the Body</span>', None),
    ('Exhibition', '2027/02/21', 'yokai-expo-2027.png', '妖怪EXPO 2027に参加します！', '2027年2月21日（日）、香川県・小豆島で開催される「YOKAI EXPO 2027」に参加します！ 2026年に妖怪生成装置を出展したYOKAI EXPOに、今年もBAKEBAKEがやってきます。\n\nYOKAI EXPOは、小豆島観光協会と妖怪美術館が主催する妖怪の見本市です。各地から妖怪にまつわる作品や活動が集まり、今回で3回目の開催となります。入場は無料です。\n\n出展内容は追ってお知らせします。小豆島でお会いしましょう！\n\n日時：2027年2月21日（日）10:00〜16:00\n\n会場：土庄町総合会館 フレトピアホール（香川県小豆郡土庄町）', ('https://www.yokaiexpo.com/', 'YOKAI EXPO公式サイト')),
    ('Event', '2026/12/01', 'siggraph-asia-2026-presentation.jpg', 'SIGGRAPH Asia 2026にて発表しました', '2026年12月1日、マレーシア・クアラルンプールで開催されたSIGGRAPH Asia 2026のArt Papersにて、BAKEBAKEの「妖怪生成装置」についての論文を発表しました。今年のArt Papersは採択率11%という高い競争率の中での採択となりました。SIGGRAPH Asiaは、コンピューターグラフィックスや、人とコンピューターの新しい関わり方をテーマにした国際会議・展示会です。会期初日にもかかわらず、たくさんの方々に発表を聞きに来ていただきました。\n\n発表は、真夜中の橋の上で聞こえる不思議な音の話から始めました。小豆を洗うようなその音に名前と姿が与えられて生まれたのが、妖怪「小豆洗い」です。人は昔から、説明のつかない体験に名前と姿を与えてきました。妖怪生成装置は、その営みを生成AIとともに今の時代に続けようとする試みです。AIを答えを出すためではなく、不思議に思い続けるために使うという考え方を紹介しました。発表を聞きながら、会場の皆さんにもスマートフォンから実際に装置を体験していただきました。\n\n発表後には、「Living Archive（生きたアーカイブ）」を中心にたくさんの議論ができました。伝承の記録そのものを保存していくこと。保存されてきた記録を手がかりに、伝承の営みを今あらためて実践（enact）し、何をつくるのか。そして、記録をもとに実践するときには、どんな点に気をつけるべきか。こうした問いをめぐって、これからの研究と展示につながる多くの視点をいただきました。\n\n会期中はほかの発表や展示にも足を運び、CGやインタラクションの最新の研究について見識を深めることができました。ご来場いただいた皆さま、ありがとうございました！\n\n発表題目：<span lang="en">Naming the Inexplicable: A Generative Apparatus for Rehearsing Yōkai-Making in Compressed Communal Time</span>\n\n著者：清水紘輔、池辺莉々、一倉弘毅、干川未来', ('https://doi.org/10.1145/3829215.3843681', '論文（ACM Digital Library）')),
    ('Event', '2026/11/19', 'hai-2026-award-ceremony.jpg', 'HAI 2026でBest Poster Awardを受賞しました！', '2026年11月16日〜19日に大阪で開催された国際会議「HAI 2026」に参加し、BAKEBAKEの「妖怪生成装置」についてポスター発表を行いました。この発表が、最終日の11月19日にBest Poster Awardを受賞しました。\n\nHAI（International Conference on Human-Agent Interaction）は、人とエージェントの関わりを扱う国際会議で、今回が第14回です。\n\nふと感じた気配や、うまく言葉にできない違和感。妖怪生成装置は、そうした曖昧な体験を入力すると、昔から伝わる妖怪の話を手がかりに、名前や物語、姿の候補を提案します。利用者が選び、直しながら、自分の体験を一体の妖怪として見える形にしていきます。\n\nポスター会場では、参加者の皆さんに実際に装置を使っていただき、さまざまな妖怪が生まれました。そうした体験をもとに、妖怪をデザインするまでの過程でAIエージェントがどのような立ち位置にあるのかについて、たくさんの議論ができました。\n\n会場で発表を聞いてくださった皆さま、議論してくださった皆さまに感謝いたします。12月には、SIGGRAPH Asia 2026（マレーシア・クアラルンプール）でも妖怪生成装置を紹介します。\n\n受賞：<span lang="en">HAI 2026 Best Poster Award</span>\n\n発表題目：<span lang="en">BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai</span>\n\n著者：清水紘輔、池辺莉々、一倉弘毅、干川未来', ('https://doi.org/10.1145/3841580.3845680', '論文（ACM Digital Library）')),
    ('Event', '2026/11', 'hai-2026-logo.png', 'BAKEBAKE in HAI 2026', 'HAI 2026にて、BAKEBAKEの「妖怪生成装置」についての論文を発表します。HAI（International Conference on Human-Agent Interaction）は、人とエージェントの関わりを扱う国際会議です。第14回となる今回は、2026年11月16日〜19日に大阪で開催されます。\n\nふと感じた気配や、うまく言葉にできない違和感。妖怪生成装置は、そうした曖昧な体験を入力すると、昔から伝わる妖怪の話を手がかりに、名前や物語、姿の候補を提案します。利用者が選び、直しながら、自分の体験を一体の妖怪として見える形にしていきます。\n\n発表題目：<span lang="en">BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai</span>\n\n著者：清水紘輔、池辺莉々、一倉弘毅、干川未来', ('https://doi.org/10.1145/3841580.3845680', '論文（ACM Digital Library）')),
    ('Event', '2026/11/08', 'jsda-11th-2026-presentation.jpg', 'デジタルアーカイブ学会 第11回研究大会に参加しました！', '2026年11月8日、近畿大学 東大阪キャンパスで開催されたデジタルアーカイブ学会 第11回研究大会にて、BAKEBAKEメンバーの池辺莉々（日本女子大学）が「妖怪生成装置」の開発と、展示での実践について発表しました。\n\nデジタルアーカイブの公開は進んでいますが、アーカイブを検索して活用するには、ある程度の知識や関心が前提になります。今回の発表では、利用者自身の日常的な経験を入口にして、専門家でない人がアーカイブに出会うきっかけをつくることを目指しました。題材は「妖怪の誕生」です。人々は昔から、説明のつかない不思議な出来事を妖怪のしわざと考え、名前を付けて語り伝えることで、共同体の知識として共有してきました。\n\n妖怪生成装置では、日常の不思議な体験や、うまく言葉にできない不安を入力すると、国際日本文化研究センターの「怪異・妖怪伝承データベース」に収録された約3万件の伝承から、似た話を探し出します。その伝承を手がかりに生成AIが妖怪の名前や説明文、姿を提案し、利用者はそれを選んだり修正したりしながら、自分の体験から妖怪が生まれる過程をたどります。\n\n展示では66件の妖怪が生まれ、37人の参加者からアンケートの回答を得ました。あいまいだった経験が、名前や姿を与えられることで具体的になる様子が見られ、画像をつくる体験としてだけでなく、自分の不安や恐怖を表現する体験として受け止めた参加者もいました。妖怪とは「言葉にしにくい経験に名前を与えるもの」だという理解を、体験を通じて部分的に促せた手がかりが得られました。\n\n一方で、生成された結果だけを見ても、どこまでが伝承に基づき、どこからがAIによるものかを一目で見分けることはできません。発表では、AIの生成物をただ見せるのではなく、過去の記録と結びつけることの大切さを示しました。今後は、生成された妖怪と元の伝承との関係や来歴を表示し、参照した資料へ遡れる仕組みや、参加者に合わせて伝承データの細かさを調整する仕組みを検討していきます。\n\n発表題目：デジタルアーカイブを基盤とした不可解な体験の記述に向けた妖怪生成システムの開発<br>―生成AIと妖怪・怪異データベースを用いた実践と課題―\n\n発表者：池辺莉々<br>共同著者：一倉弘毅、干川未来、清水紘輔\n\n発表の予稿は「デジタルアーカイブ学会誌」第10巻 s2号に掲載され、J-STAGEでどなたでも無料でお読みいただけます。<a class="u" href="https://www.jstage.jst.go.jp/article/jsda/10/s2/10_s59/_article/-char/ja" target="_blank" rel="noopener">予稿を読む（J-STAGE）</a>', ('https://taikai.digitalarchivejapan.org/11th/', 'デジタルアーカイブ学会 第11回研究大会 公式サイト')),
    ('Exhibition', '2026/12', 'siggraph-asia-2026-logo.png', 'BAKEBAKE in SIGGRAPH Asia!', 'SIGGRAPH Asia 2026に出展します！ 2026年12月、マレーシア・クアラルンプールで、BAKEBAKEの「妖怪生成装置」を紹介します。\n\nふと感じた不思議な気配や、うまく言葉にできない日常のもやもや。そんな体験を入力すると、昔から伝わる妖怪の話を手がかりに、AIが妖怪の名前や物語、姿を提案します。自分で選んだり、名前を考えたりしながら、自分だけの妖怪をつくる体験です。\n\nSIGGRAPH Asiaは、コンピューターグラフィックスや、人とコンピューターの新しい関わり方をテーマにした国際会議・展示会です。2026年は12月1日〜4日にクアラルンプール・コンベンションセンター（KLCC）で開催されます。\n\n日常の小さな不思議が、どんな妖怪になるのか。会場でお会いできるのを楽しみにしています！', ('https://asia.siggraph.org/2026/', 'SIGGRAPH Asia 2026公式サイト')),
    ('Event', '2026/11', 'jsda-11th-2026.jpg', 'デジタルアーカイブ学会 第11回研究大会に参加します！', 'デジタルアーカイブ学会 第11回研究大会にて、BAKEBAKEメンバーの池辺莉々（日本女子大学）が発表する予定です。大会は2026年11月7日（土）・8日（日）、近畿大学 東大阪キャンパスで開催されます。\n\n発表では、日常の不思議な出来事や、うまく言葉にできない不安・違和感を、妖怪の名前や説明文、画像として表す「妖怪生成装置」を紹介します。国際日本文化研究センターの「怪異・妖怪伝承データベース」から関連する伝承を探し、生成AIが提案する候補を利用者自身が選んだり、修正したりしながら、自分の体験を形にしていく仕組みです。\n\n展示での実践をもとに、日常の体験を入口としてデジタルアーカイブに触れる可能性を考えます。あわせて、生成された妖怪と参照した伝承のつながりをどう伝えるか、元の記録へどう遡れるようにするかなど、アーカイブを生成AIと組み合わせて活用する際の課題についても報告する予定です。\n\n発表題目：デジタルアーカイブを基盤とした不可解な体験の記述に向けた妖怪生成システムの開発<br>―生成AIと妖怪・怪異データベースを用いた実践と課題―\n\n発表者：池辺莉々<br>共同著者：一倉弘毅、干川未来、清水紘輔\n\n発表を終えました。<a class="u" href="jsda-11th-2026-report.html">発表の報告はこちら</a>', ('https://taikai.digitalarchivejapan.org/11th/', 'デジタルアーカイブ学会 第11回研究大会 公式サイト')),
    ('Event', '2026/09/02', 'foss4g-2026-presentation-1.jpg', 'FOSS4G 2026にて発表しました', '2026年9月2日、地図や位置情報を扱うオープンソース技術の国際会議「FOSS4G 2026」にて、妖怪伝承を地図で読み解く研究を発表しました。国際日本文化研究センターの「怪異・妖怪伝承データベース」に収録された33,378件を対象に、物語がどのような場所と結びついているのかを調べる取り組みです。\n\n昔の妖怪の話には、地名だけでなく「川辺」「峠」「村はずれ」のような場所の描写が登場します。住所がわからなくても、そこがどんな場所だったかを知る手がかりになります。今回の研究では、文章からこうした言葉をコンピューターで取り出し、地図上の川や海、行政区域の情報と照らし合わせました。\n\n地図に載せるときに大切にしたのは、場所がどこまでわかっているかを伝えることです。県までしかわからない話は県の範囲で、市町村を絞り込める話はその範囲で扱い、文章に書かれた手がかりも一緒に残します。地図上の目印を、そのまま出来事が起きた正確な地点と受け取らないための工夫です。\n\n調べた伝承のうち、地名を含むものは約28％でしたが、場所の様子を表す言葉は約75％に見られました。また、河童の話には水辺に関する言葉、幽霊の話には死や弔いに関する言葉が結びつく傾向がありました。これは、伝承の中で何がどのような場所とともに語られているかを示す結果です。\n\n身近な土地にどんな物語が残り、人々が川や道、暮らしの境目をどう捉えてきたのか。場所の曖昧さも含めて伝承を整理することで、地域の文化を地図から読み解くための手がかりを示しました。\n\n発表題目：<span lang="en">Geographic Visualization of the Kaii-Yokai Folklore Database Using Open-Source GIS and NLP</span>', ('https://talks.osgeo.org/foss4g-2026/talk/LGWHNG/', '発表概要（FOSS4G 2026公式サイト・英語）')),
    ("Exhibition", "2026/02 – 2026/05", "venue.jpg", "妖怪EXPO 2026（小豆島）に出展",
     "2026年2月22日、香川県・小豆島の土庄町総合会館フレトピアホールで開催された「日本最大級の妖怪見本市」YOKAI EXPO 2026 に、改良した妖怪生成装置を出展。妖怪研究の第一人者である小松和彦氏に体験いただき、専門的な知見に基づく評価を得た。以降も各地で展示を継続し、79 セッションから 66 体の妖怪が生成された。", ("https://www.yokaiexpo.com/", "YOKAI EXPO 公式サイト")),
    ("Event", "2026/01/10", "jsda-10th-2026-photo.jpg", "デジタルアーカイブ学会 第10回研究大会、第4回DH若手の会で発表",
     "一橋講堂にて、妖怪マップと妖怪生成装置の設計成果をポスター発表 [P10]。予稿はデジタルアーカイブ学会誌に掲載。", ("https://www.jstage.jst.go.jp/article/jsda/9/s2/9_s226/_article/-char/ja", "発表原稿（J-STAGE）")),
    ("Workshop", "2025", None, "湘南白百合学園中学・高等学校 特別授業での展示",
     "研究成果の社会還元として、特別授業における展示を実施。", None),
    ("Exhibition", "2025/12/02 – 12/03", "xr-kaigi-2025.jpg", "XR Kaigi 2025 に出展",
     "国内最大級の XR カンファレンス XR Kaigi 2025 のエキスポフロアにて、Iwaken Lab. ブースの一作品として妖怪生成装置と XR 伝承体験システムを展示。来場者の反応をもとに展示構成とインタラクションを再設計した。", ("https://www.xrkaigi.com/", "XR Kaigi")),
    ("Exhibition", "2025/11/22", "xr-meetup-aichi.jpg", "XR Meetup Aichi 2025 #1 に出展",
     "KITTE名古屋 JPタワー名古屋ホール＆カンファレンスで開催された東海地区の XR コミュニティイベントにて、妖怪生成装置、XR 伝承体験システム、妖怪マップを展示。", ("https://peatix.com/event/4530538", "イベントページ（Peatix）")),
    ("Event", "2025/09/12", "tokyo-node-final-pitch.jpg", "TOKYO NODE \"XR HACKATHON\" Final Pitch に進出",
     "TOKYO NODE LAB 主催・Niantic Spatial 協力の都市体験 XR ハッカソン（2025年7〜10月）。開発期間を経て、9月12日の Final Pitch に進出した。", ("https://www.tokyonode.jp/lab/events/20250619_01/index.html", "イベントページ（TOKYO NODE）")),
    ("Exhibition", "2025/08/20", "tsukuba-connect-79.jpg", "TSUKUBA CONNÉCT #79 で実機展示",
     "「拡張される現実、交差する未来：XRがひらく社会実装のフロンティア」（つくばスタートアップパーク）の Demo Table にて、XR 伝承体験システムを実機展示。", ("https://civicpower.jp/event/735/", "イベントページ")),
]
E["acts"] = [
    ('Event', '2027/03/13', 'symposium-2027-teaser.png', 'Symposium on Using Cultural Digital Archives', 'On Saturday, March 13, 2027, we are holding a symposium on using cultural digital archives at the University of Tsukuba Tokyo Campus, Bunkyo School Building (Myogadani). Admission is free; registration is required.\n\nTens of thousands of yōkai stories told across Japan are now recorded in digital archives. How can we read these records, and how can we connect them to experiences today? The day will bring together many perspectives on yōkai and folklore, archives and technology.\n\nThe program features three invited talks and a report from Project BAKEBAKE on our research into yōkai folklore data. There will also be demos you can try for yourself, followed by a reception from 16:45 to 17:30.\n\nSpeakers and registration details will be announced soon. Stay tuned! The symposium will be held in Japanese.\n\nDate: Saturday, March 13, 2027, 10:00–17:30\n\nVenue: University of Tsukuba Tokyo Campus, Bunkyo School Building (Myogadani)\n\nAdmission: Free (registration required)', None),
    ('Exhibition', '2027/02', 'ieee-vr-2027.jpg', 'BAKEBAKE in IEEE VR!', 'BAKEBAKE has been accepted to the XR Gallery at IEEE VR 2027! We have also received a $500 travel award to support our trip. IEEE VR is an international conference on virtual reality and XR research. The 2027 conference takes place on February 27 – March 3 in Melbourne, Australia.\n\nThe Kaii-Yokai Folklore Database of the International Research Center for Japanese Studies holds tens of thousands of yōkai stories told across Japan. We have been analyzing these records to understand which stories were handed down where, and in what form. In this exhibition, we turn what the analysis revealed into an XR experience. Spaces reconstructed in 3D from the places the stories tell of are layered with spatial audio and gentle puffs of air from air cannons that reach the back of your neck. What happens when the yōkai sleeping in the data appear in the space around you? From analysis to expression, we are hard at work to make it a fun exhibition.\n\nBoth reviewers rated the work 4 out of 5. They praised the haptic device that sends puffs of air to the back of the neck in time with the story, heightening immersion and the sense of a supernatural presence; the carefully detailed spatial design of the first scene, which reconstructs the building where a story takes place; and the way the experience, centered on Japanese folklore and storytelling, fits this year\u2019s XR Gallery theme, \u201cSharing Realities: Immersive Experiences Across Boundaries.\u201d They also noted that it is likely to spark conversations among visitors. Building on their comments, we are refining the exhibition so that the background of each yōkai comes across to visitors from outside Japan.\n\nWork title: Bakebake XR: Returning Archived Yokai Legends to the Body', None),
    ('Exhibition', '2027/02/21', 'yokai-expo-2027.png', 'We’re joining YOKAI EXPO 2027!', 'On Sunday, February 21, 2027, BAKEBAKE will take part in YOKAI EXPO 2027 on Shodoshima, Kagawa! We exhibited the yōkai-generating apparatus at YOKAI EXPO in 2026, and we are coming back this year.\n\nYOKAI EXPO is a yōkai fair organized by the Shodoshima Tourism Association and the Yokai Art Museum, bringing together yōkai-related works and activities from across Japan. This is its third edition, and admission is free.\n\nDetails of what we will exhibit will follow. See you on Shodoshima!\n\nDate: Sunday, February 21, 2027, 10:00–16:00\n\nVenue: Furetopia Hall, Tonosho Town General Hall (Tonosho, Shodoshima, Kagawa)', ('https://www.yokaiexpo.com/', 'YOKAI EXPO official website')),
    ('Event', '2026/12/01', 'siggraph-asia-2026-presentation.jpg', 'Presented at SIGGRAPH Asia 2026', 'On December 1, 2026, we presented our paper on BAKEBAKE’s yōkai-generating apparatus in the Art Papers program of SIGGRAPH Asia 2026 in Kuala Lumpur, Malaysia. Our paper was accepted to this year’s highly competitive Art Papers program, which had an acceptance rate of 11%. SIGGRAPH Asia is an international conference and exhibition exploring computer graphics and new ways for people to interact with technology. Even though it was the first day of the conference, many people came to hear the talk.\n\nThe talk began with a strange sound heard on a bridge in the middle of the night. People in Japan gave that sound, like someone washing beans, a name and a form: the yōkai Azukiarai. People have long given names and forms to experiences they cannot explain, and the apparatus carries this practice into the present with generative AI. We introduced the idea of using AI not to find answers but to keep wondering. While listening, the audience tried the apparatus on their own smartphones.\n\nAfter the talk, we had many conversations centered on the idea of a living archive. Preserving folklore records is one task. Enacting the practice of folklore today through what has been preserved, and deciding what to make by doing so, is another. And when we enact folklore from its records, what should we be careful about? These questions gave us many perspectives to bring into our future research and exhibitions.\n\nDuring the conference, we also attended other talks and exhibitions and deepened our understanding of current research in computer graphics and interaction. Thank you to everyone who came!\n\nPaper title: Naming the Inexplicable: A Generative Apparatus for Rehearsing Yōkai-Making in Compressed Communal Time\n\nAuthors: Kosuke Shimizu, Riri Ikebe, Hiroki Ichikura, Mirai Hoshikawa', ('https://doi.org/10.1145/3829215.3843681', 'Paper (ACM Digital Library)')),
    ('Event', '2026/11/19', 'hai-2026-award-ceremony.jpg', 'We received the Best Poster Award at HAI 2026!', 'We took part in HAI 2026, held in Osaka, Japan, on November 16–19, 2026, and presented a poster on BAKEBAKE’s yōkai-generating apparatus. On November 19, the final day of the conference, the presentation received the Best Poster Award.\n\nHAI, the International Conference on Human-Agent Interaction, explores how people and agents interact. This was its 14th edition.\n\nA presence you sensed for a moment, or an unease that is hard to put into words: describe such an ambiguous experience, and the apparatus draws on traditional yōkai folklore to suggest a name, a story, and an appearance. By choosing and revising the suggestions, participants make their experience visible as a yōkai.\n\nAt the poster, participants used the apparatus themselves and created many different yōkai. Building on those experiences, we had many conversations about the position an AI agent takes in the process of designing a yōkai.\n\nWe are grateful to everyone who visited the poster and discussed the work with us. In December, we will bring the apparatus to SIGGRAPH Asia 2026 in Kuala Lumpur, Malaysia.\n\nAward: HAI 2026 Best Poster Award\n\nPaper title: BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai\n\nAuthors: Kosuke Shimizu, Riri Ikebe, Hiroki Ichikura, Mirai Hoshikawa', ('https://doi.org/10.1145/3841580.3845680', 'Paper (ACM Digital Library)')),
    ('Event', '2026/11', 'hai-2026-logo.png', 'BAKEBAKE in HAI 2026', 'We are presenting a paper on BAKEBAKE’s yōkai-generating apparatus at HAI 2026. HAI, the International Conference on Human-Agent Interaction, explores how people and agents interact. Its 14th edition takes place on November 16–19, 2026, in Osaka, Japan.\n\nA presence you sensed for a moment, or an unease that is hard to put into words: describe such an ambiguous experience, and the apparatus draws on traditional yōkai folklore to suggest a name, a story, and an appearance. By choosing and revising the suggestions, participants make their experience visible as a yōkai.\n\nPaper title: BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai\n\nAuthors: Kosuke Shimizu, Riri Ikebe, Hiroki Ichikura, Mirai Hoshikawa', ('https://doi.org/10.1145/3841580.3845680', 'Paper (ACM Digital Library)')),
    ('Event', '2026/11/08', 'jsda-11th-2026-presentation.jpg', 'We joined the Japan Society for Digital Archive 11th Annual Meeting!', 'On November 8, 2026, BAKEBAKE member Riri Ikebe of Japan Women’s University presented our yōkai-generating apparatus and its exhibition practice at the 11th Annual Meeting of the Japan Society for Digital Archive, held at Kindai University’s Higashiosaka Campus.\n\nMore and more digital archives are open to the public, yet searching and using them still assumes some prior knowledge and interest. The talk proposed starting from people’s everyday experiences, so that non-specialists find their own way into an archive. Our subject is the birth of yōkai. For centuries, people have attributed strange events they could not explain to yōkai, named them, and passed the stories on as shared knowledge.\n\nVisitors describe a strange everyday experience or an unease that is hard to put into words. The apparatus then finds similar stories among about 30,000 records in the Kaii-Yokai Folklore Database maintained by the International Research Center for Japanese Studies. Guided by those stories, generative AI suggests a name, a description, and an image, and visitors choose or revise them, following how a yōkai is born from their own experience.\n\nAt our exhibitions, visitors created 66 yōkai, and 37 participants answered our questionnaire. Vague experiences became concrete once they had a name and a form, and some participants took the activity as a way to express their own anxieties and fears, not only as a way to make an image. The results suggest that the experience partly helped visitors understand yōkai as a way of naming experiences that are hard to put into words.\n\nAt the same time, a generated result alone does not show which parts come from folklore and which from AI. The talk argued that AI output should be tied to past records rather than simply displayed. Next, we will show the relationship and provenance between each generated yōkai and its source stories, let users trace it back to the records it drew on, and explore adjusting how detailed the folklore data is for each participant.\n\nTalk title: Developing a Yōkai Generation Interface to Describe Inexplicable Experiences via Digital Archives<br>Practical Challenges in Constructing a Platform with Generative AI and a Yōkai-Kaii Database\n\nPresenter: Riri Ikebe<br>Co-authors: Hiroki Ichikura, Mirai Hoshikawa, Kosuke Shimizu\n\nThe proceedings paper appears in the Journal of the Japan Society for Digital Archive, Vol. 10, No. s2, and is free to read on J-STAGE (in Japanese). <a class="u" href="https://www.jstage.jst.go.jp/article/jsda/10/s2/10_s59/_article/-char/ja" target="_blank" rel="noopener">Read the paper (J-STAGE)</a>', ('https://taikai.digitalarchivejapan.org/11th/', '11th Annual Meeting official website (Japanese)')),
    ('Exhibition', '2026/12', 'siggraph-asia-2026-logo.png', 'BAKEBAKE in SIGGRAPH Asia!', 'We’re exhibiting at SIGGRAPH Asia 2026! This December, we’ll bring BAKEBAKE’s yōkai-generating apparatus to Kuala Lumpur, Malaysia.\n\nAn unexplained presence, a strange feeling, or an everyday moment that is hard to put into words: tell the apparatus about your experience, and AI draws on traditional Japanese folklore to suggest a yōkai’s name, story, and appearance. Choose from the suggestions or invent a name yourself to make the yōkai your own.\n\nSIGGRAPH Asia is an international conference and exhibition exploring computer graphics and new ways for people to interact with technology. The 2026 event takes place on December 1–4 at the Kuala Lumpur Convention Centre (KLCC).\n\nWhat kind of yōkai will emerge from your everyday mysteries? We look forward to seeing you there!', ('https://asia.siggraph.org/2026/', 'SIGGRAPH Asia 2026 official website')),
    ('Event', '2026/11', 'jsda-11th-2026.jpg', 'We’re joining the Japan Society for Digital Archive 11th Annual Meeting!', 'BAKEBAKE member Riri Ikebe of Japan Women’s University is scheduled to present at the 11th Annual Meeting of the Japan Society for Digital Archive. The meeting will take place on November 7–8, 2026, at Kindai University’s Higashiosaka Campus.\n\nThe presentation will introduce our yōkai-generating apparatus, which helps people express strange everyday experiences, anxieties, and feelings that are hard to put into words through names, descriptions, and images of yōkai. It retrieves related stories from the Kaii-Yokai Folklore Database maintained by the International Research Center for Japanese Studies. Participants then choose or revise suggestions from generative AI to give form to their experiences.\n\nDrawing on our exhibition practice, the talk will explore how personal experiences can become an entry point into digital archives. It will also discuss how to show the relationship between generated works and the folklore they reference, and how to let users trace those works back to the original records.\n\nTalk title: Developing a Yōkai Generation Interface to Describe Inexplicable Experiences via Digital Archives<br>Practical Challenges in Constructing a Platform with Generative AI and a Yōkai-Kaii Database\n\nPresenter: Riri Ikebe<br>Co-authors: Hiroki Ichikura, Mirai Hoshikawa, Kosuke Shimizu\n\nThe talk has taken place. <a class="u" href="jsda-11th-2026-report.html">Read our report</a>', ('https://taikai.digitalarchivejapan.org/11th/', '11th Annual Meeting official website (Japanese)')),
    ('Event', '2026/09/02', 'foss4g-2026-presentation-1.jpg', 'Presented at FOSS4G 2026', 'On September 2, 2026, we presented our research at FOSS4G 2026, an international conference on open-source mapping and geospatial technology. We explored how stories connect with places using 33,378 records from the Kaii-Yokai Folklore Database maintained by the International Research Center for Japanese Studies.\n\nOld stories about yōkai, the mysterious beings of Japanese folklore, often mention a riverbank, mountain pass, or village edge. These descriptions offer clues about a setting even without an address. We used software to extract such clues from the stories and compare them with map information about rivers, coastlines, and administrative areas.\n\nOur approach keeps track of how precisely a place is known. A story located only within a prefecture remains associated with that area; one with clearer evidence can be narrowed down to a municipality. The words in the story are preserved alongside this information, so a marker on the map is not mistaken for the exact site of an event.\n\nAbout 28% of the records contain place names, while about 75% contain words describing places. Kappa stories tend to use water-related language, and ghost stories tend to use words about death and mourning. These findings describe how places appear in the stories.\n\nKeeping these clues and uncertainties visible helps us explore local culture through maps: what stories people told about their surroundings, and how they understood familiar places.\n\nTalk title: Geographic Visualization of the Kaii-Yokai Folklore Database Using Open-Source GIS and NLP', ('https://talks.osgeo.org/foss4g-2026/talk/LGWHNG/', 'Read the abstract on the FOSS4G 2026 website')),
    ("Exhibition", "2026/02 – 2026/05", "venue.jpg", "Exhibited at YOKAI EXPO 2026, Shodoshima",
     "The revised apparatus was exhibited at YOKAI EXPO 2026, Japan's largest yōkai fair, held on February 22, 2026 at Tonosho Town Hall (Furetopia Hall) on Shodoshima, Kagawa. Kazuhiko Komatsu, the leading scholar of yōkai studies, tried it and gave an evaluation based on his expertise. Exhibitions continued at further venues; 79 sessions produced 66 yōkai.", ("https://www.yokaiexpo.com/", "YOKAI EXPO website")),
    ("Event", "2026/01/10", "jsda-10th-2026-photo.jpg", "Presentations at the Japan Society for Digital Archive 10th Annual Meeting and the 4th DH Young Researchers' Meeting",
     "Poster presentation [P10] of the yōkai map and apparatus design at Hitotsubashi Hall. Proceedings published in the Journal of the Japan Society for Digital Archive.", ("https://www.jstage.jst.go.jp/article/jsda/9/s2/9_s226/_article/-char/ja", "Proceedings (J-STAGE)")),
    ("Workshop", "2025", None, "Exhibition in a special class at Shonan Shirayuri Gakuen Junior and Senior High School",
     "Exhibition as part of a special class.", None),
    ("Exhibition", "2025/12/02 – 12/03", "xr-kaigi-2025.jpg", "Exhibited at XR Kaigi 2025",
     "Shown at the Iwaken Lab. booth on the expo floor of XR Kaigi 2025, one of Japan's largest XR conferences: the apparatus and the XR folklore experience. Exhibit layout and interaction were redesigned from visitor feedback.", ("https://www.xrkaigi.com/", "XR Kaigi")),
    ("Exhibition", "2025/11/22", "xr-meetup-aichi.jpg", "Exhibited at XR Meetup Aichi 2025 #1",
     "Exhibition of the apparatus, the XR folklore experience, and the yōkai map at the Tōkai-area XR community event held at KITTE Nagoya / JP Tower Nagoya Hall & Conference.", ("https://peatix.com/event/4530538", "Event page (Peatix)")),
    ("Event", "2025/09/12", "tokyo-node-final-pitch.jpg", "Final Pitch at TOKYO NODE \"XR HACKATHON\"",
     "A city-experience XR hackathon run by TOKYO NODE LAB with Niantic Spatial (July–October 2025). After the development period the team advanced to the Final Pitch on September 12.", ("https://www.tokyonode.jp/lab/events/20250619_01/index.html", "Event page (TOKYO NODE)")),
    ("Exhibition", "2025/08/20", "tsukuba-connect-79.jpg", "Live demo at TSUKUBA CONNÉCT #79",
     "Live demo of the XR folklore experience at the Demo Table of the XR-themed edition of TSUKUBA CONNÉCT, held at Tsukuba Startup Park.", ("https://civicpower.jp/event/735/", "Event page")),
]

# ------------------------------------------------------------ publications (year -> entries: authors, title, venue, date, link)
PUBS = [
    ("2026", [
        ("Kosuke Shimizu, Riri Ikebe, Hiroki Ichikura, Mirai Hoshikawa", "Naming the Inexplicable: A Generative Apparatus for Rehearsing Yōkai-Making in Compressed Communal Time", "SIGGRAPH Asia 2026 Art Papers", "2026.12", ("https://doi.org/10.1145/3829215.3843681", "DOI: 10.1145/3829215.3843681")),
        ("Kosuke Shimizu, Riri Ikebe, Hiroki Ichikura, Mirai Hoshikawa", "BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai", "Proceedings of the 14th International Conference on Human-Agent Interaction (HAI '26), ACM. Best Poster Award", "2026.11", ("https://doi.org/10.1145/3841580.3845680", "DOI: 10.1145/3841580.3845680")),
        ("池辺莉々, 一倉弘毅, 干川未来, 清水紘輔", "デジタルアーカイブを基盤とした不可解な体験の記述に向けた妖怪生成システムの開発：生成AIと妖怪・怪異データベースを用いた実践と課題", "デジタルアーカイブ学会誌, Vol. 10, No. s2, pp. s59–s62", "2026.11", ("https://doi.org/10.24506/jsda.10.s2_s59", "DOI: 10.24506/jsda.10.s2_s59")),
        ("Kosuke Shimizu, Hiroki Ichikura, Riri Ikebe, Mirai Hoshikawa", "From Point Anchors to Geospatial Support: A Resolution-Aware Representation of Toponymic and Non-Toponymic Place Evidence in a Japanese Yokai Archive", "Int. Arch. Photogramm. Remote Sens. Spatial Inf. Sci., L-4/W1-2026, pp. 283–290", "2026.08", ("https://doi.org/10.5194/isprs-archives-L-4-W1-2026-283-2026", "DOI: 10.5194/isprs-archives-L-4-W1-2026-283-2026")),
    ]),
    ("2025", [
        ("一倉弘毅, 清水紘輔, 干川未来, 池辺莉々", "[P10] 没入型技術とAIを活用した妖怪のインタラクティブなデジタルプラットフォーム『ばけばけXR』の取り組み", "デジタルアーカイブ学会誌, Vol. 9, No. s2, pp. s226–s229", "2025", ("https://doi.org/10.24506/jsda.9.s2_s226", "DOI: 10.24506/jsda.9.s2_s226")),
    ]),
]
J["pubs"] = E["pubs"] = PUBS

# ------------------------------------------------------------ articles
J["articles"] = [("note", "2026/02/22", "～妖怪EXPO2026に参加しました～", "妖怪生成装置の制作背景と、体験を名前・物語・姿にする仕組みを紹介しています。", "https://note.com/galileonics/n/nb37f8924070f", "venue.jpg")]
E["articles"] = [("note", "2026/02/22", "Exhibiting at YOKAI EXPO 2026 (Japanese)", "The ideas and design behind the yōkai-generating apparatus.", "https://note.com/galileonics/n/nb37f8924070f", "venue.jpg")]

# ------------------------------------------------------------ about page text
J["about_sections"] = [
    ("Why Yōkai", "妖怪を知ることは、人を知ること",
     "人々は昔から、それまでの知識では説明できない不思議な出来事を、妖怪という存在のしわざとして理解し、名前をつけ、語り伝えることで共同体の知識として分かち合ってきた。妖怪は人の心を映してつくられたものであり、妖怪を知ることは、人と社会を知ることでもある。昔の人々の不安や暮らしと、今を生きる私たちの不安や暮らしは、どのようにつながっているのか。Project BAKEBAKE は、妖怪を手がかりにこの問いを考えている。"),
    ("Concept", "妖怪伝承を三つの方向から扱う",
     "一つめは、伝承を解析すること。国際日本文化研究センターの「怪異・妖怪伝承データベース」に収められた 3 万 5 千件を超える記録を計算論的に分析し、伝承の分布や偏り、類型を読み直す。地名や「川辺」「道」「家」といった場所の手がかりから伝承の位置をおおまかに特定し、妖怪マップや百鬼夜行として公開している。<br><br>"
     "二つめは、今の体験を妖怪として分かち合うこと。うまく言葉にできない違和感や不思議な体験を入力すると、似た伝承の記録を手がかりに、名前と物語、姿をもつ妖怪をつくる妖怪生成装置を制作し、展示している。<br><br>"
     "三つめは、怪異を体験し、確かめること。江戸の写し絵や歌舞伎の舞台仕掛けのように、人々は怪異を観客に体験させる技術を育ててきた。私たちは立体音響や空気砲による触覚、XR を、その現代の表現手段として位置づけ、伝承の場面を身体で追体験できる Bakebake XR を制作している。"),
    ("Living Archive", "生きたアーカイブとしての伝承",
     "伝承は、記録として保存されてきただけではない。人々は不思議な出来事に出会うたびに名前と姿を与え、語り直し、新しい妖怪を生み出してきた。私たちは伝承を、保存された記録であると同時に、今も新しいものを生み出しうる媒体、つまり生きたアーカイブとして捉えている。これまでの展示では、来場者とともに 150 体を超える妖怪が生まれた。記録を手がかりに、伝承の営みを今あらためて実践するとき、何をつくり、何に気をつけるべきか。その問いを、展示と研究を通じて考え続けている。"),
]
E["about_sections"] = [
    ("Why Yōkai", "To know yōkai is to know people",
     "For centuries, people in Japan have made sense of strange events that their knowledge could not explain by attributing them to yōkai, naming them, and passing the stories on as knowledge shared by the community. Yōkai were made by people projecting their minds onto the world, so to know yōkai is also to know people and their societies. How do the worries and lives of people in the past relate to our own today? Project BAKEBAKE explores this question through yōkai."),
    ("Concept", "Three directions of work on yōkai folklore",
     "The first is analyzing folklore. We computationally analyze the more than 35,000 records of the Database of Folktales of Mysterious Phenomena and Yōkai at the International Research Center for Japanese Studies, re-reading the distribution, biases, and types of the stories. From place names and clues such as riversides, roads, and houses, we roughly locate where each story belongs, and share the results as the yōkai map and Hyakki Yagyō.<br><br>"
     "The second is sharing today's experiences as yōkai. We build and exhibit the yōkai-generating apparatus: describe an unease or strange experience that is hard to put into words, and it draws on similar folklore records to create a yōkai with a name, a story, and a form.<br><br>"
     "The third is experiencing and testing the uncanny. Like the magic-lantern shows of Edo and the stage machinery of kabuki, people have long developed techniques for letting audiences experience the uncanny. We treat spatial audio, air-pulse haptics, and XR as present-day means of that practice, and are making Bakebake XR, in which visitors relive scenes from folklore with their bodies."),
    ("Living Archive", "Folklore as a living archive",
     "Folklore has not only been preserved as records. Each time people met something strange, they gave it a name and a form, retold it, and brought new yōkai into being. We see folklore both as a preserved record and as a medium that can still generate something new: a living archive. Visitors to our exhibitions have created more than 150 yōkai with us. When we enact the practice of folklore again today, guided by its records, what should we make, and what should we be careful about? We keep asking this through our exhibitions and research."),
]
J["research_groups"] = [
    ("Archive Analysis", "アーカイブ分析", "伝承データの計算論的解析", "地理的支持の表現、偏りの診断、多軸の関連検索。妖怪マップと関連妖怪検索。"),
    ("Generative Apparatus", "生成装置", "悩みを外在化するインターフェースとしての妖怪", "体験から名前・語り・図像を生成し、感熱紙に印字して手渡す装置。展示と調査。"),
    ("Embodied Experience", "体験・検証", "怪異を体験し、確かめる", "立体音響と空気砲による触覚の増幅、伝承の舞台を再構成した XR 体験。Bakebake XR。"),
]
E["research_groups"] = [
    ("Archive Analysis", "", "Computational analysis of folklore records", "Geospatial support representation, bias diagnosis, multi-axis related-record search. The yōkai map and related-yōkai search."),
    ("Generative Apparatus", "", "Yōkai as an interface for externalizing worries", "An apparatus that generates a name, narrative, and image from an account, prints it on thermal paper, and hands it over. Exhibition and survey."),
    ("Embodied Experience", "", "Experiencing and testing the uncanny", "Amplifying touch with spatial audio and air pulses, and XR experiences that reconstruct the settings of folklore. Bakebake XR.")
]



ACT_SUMMARIES = {'ja': {'yokai-expo-2027': '2027年2月21日（日）、小豆島で開催されるYOKAI EXPO 2027に参加します！', 'symposium-2027': '2027年3月13日（土）、筑波大学 東京キャンパス（茗荷谷）にて文化的デジタルアーカイブ活用シンポジウムを開催します。参加無料・要申込。', 'ieee-vr-2027': 'IEEE VR 2027のXR Galleryに採択され、$500のトラベルアワードもいただきました。伝承データの解析から生まれるXR展示を制作中です。', 'siggraph-asia-2026-report': 'SIGGRAPH Asia 2026（クアラルンプール）のArt Papersにて、妖怪生成装置の論文を発表しました。Living Archiveを中心にたくさんの議論ができました。', 'hai-2026-award': 'HAI 2026（大阪）でのポスター発表「BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai」が、Best Poster Awardを受賞しました。', 'hai-2026': 'HAI 2026（大阪）にて、曖昧な体験を妖怪として見える形にする「妖怪生成装置」の論文を発表します。', 'jsda-11th-2026': '池辺莉々がデジタルアーカイブ学会 第11回研究大会で発表予定です。妖怪生成装置の実践と、伝承アーカイブを生成AIと組み合わせて活用する際の課題を紹介します。', 'jsda-11th-2026-report': '池辺莉々がデジタルアーカイブ学会 第11回研究大会で、妖怪生成装置の展示実践と、生成した妖怪を元の伝承へ遡れるようにする課題を発表しました。', 'siggraph-asia-2026': 'SIGGRAPH Asia 2026に出展します。あなたの体験から妖怪が生まれる「妖怪生成装置」を紹介します。', 'foss4g-2026': '約3万3千件の妖怪伝承から、物語と場所のつながりを読み解く研究を紹介しました。'}, 'en': {'yokai-expo-2027': 'BAKEBAKE will take part in YOKAI EXPO 2027 on Shodoshima on February 21, 2027!', 'symposium-2027': 'A symposium on using cultural digital archives, March 13, 2027, at the University of Tsukuba Tokyo Campus (Myogadani). Free, registration required.', 'ieee-vr-2027': 'BAKEBAKE was accepted to the IEEE VR 2027 XR Gallery with a $500 travel award. We are building an XR exhibition grown out of our analysis of folklore records.', 'siggraph-asia-2026-report': 'We presented our paper on the yōkai-generating apparatus at SIGGRAPH Asia 2026 Art Papers in Kuala Lumpur, sparking many conversations about folklore as a living archive.', 'hai-2026-award': 'Our poster at HAI 2026 in Osaka, “BAKEBAKE: Making Ambiguous Experiences Visible through Generative Yōkai,” received the Best Poster Award.', 'hai-2026': 'We are presenting our paper on the yōkai-generating apparatus, which makes ambiguous experiences visible as yōkai, at HAI 2026 in Osaka.', 'jsda-11th-2026': 'Riri Ikebe is scheduled to present our yōkai-generating apparatus and the challenges of connecting folklore archives with generative AI at the 11th Annual Meeting.', 'jsda-11th-2026-report': 'Riri Ikebe presented our yōkai-generating apparatus at the 11th Annual Meeting, with results from exhibitions and the challenge of tracing generated yōkai back to their source stories.', 'siggraph-asia-2026': 'We’re exhibiting at SIGGRAPH Asia 2026! Discover an apparatus that turns your experiences into yōkai.', 'foss4g-2026': 'Exploring the links between stories and places through more than 33,000 records of Japanese yōkai folklore.'}}

WORK_SLUGS = ["apparatus", "race", "map", "search", "xr", "hyakki"]
ACT_SLUGS = ["symposium-2027", "ieee-vr-2027", "yokai-expo-2027", "siggraph-asia-2026-report", "hai-2026-award", "hai-2026", "jsda-11th-2026-report", "siggraph-asia-2026", "jsda-11th-2026", "foss4g-2026", "yokai-expo-2026", "jsda-2026", "shonan-shirayuri", "xr-kaigi", "xr-meetup-aichi", "tokyo-node-xr-hackathon", "tsukuba-connect-79"]
RECORD_PHOTOS = {"venue.jpg", "booth.jpg", "receipts.jpg"}   # 記録写真は白黒。装置の画面と生成図像はカラー。Activities ページの写真はカラー（color=True）。

# ================================================================ rendering
ICON = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M14 3h7v7" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M21 3 11 13" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M19 13v7H4V5h7" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def plink(name):
    if name not in LINK:
        return ""
    u = LINK[name]
    return f'<a class="plink" href="{u}" target="_blank" rel="noopener" aria-label="{u}">{ICON}<span>{u.replace("https://", "").rstrip("/")}</span></a>'


def img(assets, name, alt="", cls="", color=False):
    if name == 'siggraph-asia-2026-logo.png':
        cls = (cls + ' event-logo').strip()
        alt = alt or 'SIGGRAPH Asia 2026 Kuala Lumpur'
    if name == 'hai-2026-logo.png':
        cls = (cls + ' event-logo hai-logo').strip()
        alt = alt or 'HAI 2026'
    if name == 'jsda-11th-2026.jpg':
        cls = (cls + ' event-banner').strip()
        alt = alt or 'Japan Society for Digital Archive, 11th Annual Meeting, November 7–8, 2026, Kindai University'
    bw = " bw" if not color and (name in RECORD_PHOTOS or name.startswith("m_")) else ""
    c = (cls + bw).strip()
    attr = f' class="{c}"' if c else ""
    return f'<img src="{assets}assets/{name}" alt="{alt}"{attr}>'


def shell(lang, page, body, root, home=False, title=None, description=None, langs=True, head=""):
    """root: prefix back to the language root ('' or '../'). Assets sit one level above the EN root.
    langs=False drops the JP/EN switch for pages that exist in one language only; head adds lines to <head>."""
    body = '\n'.join(line.rstrip() for line in body.splitlines())
    t = T[lang]
    assets = root + ("../" if lang == "en" else "")
    nav = "".join(f'<a href="{root}{p}.html"{" class=on" if p == page.split("/")[0] else ""}>{n}</a>' for p, n in NAV)
    cur = f"{page}.html" if page in dict(NAV) or page == "index" else page
    if lang == "ja":
        ja, en = root + cur, root + "en/" + cur
    else:
        ja, en = root + "../" + cur, root + cur
    langs = f'<span class="langs"><a href="{ja}" class="{"cur" if lang=="ja" else ""}">JP</a><a href="{en}" class="{"cur" if lang=="en" else ""}">EN</a></span>' if langs else ""
    fnav = "".join(f'<a href="{root}{p}.html">{n}</a>' for p, n in NAV)
    ttl = t["title"] + ("" if page == "index" else " | " + (title or dict(NAV).get(page, "")))
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{ttl}</title>
<meta name="description" content="{escape(description or (t['title'] + ' | ' + t['full']), quote=True)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Project BAKEBAKE">
<meta property="og:title" content="{escape(ttl, quote=True)}">
<meta property="og:description" content="{escape(description or t['full'], quote=True)}">
<meta property="og:image" content="https://bakebake.org/assets/venue.jpg">
<meta name="twitter:card" content="summary_large_image">{head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kaisei+Tokumin:wght@400;500;700;800&display=swap">
<link rel="stylesheet" href="{assets}site.css">
</head>
<body>
<header class="top{' over' if home else ''}">
  <div class="wrap bar">
    <a class="brand" href="{root}index.html"><img class="mark" src="{assets}assets/bakebake-logo.png" alt="" width="80" height="80">Project BAKEBAKE</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="gnav" aria-label="Menu"><span></span></button>
    <nav id="gnav">{nav}{langs}</nav>
  </div>
</header>
<script>(function(){{var h=document.querySelector('.top'),b=h&&h.querySelector('.menu-btn');if(!b)return;b.addEventListener('click',function(){{var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o)}});}})();</script>
{body}
<footer>
  <div class="wrap">
    <nav class="fnav">{fnav}</nav>
    <div class="frow">
      <div class="fnote">{t['data']}<br>{t['copyright']}</div>
    </div>
  </div>
</footer>
</body>
</html>
"""


def card(root, assets, label, date, image, title, href):
    im = img(assets, image) if image else '<span class="ph logo"></span>'
    return f'<a class="card" href="{root}{href}"><figure>{im}</figure><span class="lab">{label}</span>{f"<time>{date}</time>" if date else ""}<b>{title}</b></a>'


def apparatus_trial(lang, bare=False):
    label = '妖怪生成装置を体験する' if lang == 'ja' else 'Try the yōkai-generating apparatus'
    link = f'<a class="btn" href="https://bakemon.net/" target="_blank" rel="noopener">{label}（bakemon.net）</a>'
    return link if bare else f'<p>{link}</p>'


def map_link(lang):
    label = '妖怪マップを見る' if lang == 'ja' else 'Open the yōkai map'
    return f'<a class="btn" href="https://bakemon.net/map" target="_blank" rel="noopener">{label}（bakemon.net/map）</a>'


def work_title(lang, w):
    return w[4] if lang == "ja" else w[3]


def yt_thumb(video):
    return f'<img src="https://img.youtube.com/vi/{video[0].split("?")[0]}/hqdefault.jpg" alt="">'


def page_index(lang):
    t = T[lang]; root = ""; assets = "../" if lang == "en" else ""
    w = t["works"]; a = t["acts"]
    pick = [card(root, assets, a[k][0], a[k][1], a[k][2], a[k][3], f"activities/{ACT_SLUGS[k]}.html") for k in range(len(a))]
    pick[2:2] = [card(root, assets, "Publication", "2026.12", "contemporary.jpg", t["pubs"][0][1][0][1], "publications.html")]
    cards = "".join(pick)
    prev, nxt = ('前へ', '次へ') if lang == 'ja' else ('Previous', 'Next')
    pick_nav = (f'<div class="pick-nav"><button type="button" data-step="-1" aria-label="{prev}">←</button>'
                f'<button type="button" data-step="1" aria-label="{nxt}">→</button></div>')
    marquee = (f'<div class="marquee" tabindex="0" aria-label="{t["pickup"]}"><div class="marquee-track">'
               f'<div class="marquee-set">{cards}</div>'
               f'<div class="marquee-set" aria-hidden="true">{cards.replace("<a class=", "<a tabindex=-1 class=")}</div>'
               f'</div></div>{PICK_JS}')
    mem = "".join(f'<li>{img(assets, PHOTO[en], en, "face")}<div><b>{en}{plink(en)}</b><span class="ja">{ja}</span><span>{role}</span><span class="aff">{aff}</span></div></li>'
                  for en, ja, role, aff, *_ in t["groups"][0][2])
    body = f"""
<section class="hero">
  <div class="photo" aria-hidden="true"><img src="{assets}assets/venue.jpg" alt=""><span class="grain"></span></div>
  <div class="wrap hero-in">
    <h1>Project<br>BAKEBAKE</h1>
    <p class="sub">{t['hero_sub']}</p>
  </div>
</section>

<section class="sec whats">
  <div class="wrap">
    <h2>{t['whats_h']}</h2>
    <p class="full">{t['full']}</p>
    <p>{t['whats']}</p>
    <div class="btns"><a class="btn" href="about.html">{t['more']}</a>{apparatus_trial(lang, bare=True)}{map_link(lang)}</div>
  </div>
</section>

<section class="sec">
  <div class="wrap pick-head">
    <h2>{t['pickup']}</h2>
    {pick_nav}
  </div>
  {marquee}
  <div class="wrap"><a class="btn" href="activities.html">{t['more']}</a></div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>{t['members_h']}</h2>
    <ul class="mlist">{mem}</ul>
    <a class="btn" href="team.html">{t['more']}</a>
  </div>
</section>

<section class="sec contact">
  <div class="wrap">
    <div><h2>{t['contact_h']}</h2><p>{t['contact_p']}</p></div>
    <a class="btn" href="contact.html">{t['get_in_touch']}</a>
  </div>
</section>
"""
    return shell(lang, "index", body, root, home=True)


ABOUT_SLIDES = {
    "Why Yōkai": [("about-what-is-yokai.jpg", "不思議な体験の「種」に、名前と姿が与えられて妖怪になる（SIGGRAPH Asia 2026 の発表スライドより）",
                   "A seed of the strange meets a supernatural phenomenon and is given a name and a form (from our SIGGRAPH Asia 2026 talk)")],
    "Concept": [("about-three-directions.jpg", "三つの方向の研究が、妖怪を通じて人を理解するという問いを囲む",
                 "Three directions of work surround one question: understanding people through yōkai")],
    "Living Archive": [("about-living-archive.jpg", "記録としての伝承と、新しいものを生み出す媒体としての伝承",
                        "Folklore as an archive, and folklore as a generative medium"),
                       ("about-generations.jpg", "展示で生まれた 150 体を超える妖怪",
                        "More than 150 yōkai created at our exhibitions")],
}
ABOUT_CLIPS = [("clip-hyakki-parade", "解析する", "Analyze", "works/hyakki.html"),
               ("clip-apparatus-generate", "分かち合う", "Share", "works/apparatus.html"),
               ("clip-xr-air-cannon", "体験する", "Experience", "works/xr.html")]


def about_media(lang, assets, key):
    out = "".join(f'<figure class="slide">{img(assets, f, c[0] if lang == "ja" else c[1])}<figcaption>{c[0] if lang == "ja" else c[1]}</figcaption></figure>'
                  for f, *c in ((x[0], x[1], x[2]) for x in ABOUT_SLIDES.get(key, [])))
    if key == "Concept":
        out += '<div class="clips three">' + "".join(
            f'<a href="{h}"><figure><video src="{assets}assets/{c}.mp4" poster="{assets}assets/{c}.jpg" autoplay muted loop playsinline preload="metadata"></video><figcaption>{ja if lang == "ja" else en}</figcaption></figure></a>'
            for c, ja, en, h in ABOUT_CLIPS) + '</div>'
    return out


def page_about(lang):
    t = T[lang]; assets = "../" if lang == "en" else ""
    secs = "".join(f'<section class="blk"><span class="lab">{k}</span><h2>{h}</h2><p>{p}</p>{about_media(lang, assets, k)}</section>' for k, h, p in t["about_sections"])
    groups = "".join(f'<li><b>{en}</b>{"<span class=ja>"+ja+"</span>" if ja else ""}<span class="sub">{sub}</span><p>{p}</p><a class="u" href="team.html">{t["more"]}</a></li>' for en, ja, sub, p in t["research_groups"])
    body = f"""
<section class="page">
  <div class="wrap">
    <span class="lab">{t['program']}</span>
    <h1>About</h1>
    <p class="pagesub">{t['full']}</p>
    <figure class="wide">{img(assets, "venue.jpg")}<figcaption>{'YOKAI EXPO 2026, Shodoshima' if lang=='en' else '妖怪EXPO 2026、小豆島'}</figcaption></figure>
    {secs}
    <section class="blk"><span class="lab">Research Groups</span><ul class="groups">{groups}</ul></section>
  </div>
</section>
"""
    return shell(lang, "about", body, "")


def page_team(lang):
    t = T[lang]; assets = "../" if lang == "en" else ""
    out = []
    for en, ja, members in t["groups"]:
        cards = "".join(f'<li>{img(assets, PHOTO[m[0]], m[0], "face")}<b>{m[0]}{plink(m[0])}</b><span class="ja">{m[1]}</span><span>{m[2]}</span><span class="aff">{m[3]}</span>{"<p class=bio>"+m[4]+"</p>" if len(m) > 4 else ""}</li>' for m in members)
        out.append(f'<section class="blk"><h2>{en}{" <small>"+ja+"</small>" if ja else ""}</h2><ul class="team">{cards}</ul></section>')
    body = f'<section class="page"><div class="wrap"><h1>Team</h1>{"".join(out)}</div></section>'
    return shell(lang, "team", body, "")


def page_works(lang):
    """List: thumbnail, tags, title. One grid, not split by year."""
    t = T[lang]; assets = "../" if lang == "en" else ""
    items = []
    for i, (_, image, tags, ten, tja, _text, _strip, video) in enumerate(t["works"]):
        im = img(assets, image) if image else yt_thumb(video)
        tg = "".join(f'<span class="tag">{x}</span>' for x in tags)
        items.append(f'<a class="wcard" href="works/{WORK_SLUGS[i]}.html"><figure>{im}</figure><div class="tags">{tg}</div><b>{ten}</b><small>{tja}</small></a>')
    body = f'<section class="page"><div class="wrap"><h1>Works</h1><section class="blk"><div class="wgrid">{"".join(items)}</div></section></div></section>'
    return shell(lang, "works", body, "")


WORK_CLIPS = {
    "apparatus": [("clip-apparatus-records", ("体験に近い伝承の記録を探す", "Finding folklore records close to an experience")),
                  ("clip-apparatus-generate", ("体験から妖怪の姿が生まれる", "A yōkai takes form from an experience"))],
    "xr": [("clip-xr-soma", ("伝承の舞台を再構成した XR 空間", "An XR space reconstructed from the settings of folklore")),
           ("clip-xr-air-cannon", ("空気砲で首すじに「ぞわっ」とする感覚を届ける", "An air cannon sends a shiver down the back of the neck"))],
    "hyakki": [("clip-hyakki-parade", ("地図の上に集まる妖怪たち", "Yōkai gathering on the map"))],
}


def page_work_detail(lang, i):
    t = T[lang]; root = "../"; assets = root + ("../" if lang == "en" else "")
    year, image, tags, ten, tja, text, strip, video = t["works"][i]
    lead = 'race-screen.jpg' if WORK_SLUGS[i] == 'race' else image   # the card shows the map alone, the page the whole screen
    media = f'<figure class="lead">{img(assets, lead)}</figure>' if lead else ""
    if video:
        media += f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{video[0]}" title="{video[1]}" loading="lazy" allowfullscreen></iframe><figcaption>{video[1]}</figcaption></div>'
    st = f'<figure class="strip">{img(assets, strip[0])}<figcaption>{strip[1]}</figcaption></figure>' if strip else ""
    tg = "".join(f'<span class="tag">{x}</span>' for x in tags)
    paragraphs = ''.join(f'<p>{paragraph}</p>' for paragraph in text.split('\n\n'))
    links = ''
    clips = WORK_CLIPS.get(WORK_SLUGS[i], [])
    if clips:
        media += '<div class="clips">' + ''.join(f'<figure><video src="{assets}assets/{c}.mp4" poster="{assets}assets/{c}.jpg" autoplay muted loop playsinline preload="metadata"></video><figcaption>{cap[0] if lang == "ja" else cap[1]}</figcaption></figure>' for c, cap in clips) + '</div>'
    if WORK_SLUGS[i] == 'apparatus':
        finding = ('展示からは、名前や姿を与えることで、言葉になっていなかった不安や不思議な体験を、眺めて人と分かち合えるものとして外に出せることが見えてきた。また、不思議なものの居場所が、自然や外の超自然的な存在から、仕事や制度、心の中の重圧へと移っていく例も見られた。（SIGGRAPH Asia 2026 Art Papers）'
                   if lang == 'ja' else
                   'Our exhibitions showed that giving a name and a form lets people bring an unspoken unease or strange experience out into the world, where it can be looked at and shared. We also saw the source of the uncanny shift from nature and supernatural beings outside us toward work, institutions, and inner pressures. (SIGGRAPH Asia 2026 Art Papers)')
        paragraphs += f'<p>{finding}</p>'
        note_label = '制作の背景と仕組みをnoteで読む' if lang == 'ja' else 'Read about the ideas and design on note (Japanese)'
        links = f'<p><a class="u" href="https://note.com/galileonics/n/nb37f8924070f" target="_blank" rel="noopener">{note_label}</a></p>' + apparatus_trial(lang)
    if WORK_SLUGS[i] == 'map':
        links = f'<p>{map_link(lang)}</p>'
    if WORK_SLUGS[i] == 'hyakki':
        hyakki_label = '百鬼夜行で遊ぶ（bakemon.net/hyakki）' if lang == 'ja' else 'Play Hyakki Yagyō (Japanese, bakemon.net/hyakki)'
        links = f'<p><a class="btn" href="https://bakemon.net/hyakki" target="_blank" rel="noopener">{hyakki_label}</a></p>'
    if WORK_SLUGS[i] == 'race':
        play_label = '妖怪アーカイブレースで遊ぶ' if lang == 'ja' else 'Play Yōkai Archive Race (Japanese)'
        links = f'<p><a class="btn" href="{assets}race/index.html">{play_label}</a></p>'
    body = f"""
<section class="page detail">
  <div class="wrap">
    <a class="back" href="{root}works.html">← Works</a>
    <div class="tags">{tg}{f"<time>{year}</time>" if year else ""}</div>
    <h1>{ten}<small>{tja}</small></h1>
    {media}
    <div class="txt">{paragraphs}{links}</div>
    {st}
  </div>
</section>
"""
    return shell(lang, f"works/{WORK_SLUGS[i]}.html", body, root, title=ten,
                 description=text.split('\n\n')[0] if WORK_SLUGS[i] == 'apparatus' else None)


def page_activities(lang):
    t = T[lang]; assets = "../" if lang == "en" else ""
    items = []
    for i, (label, date, image, title, text, link) in enumerate(t["acts"]):
        im = f'<figure>{img(assets, image, color=True)}</figure>' if image else '<figure><span class="ph logo"></span></figure>'
        summary = ACT_SUMMARIES[lang].get(ACT_SLUGS[i])
        intro = f'<p>{summary}</p>' if summary else ''
        items.append(f'<a class="acard" href="activities/{ACT_SLUGS[i]}.html">{im}<div class="meta"><span class="lab">{label}</span>{activity_time(date)}</div><b>{title}</b>{intro}</a>')
    body = f'<section class="page"><div class="wrap"><h1>Activities</h1><div class="agrid">{"".join(items)}</div></div></section>'
    return shell(lang, "activities", body, "")


def activity_time(date):
    iso = date.replace('/', '-')
    attr = f' datetime="{iso}"' if len(iso) in (7, 10) and all(part.isdigit() for part in iso.split('-')) else ''
    return f'<time{attr}>{date}</time>'


PICK_JS = """<script>
(function () {
  var m = document.querySelector('.marquee');
  if (!m) return;
  var set = m.querySelector('.marquee-set');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (still) return;
  m.classList.add('loop');
  var pos = 0, hold = 0, timer;
  function width() { return set.offsetWidth; }
  function rest(ms) { hold++; clearTimeout(timer); timer = setTimeout(function () { hold = 0; pos = m.scrollLeft; }, ms); }
  function wrap() {
    var w = width();
    if (m.scrollLeft >= w) m.scrollLeft -= w;
    else if (m.scrollLeft <= 0) m.scrollLeft += w;
  }
  ['touchstart', 'wheel', 'keydown', 'pointerdown'].forEach(function (ev) {
    m.addEventListener(ev, function () { rest(2500); }, { passive: true });
  });
  m.addEventListener('scroll', function () { if (hold) { wrap(); pos = m.scrollLeft; rest(2500); } }, { passive: true });
  document.querySelectorAll('.pick-nav button').forEach(function (b) {
    b.addEventListener('click', function () {
      rest(3000); wrap();
      var card = set.querySelector('.card');
      var step = card ? card.offsetWidth + 24 : 300;
      m.scrollBy({ left: step * Number(b.dataset.step), behavior: 'smooth' });
    });
  });
  function tick() {
    if (!hold) {
      pos += 0.5;
      if (pos >= width()) pos -= width();
      m.scrollLeft = pos;
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
})();
</script>"""


SLIDE_JS = """<script>
document.querySelectorAll('.slides').forEach(function (deck) {
  var track = deck.querySelector('.slides-track');
  var count = deck.querySelector('.slides-count');
  var total = track.children.length;
  function current() { return Math.round(track.scrollLeft / track.clientWidth); }
  function show() { count.textContent = (current() + 1) + ' / ' + total; }
  deck.querySelectorAll('button[data-step]').forEach(function (b) {
    b.addEventListener('click', function () {
      var n = Math.min(total - 1, Math.max(0, current() + Number(b.dataset.step)));
      track.scrollTo({ left: n * track.clientWidth, behavior: 'smooth' });
    });
  });
  track.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
      e.preventDefault();
      deck.querySelector('button[data-step="' + (e.key === 'ArrowRight' ? 1 : -1) + '"]').click();
    }
  });
  track.addEventListener('scroll', show, { passive: true });
  show();
});
</script>"""


def slide_deck(lang, assets, folder, n):
    ja = lang == 'ja'
    base = f'{assets}assets/{folder}'
    figs = ''.join(
        f'<figure><img src="{base}/slide-{k:02d}.jpg" alt="{"発表スライド" if ja else "Slide"} {k}" width="1600" height="900"{"" if k == 1 else " loading=lazy"}></figure>'
        for k in range(1, n + 1))
    label = '発表スライド' if ja else 'Presentation slides'
    prev, nxt = ('前のスライド', '次のスライド') if ja else ('Previous slide', 'Next slide')
    pdf = 'PDFで見る' if ja else 'View as PDF'
    return (f'<section class="slides" aria-label="{label}"><h2>{label}</h2>'
            f'<div class="slides-track" tabindex="0">{figs}</div>'
            f'<div class="slides-nav"><button type="button" data-step="-1" aria-label="{prev}">←</button>'
            f'<span class="slides-count" aria-live="polite">1 / {n}</span>'
            f'<button type="button" data-step="1" aria-label="{nxt}">→</button>'
            f'<a class="u" href="{base}/{folder}.pdf" target="_blank" rel="noopener">{pdf}</a></div>'
            f'</section>{SLIDE_JS}')


def page_act_detail(lang, i):
    t = T[lang]; root = "../"; assets = root + ("../" if lang == "en" else "")
    label, date, image, title, text, link = t["acts"][i]
    media = f'<figure class="lead">{img(assets, image, color=True)}</figure>' if image else ""
    photo = ''
    if ACT_SLUGS[i] == 'foss4g-2026':
        captions = ('妖怪の成り立ちを紹介する、FOSS4G 2026での発表の様子',
                    '伝承データを地理情報として整理する手順を説明') if lang == 'ja' else (
                    'Introducing yōkai folklore during the FOSS4G 2026 presentation',
                    'Explaining how folklore records are organized into geographic information')
        media = f'<figure class="lead">{img(assets, image, captions[0])}<figcaption>{captions[0]}</figcaption></figure>'
        photo = f'<figure class="lead activity-photo">{img(assets, "foss4g-2026-presentation-2.jpg", captions[1])}<figcaption>{captions[1]}</figcaption></figure>'
    if ACT_SLUGS[i] == 'jsda-2026':
        captions = ('研究ポスターの前で撮影した発表の様子', '発表ポスターとプロジェクトメンバー') if lang == 'ja' else (
            'Project member with the research poster', 'Research poster and project member')
        media = (
            '<div class="jsda-gallery">'
            f'<figure>{img(assets, "jsda-10th-2026-photo.jpg", captions[0])}<figcaption>{captions[0]}</figcaption></figure>'
            f'<figure>{img(assets, "dh-young-researchers-2026-photo.jpg", captions[1])}<figcaption>{captions[1]}</figcaption></figure>'
            '</div>'
        )
    if ACT_SLUGS[i] == 'siggraph-asia-2026-report':
        caption = '「妖怪とは何か」を紹介する、SIGGRAPH Asia 2026での発表の様子' if lang == 'ja' else 'Introducing what yōkai are during the SIGGRAPH Asia 2026 talk'
        media = f'<figure class="lead">{img(assets, image, caption, color=True)}<figcaption>{caption}</figcaption></figure>'
        photo = slide_deck(lang, assets, 'siggraph-asia-2026-slides', 24)
        group = 'SIGGRAPH Asia 2026の会場にて' if lang == 'ja' else 'At the SIGGRAPH Asia 2026 venue'
        photo += f'<figure class="lead activity-photo">{img(assets, "siggraph-asia-2026-group.jpg", group, color=True)}<figcaption>{group}</figcaption></figure>'
    if ACT_SLUGS[i] == 'hai-2026-award':
        captions = ('HAI 2026 Best Poster Awardの表彰の様子', '受賞発表の様子') if lang == 'ja' else (
            'Receiving the Best Poster Award at HAI 2026', 'The award announcement at HAI 2026')
        media = f'<figure class="lead">{img(assets, image, captions[0])}<figcaption>{captions[0]}</figcaption></figure>'
        photo = f'<figure class="lead activity-photo">{img(assets, "hai-2026-award-announcement.jpg", captions[1])}<figcaption>{captions[1]}</figcaption></figure>'
        official = 'HAI 2026公式サイトに掲載された受賞者一覧' if lang == 'ja' else 'The award winners as listed on the official HAI 2026 website'
        photo += f'<figure class="lead activity-photo">{img(assets, "hai-2026-awards-official.png", official)}<figcaption>{official}</figcaption></figure>'
    if ACT_SLUGS[i] == 'jsda-11th-2026-report':
        cap = '近畿大学 東大阪キャンパスで発表する池辺莉々' if lang == 'ja' else 'Riri Ikebe presenting at Kindai University, Higashiosaka Campus'
        media = f'<figure class="lead compact">{img(assets, image, cap)}<figcaption>{cap}</figcaption></figure>'
        photo = slide_deck(lang, assets, 'jsda-11th-2026-slides', 15)
    l = f'<p><a class="u" href="{link[0]}" target="_blank" rel="noopener">{link[1]}</a></p>' if link else ""
    paragraphs = ''.join(f'<p>{paragraph}</p>' for paragraph in text.split('\n\n'))
    trial = apparatus_trial(lang) if ACT_SLUGS[i] in ('siggraph-asia-2026', 'siggraph-asia-2026-report') else ''
    body = f"""
<section class="page detail">
  <div class="wrap">
    <a class="back" href="{root}activities.html">← Activities</a>
    <div class="tags"><span class="lab">{label}</span>{activity_time(date)}</div>
    <h1>{title}</h1>
    {media}
    <div class="txt">{paragraphs}{l}{trial}</div>{photo}
  </div>
</section>
"""
    return shell(lang, f"activities/{ACT_SLUGS[i]}.html", body, root, title=title,
                 description=ACT_SUMMARIES[lang].get(ACT_SLUGS[i]))


def page_publications(lang):
    t = T[lang]
    out = []
    for y, entries in t["pubs"]:
        lis = []
        for au, ti, ve, da, link in entries:
            l = f' <a class="u" href="{link[0]}" target="_blank" rel="noopener">{link[1]}</a>' if link else ""
            lis.append(f'<li>❏ {au}, “{ti}”, {ve}, {da}.{l}</li>')
        out.append(f'<section class="blk"><h2>{y}</h2><ul class="pubs">{"".join(lis)}</ul></section>')
    body = f'<section class="page"><div class="wrap"><h1>Publications</h1>{"".join(out)}</div></section>'
    return shell(lang, "publications", body, "")


def page_articles(lang):
    t = T[lang]
    assets = "../" if lang == "en" else ""
    ph = '<span class="ph logo"></span>'
    lis = "".join(f'<a class="acard" href="{u}" target="_blank" rel="noopener"><figure>{img(assets, im, color=True) if im else ph}</figure><div class="meta"><span class="lab">{lab}</span><time>{d}</time></div><b>{ti}</b><p>{p}</p></a>' for lab, d, ti, p, u, im in t["articles"])
    body = f'<section class="page"><div class="wrap"><h1>Articles</h1><div class="agrid">{lis}</div></div></section>'
    return shell(lang, "articles", body, "")


def page_contact(lang):
    t = T[lang]
    body = f"""<section class="page"><div class="wrap"><h1>Contact</h1>
<p class="pagesub">{t['contact_p']}</p>
<p class="mail"><a class="u" href="mailto:shimizu@ai.iit.tsukuba.ac.jp">shimizu@ai.iit.tsukuba.ac.jp</a></p>
<p class="dim">{'University of Tsukuba · Japan Women’s University' if lang=='en' else '筑波大学 · 日本女子大学'}<br>{t['fund']}</p>
<p class="dim" style="margin-top:24px">{'Updates on X: ' if lang=='en' else '最新情報（X）: '}<a class="u" href="https://x.com/ksk432smz" target="_blank" rel="noopener">@ksk432smz</a> · <a class="u" href="https://x.com/icchy_yakumo" target="_blank" rel="noopener">@icchy_yakumo</a></p>
</div></section>"""
    return shell(lang, "contact", body, "")


# ------------------------------------------------------------ symposium (draft, not linked from the site)
EVENT_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSf_eSm6PUXtLdW74Q2-Wv7HDk1ElmXZ6eussMmOqJ3R9tGNdw/viewform"
EVENT_ORGANIZER = "日本財団HUMAIプログラム Giant Step（GS03）研究グループ"
EVENT_PROGRAM = [  # (time, part, title, speaker); part empty for breaks
    ("9:30〜", "", "受付", ""),
    ("10:00〜10:10", "", "開会", ""),
    ("10:10〜11:20", "第一部", "醍醐寺の文化財アーカイブ ― 作る理由と残す難しさ（仮題）", "姜 錫正 先生（醍醐寺霊宝館）"),
    ("11:20〜13:00", "", "昼休憩", ""),
    ("13:00〜14:10", "第二部", "人文知と情報知のはざまで ― データは人文学の問いに何を返せるか（仮題）", "山田 奨治 先生（国際日本文化研究センター）"),
    ("14:10〜14:25", "", "休憩", ""),
    ("14:25〜15:00", "成果報告会", J["full"], EVENT_ORGANIZER),
    ("15:00〜15:10", "", "休憩", ""),
    ("15:10〜16:20", "第三部", "メディア・怪異・文化（仮題）", "原島 博 先生（東京大学名誉教授）"),
    ("16:20〜16:35", "", "閉会", ""),
    ("16:45〜", "", "懇親会（東京都内）", ""),
]
EVENT_TALKS = [
    ("第一部　アーカイブを作る理由と、残し続ける難しさ",
     "醍醐寺では、文化財の調査と目録づくりを積み重ね、その電子化にも取り組まれてきました。そのアーカイブを例に、なぜ作る必要があったのか、何がきっかけで制作が始まったのかを伺います。あわせて、システムの移行や予算の確保、古くなっていくアーカイブをどう保つかなど、長く残し続けるうえでの実情についてお話しいただきます。", []),
    ("第二部　人文知と情報知のはざまで",
     "人文学の資料をデータとして扱うとき、人文学の問いと情報学の方法はどこで噛み合い、どこですれ違うのでしょうか。国際日本文化研究センターで、情報学の方法を用いて人文学の資料に向き合ってこられたお立場から、データが新しい見方につながる手応えと限界、そして文化資源を残すだけでなく使われ続けるものにするために何が要るのかを伺います。", []),
    (f"成果報告会　{J['full']}",
     "日本財団HUMAIプログラム Giant Step の採択研究から、妖怪伝承の分析、妖怪生成装置の制作、音や触覚を使った展示について報告します。",
     ["伝承の記述を計算機で解析し、妖怪が語られてきた場所や暮らしの傾向を調べる研究",
      "現代の人が抱える不可解な経験に、名前と姿を与える「妖怪生成装置」の制作と展示",
      "空間音響や触覚の技術を用いて、伝承に語られた怪異を体験できる形にする表現"]),
    ("第三部　メディア・怪異・文化",
     "メディアが移り変わるなかで、怪異や妖怪をはじめとする文化はどのように表現され、受け継がれてきたのか。デジタルアーカイブは、これからの文化と表現にどのような役割を果たしうるのかを伺います。", []),
]
EVENT_SPEAKERS = [
    ("姜 錫正", "醍醐寺霊宝館", "第一部", "第一部をご担当いただきます。醍醐寺の文化財とそのデジタル化の現場に携わっておられるお立場から、お話しいただきます。", ""),
    ("山田 奨治", "国際日本文化研究センター", "第二部", "第二部をご担当いただきます。国際日本文化研究センターで、情報学と人文学のあいだを行き来する研究に取り組んでこられ、「怪異・妖怪伝承データベース」の制作にも携わってこられました。", ""),
    ("原島 博", "東京大学名誉教授", "第三部", '情報理論や信号処理を基礎に、人と人とのコミュニケーションを支える技術を研究してきました。顔の表情や印象を探る「顔学」を提唱し、1995年に日本顔学会を設立しました。東京大学では文理を横断する大学院情報学環の創設に携わり、2011年6月からは毎月「原島塾（HC塾）」で講演を<span class="ev-phrase">続けています。</span>', "assets/hiroshi-harashima.png"),
]
EVENT_MEMBERS = [
    ("清水 紘輔（代表）", ["筑波大学 情報学群 情報メディア創成学類"], ["バーチャルリアリティ", "数理モデリング"]),
    ("池辺 莉々", ["日本女子大学 文学部 歴史文化学科"], ["文献史料学", "デジタルアーカイブ"]),
    ("干川 未来", ["筑波大学大学院 知能機能システム学位プログラム"], ["ロボティクス"]),
    ("一倉 弘毅", ["筑波大学大学院 知能機能システム学位プログラム", "鹿児島県日置市 地域おこし協力隊"], ["三次元空間技術"]),
]


def page_event():
    """Japanese-only symposium page at /event. Kept out of the navigation and out of search engines while it is a draft."""
    rows = "".join(
        (f'<tr><td class="t">{tm}</td><td><span class="part">{part}</span><span class="ti">{ti}</span><span class="who">{who}</span></td></tr>' if part
         else f'<tr class="brk"><td class="t">{tm}</td><td>{ti}</td></tr>')
        for tm, part, ti, who in EVENT_PROGRAM)
    talks = "".join(
        f'<h3>{h}</h3><p>{p}</p>' + (f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>' if items else "")
        for h, p, items in EVENT_TALKS)
    profiles = []
    for index, (name, affiliation, part, bio, photo) in enumerate(EVENT_SPEAKERS, 1):
        portrait = f'<img class="ev-portrait" src="{photo}" alt="" width="689" height="957" loading="lazy">' if photo else ""
        profiles.append(f'<article class="ev-person" id="speaker-{index}">{portrait}<header><span class="ev-slot">{part}</span>'
                        f'<h3>{name} <small>先生</small></h3><p class="aff">{affiliation}</p></header>'
                        f'<p class="ev-bio">{bio}</p></article>')
    speakers = "".join(profiles)
    members = "".join(
        f'<tr><td>{name}</td><td>{"<br>".join(affiliations)}</td><td>{"<br>".join(fields)}</td></tr>'
        for name, affiliations, fields in EVENT_MEMBERS)
    cta = f'<a class="ev-btn" href="{EVENT_FORM}" target="_blank" rel="noopener">参加を申し込む<span aria-hidden="true">→</span></a>'

    def sec(en, ja, inner):
        return f'<section class="ev-sec"><h2><span lang="en">{en}</span>{ja}</h2><div class="ev-body">{inner}</div></section>'

    s0 = sec("About", "開催にあたって", '''
      <p>文化財や伝承の資料がデジタルアーカイブとして公開され、人文学の資料を情報学の方法で読み解き、新しい表現につなげる取り組みが広がっています。</p>
      <p>その中で私たちは、人文社会領域とAIの融合を推進する日本財団HUMAIプログラムの支援を受け、妖怪・怪異の伝承を題材に研究と制作を進めてきました。国際日本文化研究センターが公開する「怪異・妖怪伝承データベース」を計算機で解析し、その結果をもとに、装置や体験型の作品として伝承を現代に結び直す試みです。</p>
      <p>こうした活動は、先人が作り、残し、公開してきたデジタルアーカイブがあって初めて成り立ちます。一方で、アーカイブをなぜ作り、どのように残してきたのかという経験は、使う側からはなかなか見えません。また、データを計算で扱うほど、計算で見えるものと人文学が問うてきたものとのあいだに、すれ違いを感じることもあります。</p>
      <p>本シンポジウムでは、文化財のアーカイブの現場に携わる方、伝承のデータベースを作る側に立ってこられた方、メディアと文化の関係を長く見つめてこられた方の三名をお招きし、アーカイブのこれまでとこれからの活用を考えます。あわせて、研究グループの成果報告会を行います。</p>''')
    s1 = sec("Program", "プログラム", f'''
      <div class="ev-scroll"><table class="ev-table ev-program"><tbody>{rows}</tbody></table></div>
      <p class="note">講演題目は仮題です。決まりしだい更新します。</p>
      {talks}''')
    s2 = sec("Speakers", "登壇者", f'<div class="ev-speakers">{speakers}</div>')
    research_title = J["hero_sub"].replace("<br>", "<wbr>").replace("共有・", "<wbr>共有・")
    s3 = sec("Organizers", "主催・後援", f'''
      <p>主催：{EVENT_ORGANIZER}</p>
      <p class="ev-research-title">「{research_title}」</p>
      <p>後援：日本財団HUMAIプログラム</p>
      <div class="ev-scroll ev-gap"><table class="ev-table ev-members"><thead><tr><th>氏名</th><th>所属</th><th>普段活動している領域</th></tr></thead><tbody>{members}</tbody></table></div>
      <p class="note">研究と制作の成果：<a class="u" href="index.html">Project BAKEBAKE</a></p>''')
    s4 = sec("Audience", "こんな方におすすめです", '''
      <ul>
        <li>文化財・資料のデジタルアーカイブを運用している、または構築を考えている寺社、博物館、図書館、自治体の方</li>
        <li>人文学、民俗学、情報学、メディア研究、ヒューマン・コンピュータ・インタラクションの研究者と学生</li>
        <li>妖怪・怪異などの伝承を題材に、創作や展示を行っている方</li>
      </ul>''')
    s5 = sec("Access", "会場・アクセス", '''
      <p>筑波大学 東京キャンパス文京校舎<br>〒112-0012 東京都文京区大塚3-29-1<br>講義室は確定次第お知らせします。</p>
      <ul>
        <li>東京メトロ丸ノ内線「茗荷谷（みょうがだに）」駅 出口1から徒歩3分程度</li>
        <li>東京メトロ有楽町線「護国寺」駅、丸ノ内線「新大塚」駅からもお越しいただけます</li>
      </ul>
      <p class="note">公共交通機関をご利用ください。懇親会は東京都内の別会場で行います。詳細はお申し込みの方にご案内します。</p>
      <figure class="ev-map"><iframe src="https://maps.google.com/maps?q=%E7%AD%91%E6%B3%A2%E5%A4%A7%E5%AD%A6%20%E6%9D%B1%E4%BA%AC%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%91%E3%82%B9%E6%96%87%E4%BA%AC%E6%A0%A1%E8%88%8E&z=16&hl=ja&output=embed" title="筑波大学 東京キャンパス文京校舎の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe><figcaption><a class="u" href="https://www.google.com/maps/search/?api=1&amp;query=%E7%AD%91%E6%B3%A2%E5%A4%A7%E5%AD%A6%20%E6%9D%B1%E4%BA%AC%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%91%E3%82%B9%E6%96%87%E4%BA%AC%E6%A0%A1%E8%88%8E" target="_blank" rel="noopener">Google マップで開く</a></figcaption></figure>''')
    s6 = sec("Registration", "参加申込", f'''
      <ul>
        <li>参加費：無料</li>
        <li>会場定員：50名程度（定員に達しだい締め切ります）</li>
        <li>オンライン配信予定</li>
        <li>申込方法：<a class="u" href="{EVENT_FORM}" target="_blank" rel="noopener">申込フォーム</a>からお申し込みください</li>
        <li>懇親会（16:45〜、東京都内）へのご参加も、申込フォームで伺います。懇親会は別途会費（2,000〜3,000円）がかかります</li>
      </ul>
      <h3>記録について</h3>
      <p>当日は、記録と開催報告のために写真撮影を行います。講演の録音・録画や資料の公開は、登壇者のご了承を得た範囲でのみ行います。</p>''')
    s7 = sec("Contact", "お問い合わせ", f'''
      <p>{EVENT_ORGANIZER}<br>清水 紘輔（筑波大学）<br>E-mail：<a class="u" href="mailto:shimizu@ai.iit.tsukuba.ac.jp">shimizu@ai.iit.tsukuba.ac.jp</a></p>''')
    body = f"""
<canvas class="ev-air" aria-hidden="true"></canvas>
<section class="page ev">
  <div class="wrap">
    <div class="ev-hero">
      <div class="ev-head">
        <div class="tags"><span class="lab">Symposium</span></div>
        <h1>文化的<wbr>デジタルアーカイブ<wbr>活用シンポジウム</h1>
        <p class="ev-en" lang="en">Symposium on the Use of Cultural Digital Archives</p>
        <p class="ev-tag">アーカイブを作り、残し、使う <span>― これまでとこれから</span></p>
      </div>
      <p class="ev-date"><time datetime="2027-03-13"><span class="y">2027</span><span class="d">3.13</span><span class="w">SAT</span></time><span class="tm">10:00 – 16:35</span></p>
    </div>
    <dl class="ev-facts">
      <div><dt>会場</dt><dd>筑波大学 東京キャンパス文京校舎（茗荷谷）</dd></div>
      <div><dt>受付・懇親会</dt><dd>受付 9:30〜<br>懇親会 16:45〜（東京都内）</dd></div>
      <div><dt>参加</dt><dd>会場参加：無料・事前申込制（50名程度）<br>オンライン配信予定</dd></div>
      <div><dt>主催・後援</dt><dd>主催：日本財団HUMAIプログラム Giant Step（GS03）研究グループ<br>後援：日本財団HUMAIプログラム</dd></div>
    </dl>
    <p class="ev-cta">{cta}</p>

    {s0}

    {s1}

    {s2}

    {s3}

    {s4}

    {s5}

    {s6}

    {s7}

    <div class="ev-end">
      <p><time datetime="2027-03-13">2027年3月13日（土）</time>10:00〜16:35<br><span class="dim">筑波大学 東京キャンパス文京校舎（茗荷谷）・参加無料</span></p>
      {cta}
    </div>
  </div>
</section>
<script src="assets/event-air.js" defer></script>
"""
    return shell("ja", "event.html", body, "", title="文化的デジタルアーカイブ活用シンポジウム",
                 description="2027年3月13日（土）、筑波大学 東京キャンパス文京校舎にて。アーカイブを作り、残し、使う ― これまでとこれから。参加無料・事前申込制。",
                 langs=False, head='\n<meta name="robots" content="noindex">')


BUILDERS = dict(index=page_index, about=page_about, team=page_team, works=page_works,
                activities=page_activities, publications=page_publications, articles=page_articles, contact=page_contact)

if __name__ == "__main__":
    n = 0
    for lang in ("ja", "en"):
        out = ROOT if lang == "ja" else ROOT / "en"
        (out / "works").mkdir(parents=True, exist_ok=True)
        (out / "activities").mkdir(parents=True, exist_ok=True)
        for p, fn in BUILDERS.items():
            (out / f"{p}.html").write_text(fn(lang), encoding="utf-8"); n += 1
        for i, slug in enumerate(WORK_SLUGS):
            (out / "works" / f"{slug}.html").write_text(page_work_detail(lang, i), encoding="utf-8"); n += 1
        for i, slug in enumerate(ACT_SLUGS):
            (out / "activities" / f"{slug}.html").write_text(page_act_detail(lang, i), encoding="utf-8"); n += 1
    (ROOT / "event.html").write_text(page_event(), encoding="utf-8"); n += 1
    print("built", n, "pages")
