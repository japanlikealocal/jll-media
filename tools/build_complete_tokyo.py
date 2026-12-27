from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
def page(title,kick,body,color):
    return f'<section class="pg"><div class="hd" style="background:{color}"><div class="k">{kick}</div><h1>{title}</h1></div><div class="bd">{body}</div><div class="ft">First Time in Tokyo · The Complete Map Guide (2026–27) · Japan Like a Local</div></section>'
def table(rows,head):
    h=''.join(f'<th>{x}</th>' for x in head)
    r=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in row)+'</tr>' for row in rows)
    return f'<table><tr>{h}</tr>{r}</table>'
def tips(items):
    return '<div class="tips">'+''.join(f'<div class="tip"><span class="e">{e}</span><div><b class="x">✕ {a}</b><b class="o">◯ {b}</b></div></div>' for e,a,b in items)+'</div>'
P=[]
P.append('''<section class="pg cover"><div class="cv"><div class="badge">COMPLETE GUIDE · 2026–27</div><h1>First Time<br>in Tokyo</h1><p class="sub">The Complete Map Guide</p><p class="lead">Travel times, what each area is for, what to book ahead, opening hours and day plans — all on a few pages you can save on your phone.</p><p class="by">By a Tokyo-area local · Japan Like a Local</p></div></section>''')
P.append(page('How far is everything from Tokyo Station?','1 · TRAVEL TIMES',table([
 ['Ginza','~3 min','Marunouchi Line'],['Akihabara','~5 min','JR Yamanote Line'],['Ueno','~10 min','JR Yamanote Line'],['Yanaka (Nippori Sta.)','~12 min','JR Yamanote Line, then walk'],
 ['Shinjuku','~15 min','JR Chuo Line (Rapid)'],['Ikebukuro','~17 min','Marunouchi Line'],['Asakusa','~20 min','JR to Kanda, then Ginza Line'],['Toyosu','~20 min','JR to Yurakucho, then Yurakucho Line'],
 ['Shibuya','~25 min','JR Yamanote Line'],['Nakameguro','~25 min','Marunouchi → Hibiya Line'],['Harajuku','~26 min','JR Yamanote Line'],['Roppongi','~26 min','Marunouchi → Hibiya Line'],
 ['Odaiba (Odaiba-kaihinkoen)','~30 min','JR to Shimbashi, then Yurikamome'],['Kichijoji','~30–35 min','JR Chuo Line (Rapid)'],['Shimokitazawa','~35 min','JR to Shinjuku, then Odakyu Line']],
 ['Area','Time','How']) + '<p class="note">Typical ride times from Tokyo Station (GO TOKYO and official sources, checked Nov 2026). Walking and transfers add time.</p>','#0F766E'))
P.append(page('Know what each area is for','2 · AREAS',table([
 ['Asakusa','Senso-ji Temple, traditional shopping streets, riverside walks'],['Ueno','Big museums, a large park, the lively Ameyoko streets'],['Akihabara','Electronics, anime, manga and games'],
 ['Shinjuku','Nightlife and department stores — and the huge Shinjuku Gyoen garden'],['Harajuku & Omotesando','Street style and luxury shops; Meiji Jingu forest shrine by the station'],['Shibuya','The scramble crossing, fashion, skyline views'],
 ['Ginza','Luxury shopping, department stores, Kabuki-za theatre'],['Roppongi','Big art museums, shopping complexes, nightlife'],['Odaiba','Waterfront walks, bay views, indoor entertainment'],
 ['Ikebukuro','Anime shopping, big malls, Sunshine Aquarium'],['Yanaka','Old-town streets and a slower pace'],['Nakameguro','Riverside cafés and design shops'],['Shimokitazawa','Vintage clothing, record shops, cafés'],['Kichijoji','Inokashira Park, 5 min walk from the station']],
 ['Area','Go here for']),'#1D4ED8'))
