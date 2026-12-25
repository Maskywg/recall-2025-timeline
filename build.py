# 產生 index.html 與 og.png；事件資料集中在 EVENTS，每筆都必須附來源
import html, os
from PIL import Image, ImageDraw, ImageFont

CNA="中央社"
# (日期, 類別, 標題, 事實, 佐證限度, [(媒體, 發布日, 標題, 網址)])
EVENTS=[
("2024/2/1","mile","新任立委就職",
 "第 11 屆立法委員任期開始，當天報到並選出院長韓國瑜、副院長江啟臣。",
 "依《公職人員選舉罷免法》，就職未滿一年不得罷免，因此這一屆立委最早自 2025 年 2 月起才能正式提出罷免。",
 [(CNA,"2024/2/1","韓國瑜第二輪投票獲54票 當選立法院長","https://www.cna.com.tw/news/aipl/202402015004.aspx")]),
("2024/5/28","mile","國會職權修法三讀",
 "立法院下午三讀通過《立法院職權行使法》部分條文，晚間三讀通過《刑法》部分條文（藐視國會罪）。場外民團以「青鳥行動」號召抗議。",
 "本頁只標示三讀日期，未整理其後的覆議與憲法法庭程序。",
 [(CNA,"2024/5/28","立院職權修正案藍白人數優勢下三讀 場外青鳥行動多次集結抗議","https://www.cna.com.tw/news/aipl/202405280432.aspx")]),
("2024/5/28","voice","街頭的貼紙票選",
 "立法院審查國會職權修法當天，院外的青鳥行動現場擺出立委看板，讓民眾以貼紙票選「最想罷免的國民黨立委」與「最想開除黨籍的民眾黨立委」。",
 "這是意向票選，不是具法律效力的連署。報導未提供票數統計。",
 [("知新聞","2024/5/28","逾5千青鳥集結立院外抗議","https://www.knews.com.tw/news/A0C2E7845C37B8DE33B7A2205D3490CB")]),
("2024/5 起","action","台中三團體展開行動",
 "台中市 3 個公民團體展開罷免黃健豪、羅廷瑋、廖偉翔的行動，分別命名為「斷健」、「敲羅」、「廢翔」；報導稱之為連署行動，並指修法三讀後參與者增加。",
 "報導是 2025 年 1 月事後回述（原文寫「去年5月起」），沒有寫出開始收連署書的日期。",
 [(CNA,"2025/1/5","各地上演罷免潮 約10餘名立委遭發起連署罷免","https://www.cna.com.tw/news/aipl/202501050110.aspx")]),
("2024/5/30","post","花蓮：提議書開始郵寄收件",
 "Threads 帳號「八炯」下午 3 時許發文，提供罷免立委傅崐萁的第一階段提議書檔案，請填寫者平信寄到花蓮國安郵局信箱。",
 "社群貼文，未經媒體查證；貼文可能事後編輯。看得出當天已開放寄件，看不出實際收到幾份，也不能證明是全台第一次收件。",
 [("Threads・八炯","2024/5/30","第一階段罷免提議書與收件信箱","https://www.threads.com/@musiclin_1107/post/C7lXFowPwmA")]),
("2024/6/7","post","第一批紙本寄出的自述",
 "一個個人帳號表示已把簽好的書件寄往花蓮收件信箱，並提供空白表格讓民眾索取。",
 "社群貼文，未經媒體查證。內文寫寄出日期為 6/7，頁面顯示的發文日為 6/6，兩者不一致。",
 [("Threads 個人帳號","2024/6/6","罷免同意書已寄出","https://www.threads.com/@muron__102/post/C75zselvGSx")]),
("2024/6/15","post","台中：斷健行動招募志工",
 "罷免黃健豪的團體在社群公布官網與各平台，招募志工。",
 "社群貼文。內容是組織與招募，沒有寫開始收件。",
 [("Threads 罷團帳號","2024/6/15","北北屯人站出來，斷健行動","https://www.threads.com/@recallvote.beibeitun/post/C8RGfd0P9Qs")]),
("2024/6/17","sign","新竹書店：第一個公布的收件站",
 "報導指出，罷免高虹安的行動日前公布第 1 個實體連署站（新竹市一家小書店），該店於 6 月 16 日宣布結束合作。",
 "日期是報導日；收件站何時開始收件，報導沒有寫。「第 1 個」指該行動自己的站點。此案罷免的是市長。",
 [(CNA,"2024/6/17","罷免高虹安連署站筆耕小書店疑遭惡意評論 結束合作取消收件","https://www.cna.com.tw/news/aipl/202406170021.aspx")]),
("2024/7/9","sign","新竹：罷免市長的提議書開始累積",
 "罷免新竹市長高虹安的行動公布，已收集 377 份第一階段提議連署書（門檻 3,547 份）。同年 12 月 18 日累計為 1,867 份。",
 "是累計數字的公布日，報導沒有寫首次收件日。此案罷免的是市長，不是立委。",
 [(CNA,"2024/7/9","罷免高虹安已377份連署書 竹市府：施政穩定推進","https://www.cna.com.tw/news/aloc/202407090252.aspx"),
  (CNA,"2024/12/18","罷免高虹安行動持續 第一階段連署已1867份","https://www.cna.com.tw/news/aipl/202412180032.aspx")]),
("2024/7/24","sign","新竹街頭：現場收件的紀錄",
 "新竹市一場公民開講活動上，罷免市長高虹安與罷免立委鄭正鈐的志工到場收件。兩案志工分別表示已收到超過 1,000 份與 800 份第一階段連署書。",
 "本頁查到較早的罷免立委現場收件紀錄。份數是志工所述的累計數，並非當晚全部收到。",
 [(CNA,"2024/7/24","新竹台派大辦桌 罷免高虹安行動志工：連署逾千份","https://www.cna.com.tw/news/aloc/202407240388.aspx")]),
("2024/10/4","post","台北中山、松山：開始郵寄收件",
 "罷免王鴻薇的團隊宣布開始收第一階段提議書，請民眾寄到郵政信箱。10 月 7 日另說明實體連署站仍在籌備。",
 "罷團自己的社群公告，未經媒體查證。10/4 公告顯示於所連串文下方。",
 [("Threads 罷團帳號","2024/10/4","開始收第一階段提議書（串文）","https://www.threads.com/@wanghongwei2025gg/post/DCY3KkTTP89"),
  ("Threads 罷團帳號","2024/10/7","連署書存放與保護說明","https://www.threads.com/@wanghongwei2025gg/post/DA0YJ8cTO-w")]),
("2024/12/22","sign","台北捷運口：罷免立委的現場連署",
 "罷免徐巧芯與李彥秀的兩個團體，在捷運後山埤站外聯合收第一階段提議連署書。主辦單位統計，兩邊連署人數各超過百人。",
 "連署人數為主辦單位統計。",
 [(CNA,"2024/12/22","街頭連署罷免藍委徐巧芯、李彥秀 民眾不畏寒冬響應","https://www.cna.com.tw/news/aloc/202412220105.aspx")]),
("2024/12/23","sign","桃園現場收下連署書",
 "台灣公民陣線與台灣經濟民主連合在桃園舉辦究責會，現場發起罷免 6 名桃園市國民黨立委的連署。主辦單位表示，晚上 8 時許已收到逾 1,250 份。",
 "份數為主辦單位說法。",
 [(CNA,"2024/12/23","財劃法等3法修正通過 青鳥究責行動首站桃園出發","https://www.cna.com.tw/news/aipl/202412230350.aspx"),
  ("Newtalk","2024/12/24","青鳥究責濫權立委行動首站桃園發起罷免連署","https://newtalk.tw/news/view/2024-12-24/950100")]),
("2024/12/28","sign","板橋罷團宣布提議書達標",
 "罷免葉元之的團體公布：第一階段提議書已在前一週達標，收件數 2,382 份，並持續收件。",
 "可推知收件早於這一週，但報導沒有寫開始日。",
 [(CNA,"2024/12/28","罷團公布提議書達標 葉元之：台灣還要亂多久","https://www.cna.com.tw/news/aipl/202412280201.aspx")]),
("2025/1/4","party","柯建銘公開提出「雙罷」",
 "民進黨立院黨團總召柯建銘召開記者會，主張改選立法院正副院長，並罷免 41 席國民黨區域立委。民進黨中央當天表示，各地罷免是公民自主行動，黨內未就罷免具體討論。",
 "黨團總召的主張與黨中央的表態並列呈現；兩者不能互相代替。",
 [(CNA,"2025/1/4","柯建銘拋「雙罷」 黨中央人士：民進黨未具體討論","https://www.cna.com.tw/news/aipl/202501040166.aspx")]),
("2025/1/22","action","曹興誠成立志工聯盟",
 "曹興誠成立反共護台志工聯盟，招募志工、提供物資，協助各地罷免國民黨立委。同篇報導也記載，國民黨青年團對 4 名民進黨立委發起罷免。",
 "志工聯盟的工作目標由主辦方宣示；民進黨立委部分，報導沒有寫起始日期。",
 [(CNA,"2025/1/22","本土社團成立反共護台志工聯盟 聲援大罷免行動","https://www.cna.com.tw/news/aipl/202501220087.aspx"),
  ("Taipei Times","2025/1/25","Recall drives against KMT, DPP begin across nation","https://www.taipeitimes.com/News/taiwan/archives/2025/01/25/2003830817")]),
("2025/2/3","law","第一批提議書送進中選會",
 "立委就職滿一年後的首個上班日，罷免團體送出第一階段提議書，對象為 18 名國民黨立委與新竹市長高虹安，共 19 案；民團統計合計超過 10 萬份。同日報導指出，針對吳思瑤、吳沛憶的罷免提議也達第一階段門檻。",
 "這是法定程序的送件日，不是開始收連署書的日子。",
 [("公視新聞網","2025/2/3","立委罷免團體今送連署書 鎖定傅崐萁等18藍委以及高虹安","https://news.pts.org.tw/article/735945"),
  ("TVBS新聞網","2025/2/3","開工就罷免！曹興誠率18民團赴中選會送件","https://news.tvbs.com.tw/politics/2767559")]),
("2025/2/16","party","柯建銘自述：發起前與總統商談",
 "柯建銘受訪表示，喊出大罷免之前已與總統賴清德、行政院長卓榮泰三人商談。國民黨主席朱立倫隨即回應，認為此說顯示先前的說法是在演戲。",
 "會談內容為當事人單方說法。報導沒有寫會面日期與地點，也不能據此認定總統授意或主導。",
 [("風傳媒","2025/2/17","自爆賴清德早就授意大罷免！柯建銘曝總統「出場有橋段」","https://www.storm.mg/article/5325199"),
  ("壹蘋新聞網","2025/2/17","爆賴清德將親推大罷免 柯建銘：大咖出場一定在壓軸","https://news.nextapple.com/politics/20250217/E14D28CBA7B4B08BC9ED50120FEA45A6")]),
("2025/7/26","vote","第一波投票：25 案全數否決",
 "24 名國民黨立委與停職中的新竹市長高虹安罷免案全部未通過。其中 7 案同意票超過選舉人四分之一，但不同意票更多。",
 "屬後續結果，供對照。",
 [(CNA,"2025/7/26","大罷免失敗 賴總統盼朝野團結、藍白籲為惡罷道歉","https://www.cna.com.tw/news/aipl/202507260239.aspx")]),
("2025/8/23","vote","第二波投票：7 案全數否決",
 "7 名國民黨立委罷免案同意票皆未達四分之一門檻。兩波合計 32 案，全部未通過。",
 "屬後續結果，供對照。",
 [(CNA,"2025/8/23","7藍委罷免案全否決 投票率近5成同意票皆未達門檻","https://www.cna.com.tw/news/aipl/202508230184.aspx")]),
("2025/12/22","party","事後說法：每週開會報告",
 "柯建銘在廣播專訪表示，大罷免期間每週三向賴清德開會報告，自己不可能獨斷。民進黨發言人吳崢回應，府院黨每週三有例行溝通會議，但柯所談細節與實情有些落差。",
 "事後回述與黨方回應並列。兩邊對細節說法不一，報導沒有寫會議地點。",
 [("風傳媒","2025/12/21","還原發動大罷免始末！柯建銘鬆口「每周跟賴清德開會」","https://www.storm.mg/article/11089560"),
  (CNA,"2025/12/22","柯建銘指大罷免非他獨斷 綠：執政黨已承擔盼向前看","https://www.cna.com.tw/news/aipl/202512220086.aspx")]),
]
KIND={"voice":("意向表達","#8a6d3b"),"action":("組織行動","#5b6c8f"),"sign":("連署收件","#2f7a5f"),
      "party":("政治表態","#8b4a6b"),"post":("社群貼文","#a05a2c"),"mile":("重要日期","#a3352b"),"law":("法定程序","#44546a"),"vote":("投票結果","#777065")}
