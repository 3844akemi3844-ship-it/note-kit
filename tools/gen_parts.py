import html, os

ROOT = '/home/user/note-kit/'
LINE = 'https://lin.ee/52UReQL'

PARTS = {
 'waki': dict(
  file='lp-waki.html', name='脇', title='脇',
  tag='夏のノースリーブは、冬から。',
  fv=['次の夏に着たい服。', '準備は、冬の今から。'],
  lead='腕を上げる、髪を結ぶ、ヨガやピラティスで伸びをする。\u3000ふとした動作の中で、自分の脇が気になる方へ。',
  scenes=[('ノースリーブを選ぶ前に','夏の服を出す前に、<br>今のうちに整えておきたい'),
          ('腕を上げた瞬間','ヨガやピラティスで<br>両手を上げるとき、ふと気になる'),
          ('自己処理のあと','処理を続けてきた肌を<br>いたわる時間をつくりたい')],
  wish=['冬のうちに、少しずつ準備を始めたい','夏の服を、気持ちよく選びたい','肌をいたわりながら、ていねいに整えたい'],
  season=True,
  closing='次の夏のために、<br>冬のうちから話してみませんか。',
  faq=[('いつから始めるのがよいですか？','夏の服を着る季節から逆算して、冬〜春先に始める方が多いです。お肌の状態やご希望の時期を伺って、ご相談します。'),
       ('自己処理をしていても受けられますか？','状態を確認してからご案内します。直前の処理や、肌に傷・炎症がある場合は、日程や内容を相談します。'),
       ('痛みや刺激はありますか？','刺激や皮むけが生じることがあります。個人差があるため、ご不安な点は事前にLINEでご相談ください。')]),
 'hiji': dict(
  file='lp-hiji.html', name='肘', title='肘',
  tag='後ろ姿にも、ひと手間を。',
  fv=['自分では見えない場所に、', '後ろ姿のひと手間を。'],
  lead='頬杖、抱っこ、家事、デスクワーク。\u3000毎日がんばってくれている肘を、いたわりたい方へ。',
  scenes=[('半袖を着る季節の前に','腕まわりの印象も、<br>気持ちよく整えておきたい'),
          ('後ろ姿をふと思うとき','自分では見えにくい場所に、<br>ひと手間かけたい'),
          ('毎日の暮らしの中で','抱っこも家事も、<br>がんばった肘をいたわりたい')],
  wish=['保湿だけでは物足りなさを感じている','半袖の季節に向けて、ていねいに整えたい','自分では見えにくい場所もいたわりたい'],
  season=False,
  closing='がんばってくれている肘のこと、<br>ここで話してみませんか。',
  faq=[('脇と肘を一緒に相談できますか？','ご相談いただけます。料金や所要時間は確定次第ご案内します。まずは気になる部位をLINEでお知らせください。'),
       ('強い乾燥やひび割れがあっても受けられますか？','強い乾燥、ひび割れ、炎症がある場合は、先に皮膚科でのご相談をおすすめすることがあります。'),
       ('痛みや刺激はありますか？','刺激や皮むけが生じることがあります。個人差があるため、ご不安な点は事前にLINEでご相談ください。')]),
 'hiza': dict(
  file='lp-hiza.html', name='膝', title='膝',
  tag='膝までが、スカートの装い。',
  fv=['スカートを選ぶ日、', '膝にもひと手間を。'],
  lead='スカートも、ストッキングも、気持ちよく楽しみたい。\u3000毎日の暮らしの中で、膝をいたわりたい方へ。',
  scenes=[('スカートを選ぶ日に','装いの最後まで、<br>気持ちよく楽しみたい'),
          ('毎日ひざまずく暮らし','家事や床の掃除をがんばる膝を<br>いたわりたい'),
          ('正座のあとに','和室や正座の習慣がある方へ。<br>やさしく整える時間を')],
  wish=['スカートの装いを、気持ちよく楽しみたい','毎日がんばる膝を、ていねいにいたわりたい','暮らしの中で、無理なく続けたい'],
  season=False,
  closing='膝のことも、<br>ここで話してみませんか。',
  faq=[('正座や家事が原因ですか？','原因は人によって異なり、こちらから断定はできません。日々の習慣に寄り添いながら、ケアの方法をご案内します。'),
       ('いつから始めるのがよいですか？','スカートの装いが増える春〜初夏に向けて、少し前から始める方が多いです。ご希望を伺ってご相談します。'),
       ('痛みや刺激はありますか？','刺激や皮むけが生じることがあります。個人差があるため、ご不安な点は事前にLINEでご相談ください。')]),
}