P.append(page('Don’t mix these up','3 · MIX-UPS',tips([
 ('🐟','Going to Tsukiji for the wholesale fish market','Tsukiji has the outer market for food. The wholesale market is in Toyosu'),
 ('🎨','Getting off at Toyosu Station for teamLab Planets','teamLab Planets is closest to Shin-Toyosu Station'),
 ('📅','Visiting Toyosu Market on a Sunday','Visitor areas close on Sundays, holidays and market days off'),
 ('🔬','Planning a day at Miraikan','Closed for renovation until Apr 22, 2027 (reopens Apr 23)'),
 ('🚉','Treating Harajuku and Omotesando as one station','Two different stations — walk between them'),
 ('🏯','Thinking the Imperial Palace is at Tokyo Station','It’s a short walk west, on the Marunouchi side')]),'#7C3AED'))
P.append(page('Book these before you fly','4 · BOOK AHEAD',tips([
 ('🏰','Buying Disney tickets at the gate','No tickets are sold at the parks — buy online by date'),
 ('🎨','Buying Ghibli Museum tickets at the museum','Online only. Next month’s tickets go on sale the 10th at 10:00 JST'),
 ('🌆','Waiting to book Shibuya Sky','Adult tickets open about 2 weeks ahead. Sold out online = sold out at the counter'),
 ('🖼️','Buying teamLab Borderless last minute','Sales open about 2 months ahead'),
 ('🪄','Planning a quick stop at the Harry Potter studio tour','Allow 3–4 hours'),
 ('🗼','Walking up for the Tokyo Tower Top Deck','The Top Deck is a timed tour — book ahead')]) + '<p class="note">Checked Nov 2026 on official sites. Rules and dates can change — always check the official site.</p>','#BE185D'))
P.append(page('Don’t show up at the wrong time','5 · OPENING HOURS',tips([
 ('⛩️','Visiting Senso-ji’s main hall at night','Hall 6:30–17:00 (Oct–Mar), 6:00–17:00 (Apr–Sep). Lit up after dark'),
 ('🌲','Going to Meiji Jingu after dark','Gates open at sunrise and close around sunset'),
 ('🐟','Going to Tsukiji Outer Market in the afternoon','Go 9:00–14:00. Many shops close after that'),
 ('🗼','Thinking Tokyo Tower closes early','Main Deck 9:00–23:00 (last entry 22:30)'),
 ('🎨','Planning the Ghibli Museum on a Tuesday','Usually closed Tuesdays. Entry slots 10:00–16:00'),
 ('🎍','Expecting normal hours over New Year','Many places change hours Dec 29–Jan 3 — check first')]),'#9D174D'))
P.append(page('City views you don’t have to pay for','6 · FREE VIEWS',table([
 ['Tokyo Metropolitan Gov’t Bldg 45F','Shinjuku','South deck 9:30–22:00 (closed 1st/3rd Tue)'],['Caretta Shiodome 46F Sky View','Shiodome','11:00–23:30'],
 ['Yebisu Garden Place 38F','Ebisu','11:00–23:30'],['KITTE 6F garden','Tokyo Station','Weekdays 11–23, weekends 11–22'],['GINZA SIX rooftop garden','Ginza','7:00–23:00, weather permitting'],['Haneda T1/T2 decks','Haneda Airport','6:30–22:00']],
 ['Where','Area','Hours (checked Oct 2026)'])+'<p class="note">Free entry. Hours can change and decks may close for weather or events.</p>','#0F766E'))
