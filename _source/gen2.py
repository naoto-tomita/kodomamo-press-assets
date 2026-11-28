import os
imgs={
'selfie_1_camera':('撮影','お子さまのスマホでカメラ撮影。端末内のAIが画像をチェックします。','kodomamo.com 機能01デモ'),
'selfie_2_detect':('検知：削除依頼画面','「問題のある画像が検知されました」と表示。「画像を削除する」を促し、誤検知の場合は「画像に問題はない（間違って検知）」を選べます。','kodomamo.com 機能01デモ'),
'selfie_3_deleted':('削除完了','「画像は削除されました。」と表示されます。','kodomamo.com 機能01デモ'),
'chat_1_child_chat':('お子さまのスマホ：チャット','LINEなどでのやりとり（ダミー画面）。','kodomamo.com 機能01デモ'),
'chat_2_child_flagged':('危険なやりとりをAIが検知','AIが危険な可能性のあるメッセージを検知（赤枠はデモ上の表現）。','kodomamo.com 機能01デモ'),
'chat_3_parent_notification':('保護者：プッシュ通知','「お子さまのLineで危険な可能性のあるチャットが見つかりました。タップして詳細を確認してください。」','kodomamo.com 機能01デモ'),
'chat_4_parent_sos_list':('保護者：危険なチャットSOS','保護者アプリの「危険なチャットSOS」画面。最近のチャットの中で危険チャットがあるものが赤く表示されます。','kodomamo.com 機能01デモ'),
'chat_5_parent_alert':('保護者：危険なチャットを確認','「危険なチャットを確認してください」。内容を確認し「解決済みにする」または「閉じる」を選べます。','kodomamo.com 機能01デモ'),
}
def card(k,step,who):
    t,d,s=imgs[k]
    return f'''<figure class="card"><div class="pair"><div><img loading="lazy" src="img/framed/{k}_framed.png" alt="{t}（フレームあり）"><a class="dl" href="img/framed/{k}_framed.png" download>⬇ フレームあり</a></div><div><img loading="lazy" src="img/frameless/{k}_frameless.png" alt="{t}（フレームなし）"><a class="dl" href="img/frameless/{k}_frameless.png" download>⬇ フレームなし</a></div></div><figcaption><span class="step">STEP {step}</span><span class="who {who[1]}">{who[0]}</span><b>{t}</b><p>{d}</p></figcaption></figure>'''
def missing(step,who,t,d):
    return f'''<figure class="card miss"><div class="ph">画像なし</div><figcaption><span class="step">STEP {step}</span><span class="who {who[1]}">{who[0]}</span><b>{t}</b><p>{d}</p></figcaption></figure>'''
kid=('子：コドマモ for Kids','kid'); par=('親：コドマモ（保護者アプリ）','par')
def store(fn,step,who,t,d,src):
    return f'''<figure class="card"><div class="one"><img loading="lazy" src="img/store/{fn}" alt="{t}"><a class="dl" href="img/store/{fn}" download>⬇ ダウンロード（ストア掲載画像）</a></div><figcaption><span class="step">STEP {step}</span><span class="who {who[1]}">{who[0]}</span><b>{t}</b><p>{d}</p><p class="src">{src}</p></figcaption></figure>'''
def textcard(step,who,t,d):
    return f'''<figure class="card note"><div class="ph">テキスト情報</div><figcaption><span class="step">STEP {step}</span><span class="who {who[1]}">{who[0]}</span><b>{t}</b><p>{d}</p></figcaption></figure>'''