HEAD = '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/lip-monitor.css">
<link rel="stylesheet" href="assets/css/lp-parts.css">
</head>
<body>
<main class="page">
'''

FOOT = '''
<footer class="salon">
  <figure class="pic pic--wide pic--footer"><img src="assets/images/salon-corner.jpg" alt="A＋salonのサロンの様子"></figure>
  <p class="salon__name">A＋salon</p>
  <p>福岡県宗像市</p>
  <a class="salon__map" href="https://maps.app.goo.gl/CYYyJB72FU1fugJw5?g_st=ic" target="_blank" rel="noopener">Googleマップで場所を見る</a>
  <p>完全予約制</p>
  <p class="copy">© A＋salon</p>
</footer>

</main>
</body>
</html>
'''

def staff():
    return '''<section class="sec sec--rose" id="staff">
  <figure class="staff__photo">
    <img src="assets/images/goto-akemi.jpg" alt="A＋salon 後藤あけみ（ネイビーの制服姿で微笑む）">
  </figure>
  <div class="text">
    <p>はじめまして。<br>宗像市で自宅サロン『A＋salon』を営んでいる、後藤あけみです。</p>
    <p>私は長年、歯科衛生士として、<br>お一人おひとりのお話を伺いながら、<br>お口のケアに携わってきました。</p>
    <p>気になることを、気兼ねなく話していただける関係を大切にしています。<br>カウンセリングから施術、ご自宅でのお手入れのご案内まで、私が担当します。</p>
    <p class="quote">鏡を見る時間が、楽しみになるように。</p>
  </div>
  <p class="sign">A＋salon　後藤あけみ</p>
</section>'''

def build(key, p):
    t = f"{p['name']}のメラニンケア｜A＋salon（福岡県宗像市）"
    out = HEAD.format(title=t, desc=f"福岡県宗像市の自宅サロンA＋salonの、{p['name']}のメラニンケアのご案内です。料金・所要時間は確定次第ご案内します。")
    out += f'''
<header class="hero">
  <p class="hero__place">福岡県宗像市｜A＋salon</p>
  <h1 class="hero__title"><span class="hero__worry">{p['fv'][0]}</span><br><span class="hero__future">{p['fv'][1]}</span><span class="hero__prod">{p['name']}のメラニンケア</span></h1>
  <p class="pt__lead">{p['lead']}</p>
  <div class="pt__notice"><strong>ご案内準備中</strong>料金・所要時間・お申し込み方法は、確定次第ご案内します。<br>まずは、気になることをLINEでお聞かせください。</div>
  <a class="btn" href="{LINE}">LINEでまずは相談する</a>
</header>

<section class="sec">
  <h2 class="h2">こんなとき、<br>ふと思いませんか。</h2>
  <ul class="pt__scenes">
''' + ''.join(f'    <li class="pt__scene"><h3>{a}</h3><p>{b}</p></li>\n' for a,b in p['scenes']) + f'''  </ul>
  <div class="wish">
    <p class="wish__title">こんな希望、ありませんか？</p>
    <ul>
''' + ''.join(f'      <li>{w}</li>\n' for w in p['wish']) + '''    </ul>
  </div>
</section>

<section class="sec sec--rose">
  <h2 class="h2">A＋salonのケアは、<br>こんな方法です。</h2>
  <ul class="pt__notes">
    <li>針で色素を入れることはありません。</li>
    <li>レーザーや針は使いません。</li>
    <li>専用製品で、肌をやさしく整えます。</li>
    <li>サロンでのケアと、ご自宅でのお手入れを組み合わせます。</li>
  </ul>
  <p class="pt__small">当店のケアは、医療行為の代わりになるものではありません。</p>
</section>