TITLE="第一個簽名之前｜2025大罷免連署起點時間線"
DESC="大罷免的連署從何時開始？逐項附上新聞來源，也標明每筆資料能證明到哪裡。"
URL="https://maskywg.github.io/recall-2025-timeline/"
e=html.escape
items=""
for d,k,t,fact,limit,src in EVENTS:
    assert src, t
    links="".join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(h)}</a><span>{e(m)}・{p}</span></li>' for m,p,h,u in src)
    name,color=KIND[k]
    items+=f'''<li class="ev {k}" style="--c:{color}"><div class="meta"><time>{d}</time><b>{name}</b></div><h2>{e(t)}</h2><p>{e(fact)}</p><p class="limit"><strong>{"說明" if k=="mile" else "佐證限度"}</strong>{e(limit)}</p><ul class="src">{links}</ul></li>\n'''
page=f'''<!DOCTYPE html>
<html lang="zh-Hant-TW"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title><meta name="description" content="{DESC}">
<meta property="og:type" content="article"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="zh_TW">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{URL}og.png">
<style>
:root{{--bg:#faf7f1;--ink:#26241f;--sub:#6b665c;--line:#e2dbcd;--card:#fff}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.85 -apple-system,"PingFang TC","Noto Sans TC",sans-serif}}
main{{max-width:760px;margin:auto;padding:48px 20px 64px}}
h1{{font:700 clamp(32px,7vw,52px)/1.3 "Songti TC","Noto Serif TC",serif;margin:0 0 8px}}
.lead{{color:var(--sub);margin:0 0 28px}}
.answer,.foot{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:20px 24px}}
.answer h2,.foot h2{{margin:0 0 6px;font-size:19px}}.answer p{{margin:6px 0}}
ol{{list-style:none;margin:40px 0;padding:0 0 0 22px;border-left:2px solid var(--line)}}
.ev{{position:relative;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 22px;margin-bottom:22px}}
.ev::before{{content:"";position:absolute;left:-30px;top:26px;width:14px;height:14px;border-radius:50%;background:var(--c)}}
.ev.mile{{border:2px solid var(--c);background:#fdf1ee}}
.meta{{display:flex;gap:10px;align-items:center}}time{{font-weight:700;color:var(--c)}}
.meta b{{font-size:13px;font-weight:600;color:#fff;background:var(--c);border-radius:99px;padding:0 10px}}
.ev h2{{font-size:21px;margin:6px 0}}.ev p{{margin:6px 0}}
.limit{{font-size:15px;color:var(--sub);background:var(--bg);border-radius:8px;padding:8px 12px}}.limit strong{{margin-right:8px;color:var(--ink)}}
.src{{list-style:none;padding:8px 0 0;margin:10px 0 0;border-top:1px dashed var(--line);font-size:15px}}.src li{{margin:4px 0}}.src span{{display:block;color:var(--sub);font-size:13px}}
a{{color:#1f5f8b;overflow-wrap:anywhere}}.foot{{margin-top:18px}}.foot ul{{margin:0;padding-left:20px}}
</style></head><body><main>
<h1>第一個簽名之前</h1>
<p class="lead">2025 大罷免的連署，是從什麼時候開始的？</p>
<section class="answer"><h2>先說答案</h2>
<p>目前查不到一個公認的「連署起跑日」，各地團體各自起跑。</p>
<p>就本頁查到的資料：<strong>2024 年 5 月 30 日</strong>已有社群貼文公布花蓮罷免<strong>立委</strong>傅崐萁的提議書收件信箱（未經媒體查證）。</p>
<p>有新聞報導的部分：2024 年 6 月中新竹已有實體收件站（罷免市長高虹安），7 月 24 日已有罷免立委的現場收件（鄭正鈐案）。首次收件日期都未見記載。</p>
<p>台中另有團體自 2024 年 5 月起行動，但何時開始收件未見記載。</p>
<p>第一階段收的是「提議書」，新聞常泛稱連署書。本頁以罷免國民黨立委與高虹安案為主。</p></section>
<ol>
{items}</ol>
<section class="foot"><h2>這些資料不能證明什麼</h2><ul>
<li>不能證明民進黨中央在 2024 年 5 月就已完整策劃大罷免。</li>
<li>不能證明賴清德在總統府與柯建銘商談大罷免策略，也不能證明總統授意。</li>
<li>不能證明上述日期就是全台第一份提議書；更早的收件可能沒有被報導。</li>
<li>本頁未完整整理針對民進黨立委的罷免行動起點。</li></ul></section>
<section class="foot"><h2>整理方式</h2><p>依公開新聞報導與社群公開貼文改寫整理，標為「社群貼文」者未經媒體查證。社群部分僅搜尋少量關鍵字。查閱日期 2026 年 12 月 25 日。若有更早的收件紀錄，歡迎附原始來源指正。</p></section>
</main></body></html>'''
open("index.html","w",encoding="utf-8").write(page)

img=Image.new("RGB",(1200,630),"#faf7f1"); d=ImageDraw.Draw(img)
F="/System/Library/Fonts/Supplemental/Songti.ttc"
f=lambda s,i=1: ImageFont.truetype(F,s,index=i)
d.text((90,130),"第一個簽名之前",font=f(108),fill="#26241f")
d.text((94,290),"2025 大罷免的連署，從何時開始？",font=f(46,6),fill="#6b665c")
d.line((100,450,1100,450),fill="#cfc6b3",width=4)
for x,label,c in ((100,"2024/5/30","#a05a2c"),(560,"2024/7/24","#2f7a5f"),(960,"2025/2/3","#44546a")):
    d.ellipse((x,438,x+24,462),fill=c); d.text((x-4,485),label,font=f(34),fill=c)
img.save("og.png")