selfie=card('selfie_1_camera',1,kid)+card('selfie_2_detect',2,kid)+card('selfie_3_deleted',3,kid)+store('store_selfie_child_screen_googleplay_kids.png',4,kid,'お子さま側：保護者に通知した旨の案内','「上記の画像が『問題のある画像』として、AIによって検知されたことを、保護者に通知しました（画像自体は保護者に送られていません）。」と表示されます。画像内のイラストは掲載用のものです。','出典：Google Play掲載画像（コドマモ Kids）')+textcard(5,par,'保護者のスマホに通知が届きます','App Store／Google Playの掲載文：「お子様のスマホ上で、わいせつな可能性のある画像が撮影された場合、AIが自動でそれを検知して、保護者のスマホに通知を送ります。お子様には削除を促します。」（出典：App Store/Google Play掲載文）') + missing('—',par,'保護者側の通知画面','保護者側の通知画面の画像は、公開できるものがなく掲載していません（画像なし）。')
chat=card('chat_1_child_chat',1,kid)+card('chat_2_child_flagged',2,kid)+card('chat_3_parent_notification',3,par)+card('chat_4_parent_sos_list',4,par)+card('chat_5_parent_alert',5,par)+store('store_chat_detection_appstore_parent.png',7,par,'保護者アプリ：危険なチャットSOS（ストア掲載画像）','App Storeに掲載されている、危険なチャット検知の紹介画像です。','出典：App Store掲載画像（コドマモ）')+store('store_chat_detection_googleplay_parent.png',8,par,'保護者アプリ：危険なLINEのやりとりをお知らせ（ストア掲載画像）','危険チャットの一覧（ありの件数が赤く表示）。サンプルのアカウント名・画像です。','出典：Google Play掲載画像（コドマモ）')+missing(6,par,'解決済みにする','「解決済みにする」を押したあとの画面は、公開できる画像がありません。')
other=''.join(f'<li><a href="img/other/{f}" download>⬇ {f}</a></li>' for f in ['kodomamo_logo.png','kodomamo_logo.svg','kodomamo_logo_mark.png','ios_delete_permission_guide.png'])
html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>コドマモ 報道向け画像素材｜提供：Adora株式会社</title><meta name="robots" content="noindex">
<style>
:root{{--g:#27d19b;--d:#0b4a3d;--bg:#f4faf7}}*{{box-sizing:border-box}}
body{{margin:0;font-family:-apple-system,"Hiragino Sans","Noto Sans JP",sans-serif;color:#222;background:var(--bg);line-height:1.7}}
header{{background:var(--g);color:#fff;padding:28px 20px}}header img{{height:34px;background:#fff;border-radius:8px;padding:4px 10px}}
header h1{{margin:12px 0 4px;font-size:clamp(20px,5vw,30px)}}header p{{margin:0;opacity:.95}}
main{{max-width:1100px;margin:0 auto;padding:16px 16px 60px}}section{{margin:36px 0}}h2{{border-left:8px solid var(--g);padding-left:12px;font-size:22px}}
.zip{{display:inline-block;background:var(--d);color:#fff;padding:12px 20px;border-radius:10px;text-decoration:none;font-weight:700}}
.flow{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}}
.card{{margin:0;background:#fff;border-radius:16px;padding:14px;box-shadow:0 2px 8px #0001}}
.pair{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.pair img{{width:100%;height:auto;display:block;background:repeating-conic-gradient(#eee 0 25%,#fff 0 50%) 0 0/16px 16px;border-radius:12px}}
.dl{{display:block;text-align:center;font-size:12px;margin-top:6px;color:var(--d);font-weight:700;background:#e5f7f0;border-radius:8px;padding:6px 2px;text-decoration:none}}
.step{{font-size:11px;background:#222;color:#fff;border-radius:6px;padding:1px 7px;margin-right:6px}}.who{{font-size:11px;border-radius:6px;padding:1px 7px;margin-right:6px}}
.kid{{background:#ffe9a8}}.par{{background:#cde8ff}}figcaption{{margin-top:10px}}figcaption p{{margin:4px 0 0;font-size:13px;color:#444}}
.one img{{width:100%;max-width:340px;display:block;margin:0 auto;border-radius:12px}}.src{{font-size:11px!important;color:#777!important}}.note{{background:#f2faf6}}.miss{{border:2px dashed #bbb;box-shadow:none;background:#fafafa}}.ph{{height:160px;display:flex;align-items:center;justify-content:center;color:#999;font-weight:700;background:#eee;border-radius:12px}}
.facts li{{margin:6px 0}}footer{{color:#555;font-size:13px}}a{{color:var(--d)}}.note{{font-size:13px;color:#555}}
@media(max-width:560px){{.flow{{grid-template-columns:1fr}}}}
</style></head><body>
<header><img src="img/other/kodomamo_logo.png" alt="コドマモ"><h1>コドマモ 報道向け画像素材</h1><p>フジテレビ「SUNDAYブレイク.」ご担当者さま向け｜提供：Adora株式会社</p></header>
<main>
<section><p>コドマモが危険を検知してから、お子さまと保護者にどう伝わるかを、画面つきでまとめました。すべての画像は、フレームあり／なしの2種類をダウンロードできます（透過PNG）。</p>
<p><a class="zip" href="kodomamo_press_assets.zip" download>⬇ 全素材をまとめてダウンロード（ZIP）</a></p>
<p class="note">画面は、コドマモ公式サイト（kodomamo.com）の機能紹介デモ（ダミーデータ）と、App Store／Google Playに掲載されている公式画像です。画像ごとに出典を記載しています。実在のお子さまの情報は含まれません。番組での使用時は「提供：Adora株式会社」とご表記ください。</p></section>
<section><h2>① 危険な自撮りの検知（性的自撮りブロック）</h2>
<p>性的な自撮りは、お子さまのスマホ内のAIが検知し、お子さま自身に削除を促します。</p><div class="flow">{selfie}</div></section>
<section><h2>② 危険なチャットの検知（危険なチャットSOS）</h2>
<p>LINEやInstagram、ゲームアプリなどでの不審なやりとりをAIが検知し、保護者にお知らせします。</p><div class="flow">{chat}</div></section>
<section><h2>基本情報</h2><ul class="facts">
<li>コドマモは<b>保護者向けアプリ「コドマモ」</b>と<b>お子さま向けアプリ「コドマモ for Kids」</b>の2つを使い、それぞれのスマホに入れて連携します。（App Storeでの表記は「コドマモ Kids」です。）</li>
<li><b>九都県市共同推奨</b>（2026年9月18日から2年間）：埼玉県・千葉県・東京都・神奈川県・横浜市・川崎市・千葉市・さいたま市・相模原市。<br>根拠：<a href="https://www.metro.tokyo.lg.jp/information/press/2026/09/2026091809">東京都の報道発表</a>／<a href="https://www.pref.saitama.lg.jp/documents/13093/suishouichiranr8_9.pdf">九都県市の推奨一覧（PDF）</a></li>
<li>公式サイト：<a href="https://www.kodomamo.com/">https://www.kodomamo.com/</a></li>
<li>お問い合わせ：<a href="mailto:support@adora-app.com">support@adora-app.com</a></li></ul></section>
<section><h2>ロゴ・その他</h2><ul>{other}</ul>
<p class="note">ios_delete_permission_guide.png は、iPhoneで画像削除の許可を案内するアプリ内の説明イラストです。</p></section>
<footer>提供：Adora株式会社</footer></main></body></html>'''
open('index.html','w').write(html)