<section class="sec">
  <h2 class="h2">メラニンに着目した、<br>やさしいケアです。</h2>
  <div class="text">
    <p>A＋salonのメラニンケアは、<br>メラニンに着目して、<br>肌の色みを整えるケアです。</p>
    <p>色を入れる施術ではありません。<br>針やレーザーも使いません。</p>
    <p>サロンでのケアと、<br>ご自宅でのお手入れを組み合わせて進めます。</p>
  </div>
</section>
'''
    if p['season']:
        out += '''
<section class="sec sec--rose">
  <h2 class="h2">季節から、<br>逆算してみませんか。</h2>
  <ul class="pt__season">
    <li><b>1月</b>スタート<span>3か月後は4月（春服のころ）</span></li>
    <li><b>2月</b>スタート<span>3か月後は5月（半袖のころ）</span></li>
    <li><b>3月</b>スタート<span>3か月後は6月（夏の前）</span></li>
  </ul>
  <p class="pt__small">お手入れ期間の目安です。仕上がりの時期をお約束するものではありません。</p>
</section>
'''
    out += '\n' + staff() + '''

<section class="sec">
  <h2 class="h2">ご相談から、<br>ご来店まで。</h2>
  <ol class="pt__flow">
    <li><b>1</b><span>LINEで、気になることをご相談</span></li>
    <li><b>2</b><span>ご都合に合わせて、日程を決める</span></li>
    <li><b>3</b><span>カウンセリング（状態とご希望を確認）</span></li>
    <li><b>4</b><span>ケアと、ご自宅でのお手入れのご案内</span></li>
    <li><b>5</b><span>経過チェック</span></li>
  </ol>
  <p class="pt__small">相談だけで終えていただいても大丈夫です。</p>
</section>

<section class="sec sec--rose">
  <h2 class="h2">ご確認ください。</h2>
  <ul class="pt__notes">
    <li>刺激や皮むけが生じることがあります。個人差があります。</li>
    <li>肌に傷、炎症、強い乾燥がある場合は、日程や内容をご相談します。</li>
    <li>妊娠中・授乳中の方は、事前にLINEでご相談ください。</li>
    <li>仕上がりや必要な回数には個人差があります。</li>
    <li>料金、所要時間、専用クリームの本数は、確定次第ご案内します。</li>
  </ul>
</section>

<section class="sec">
  <h2 class="h2">よくあるご質問</h2>
  <div class="faq">
''' + ''.join(f'    <details><summary>{q}</summary><p>{a}</p></details>\n' for q,a in p['faq']) + f'''  </div>
</section>

<section class="sec sec--rose closing">
  <figure class="pic pic--wide"><img src="assets/images/salon-flower.jpg" alt="サロンに飾られたお花"></figure>
  <h2 class="h2">{p['closing']}</h2>
  <div class="text">
    <p>まずは、気になっていることを<br>そのままお聞かせください。</p>
    <p>後藤あけみがご案内します。</p>
  </div>
  <a class="btn" href="{LINE}">LINEでまずは相談する</a>
  <p class="pt__small">相談だけで終えていただいても大丈夫です。</p>
</section>
''' + FOOT
    open(ROOT + p['file'], 'w', encoding='utf-8').write(out)

for k, p in PARTS.items():
    build(k, p)

# 親ページ
hub = HEAD.format(title='メラニンケア｜A＋salon（福岡県宗像市）', desc='福岡県宗像市の自宅サロンA＋salonの、メラニンケアのご案内です。気になる部位をお選びください。') + f'''
<header class="hero">
  <p class="hero__place">福岡県宗像市｜A＋salon</p>
  <h1 class="hero__title"><span class="hero__future">色を足す前に、<br>素の私を整える。</span><span class="hero__prod">メラニンケア</span></h1>
  <p class="pt__lead">色を入れるのではなく、メラニンに着目して、<br>本来の自然な色みを目指すケアです。<br>気になる部位を、お選びください。</p>
</header>