P.append(page('Easy day plans by area','7 · DAY PLANS','''<div class="plans">
<div class="plan"><h3>🏮 Old Tokyo (east)</h3><ol><li>Morning: Senso-ji, Asakusa (go early)</li><li>Lunch: Ueno & Ameyoko streets</li><li>Afternoon: Ueno Park & museums</li><li>Evening: Akihabara (~5 min from Ueno on the JR)</li></ol></div>
<div class="plan"><h3>🌲 Shrines & style (west)</h3><ol><li>Morning: Meiji Jingu (opens at sunrise)</li><li>Late morning: Harajuku & Omotesando</li><li>Afternoon: Shibuya crossing & views</li><li>Evening: Shinjuku</li></ol></div>
<div class="plan"><h3>🐟 Food & bay (south)</h3><ol><li>Morning: Tsukiji Outer Market (9:00–14:00)</li><li>Lunch: Ginza</li><li>Afternoon: Shimbashi → Yurikamome to Odaiba</li><li>Evening: bay views in Odaiba</li></ol></div>
<div class="plan"><h3>☕ Local side (slow day)</h3><ol><li>Morning: Yanaka old town (Nippori Sta.)</li><li>Afternoon: Shimokitazawa vintage shops</li><li>Or: Kichijoji & Inokashira Park</li><li>Evening: Nakameguro riverside</li></ol></div></div>
<p class="note">Group nearby areas on the same day to save travel time. Check each place’s hours before you go.</p>''','#B45309'))
P.append(page('Before you go: checklist','8 · CHECKLIST','''<ul class="chk">
<li>☐ Book Disney, Ghibli, Shibuya Sky, teamLab and the Harry Potter tour before you fly</li>
<li>☐ Group your days by area (east / west / south / local side)</li>
<li>☐ Check opening hours and holiday closures for each day</li>
<li>☐ Check that Miraikan is closed until Apr 22, 2027 if it’s on your list</li>
<li>☐ Save this guide on your phone for offline use</li></ul>
<div class="emg"><b>Emergency in Japan</b> · Police 110 · Fire / Ambulance 119</div>
<p class="note">All facts were checked on official sites (GO TOKYO, operators, museums) in Oct–Nov 2026. Hours, prices and rules change — always check the official site before you go. Travel times are typical and do not include walking.</p>
<p class="thanks">Thank you for supporting a small local creator 🙏<br>Japan Like a Local · @japanlikealocal.jp</p>''','#1E3A8A'))
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:"Inter","Noto Sans",sans-serif;color:#1f2937}
.pg{width:210mm;height:297mm;page-break-after:always;position:relative;overflow:hidden;background:#fff}
.hd{color:#fff;padding:14mm 14mm 9mm}.k{font-size:11pt;letter-spacing:2px;font-weight:800;color:#FDE68A}h1{margin:3mm 0 0;font-size:25pt;line-height:1.1}
.bd{padding:8mm 14mm}.ft{position:absolute;bottom:7mm;left:14mm;right:14mm;font-size:8pt;color:#9ca3af;border-top:1px solid #e5e7eb;padding-top:2mm}
table{width:100%;border-collapse:collapse;font-size:10.5pt}th{text-align:left;background:#f3f4f6;padding:2.6mm}td{padding:2.6mm;border-bottom:1px solid #e5e7eb;vertical-align:top}td:first-child{font-weight:700}
.note{font-size:9pt;color:#6b7280;margin-top:5mm}.tips{display:flex;flex-direction:column;gap:4mm}.tip{display:flex;gap:4mm;align-items:flex-start;background:#f9fafb;border-radius:3mm;padding:4mm}
.e{font-size:20pt}.x{display:block;color:#b91c1c;font-size:11pt}.o{display:block;color:#15803d;font-size:11pt;margin-top:1.5mm}
.plans{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.plan{background:#fffbeb;border-radius:3mm;padding:4mm}.plan h3{margin:0 0 2mm;font-size:12pt}.plan ol{margin:0;padding-left:5mm;font-size:10pt;line-height:1.6}
.chk{font-size:12pt;line-height:2;list-style:none;padding:0}.emg{background:#fee2e2;border-radius:3mm;padding:4mm;font-size:12pt;margin-top:4mm}.thanks{margin-top:10mm;font-size:11pt;text-align:center}
.cover{background:linear-gradient(160deg,#0f172a,#1e3a8a)}.cv{color:#fff;padding:40mm 18mm}.badge{display:inline-block;background:#dc2626;padding:2mm 4mm;border-radius:2mm;font-weight:800;font-size:11pt}
.cv h1{font-size:52pt;margin:10mm 0 4mm}.sub{font-size:22pt;font-weight:700;color:#FDE68A;margin:0}.lead{font-size:13pt;line-height:1.6;margin-top:14mm;max-width:150mm}.by{margin-top:30mm;font-size:11pt;color:#cbd5e1}'''
html=f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(P)}</body></html>'
t=R/'tools/_complete_tokyo.html'; t.write_text(html)
out=R/'products/first-time-in-tokyo-complete-2026.pdf'
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(); pg.goto(t.as_uri()); pg.wait_for_timeout(500)
    pg.pdf(path=str(out),format='A4',print_background=True); b.close()
print('ok',out)