<section class="sec">
  <ul class="pt__cards">
    <li><a href="lip-monitor.html"><b>唇</b><span>12月モニター募集中</span><small>リップメラニンケア</small></a></li>
    <li><a href="lp-waki.html"><b>脇</b><span>夏のノースリーブは、冬から。</span><small>ご案内準備中</small></a></li>
    <li><a href="lp-hiji.html"><b>肘</b><span>後ろ姿にも、ひと手間を。</span><small>ご案内準備中</small></a></li>
    <li><a href="lp-hiza.html"><b>膝</b><span>膝までが、スカートの装い。</span><small>ご案内準備中</small></a></li>
  </ul>
  <p class="pt__small">ほかの部位についても、LINEでお気軽にご相談ください。</p>
  <a class="btn" href="{LINE}">LINEでまずは相談する</a>
</section>

''' + staff() + FOOT
open(ROOT + 'lp-melanin-care.html', 'w', encoding='utf-8').write(hub)

css = '''/* 部位別LP 共通 */
.pt__lead{ font-size:15px; line-height:1.9; margin:0 6px 16px; text-align:center; }
.pt__notice{ margin:0 auto 14px; max-width:340px; border:1.5px solid var(--gold); border-radius:14px; background:#fff; padding:12px 14px; font-size:13.5px; line-height:1.8; text-align:center; }
.pt__notice strong{ display:block; font-family:var(--serif); font-size:17px; color:var(--btn); margin-bottom:4px; }
.pt__scenes{ display:grid; gap:12px; margin:0 0 18px; }
.pt__scene{ background:var(--rose-beige); border-left:4px solid var(--pink); border-radius:12px; padding:14px 16px; }
.pt__scene h3{ font-family:var(--serif); font-size:16px; font-weight:600; color:var(--btn); margin:0 0 4px; }
.pt__scene p{ font-size:15px; line-height:1.8; margin:0; }
.pt__table{ width:100%; border-collapse:collapse; font-size:12.5px; line-height:1.6; background:#fff; margin:6px 0 10px; }
.pt__table th,.pt__table td{ border:1px solid var(--pink); padding:8px 6px; vertical-align:top; text-align:left; }
.pt__table th{ background:var(--rose-beige); color:var(--btn); font-weight:700; white-space:nowrap; }
.pt__small{ font-size:12px; line-height:1.7; color:#4d5968; margin:6px 4px 12px; text-align:center; }
.pt__season{ display:grid; gap:10px; margin:0 0 6px; }
.pt__season li{ background:#fff; border:1px solid var(--pink); border-radius:12px; padding:12px 14px; font-size:15px; line-height:1.6; }
.pt__season b{ font-family:var(--serif); font-size:22px; color:var(--btn); margin-right:4px; }
.pt__season span{ display:block; font-size:13.5px; color:#4d5968; }
.pt__flow{ display:grid; gap:10px; margin:0 0 8px; }
.pt__flow li{ display:flex; gap:12px; align-items:center; background:#fff; border:1px solid var(--pink); border-radius:12px; padding:10px 14px; font-size:15px; }
.pt__flow b{ flex:none; width:28px; height:28px; border-radius:50%; background:var(--btn); color:#fff; display:flex; align-items:center; justify-content:center; font-size:14px; }
.pt__notes{ background:#fff; border:1px solid var(--pink); border-radius:12px; padding:12px 16px 12px 30px; list-style:disc; font-size:14px; line-height:1.9; }
.pt__cards{ display:grid; gap:12px; margin:0 0 14px; }
.pt__cards a{ display:block; background:#fff; border:1.5px solid var(--pink); border-radius:16px; padding:16px 18px; box-shadow:0 6px 16px rgba(52,80,110,.08); }
.pt__cards b{ display:block; font-family:var(--serif); font-size:26px; color:var(--btn); line-height:1.3; }
.pt__cards span{ display:block; font-size:15px; margin-top:2px; }
.pt__cards small{ display:inline-block; margin-top:6px; font-size:12.5px; color:#fff; background:var(--btn); border-radius:999px; padding:1px 12px; }
.faq details{ background:#fff; border:1px solid var(--pink); border-radius:12px; padding:12px 14px; margin-bottom:8px; }
.faq summary{ font-weight:700; color:var(--btn); cursor:pointer; line-height:1.6; }
.faq p{ margin:8px 0 0; font-size:14.5px; line-height:1.8; }
'''
open(ROOT + 'assets/css/lp-parts.css', 'w', encoding='utf-8').write(css)
print('ok')
