# New-look list images (rotate styles A/C). Facts reused from tools/build_howto.py (train/konbini, checked Nov 2026).
import pathlib,sys
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent; F=(R/'tools/fonts').as_uri()
base=f"@font-face{{font-family:I;src:url({F}/Inter-ExtraBold.ttf);font-weight:800}}@font-face{{font-family:I;src:url({F}/Inter-Bold.ttf);font-weight:700}}*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1350px;font-family:I,'Noto Color Emoji',sans-serif;overflow:hidden;position:relative}}"
def A(tag,title,items,foot,c1='#4C1D95',bg='#F5F3FF',sh='#DDD6FE'):
    rows=''.join(f'<div class=r><div class=e>{e}</div><div class=x><b>✕</b>{a}</div><div class=o><b>◯</b>{b}</div></div>' for e,a,b in items)
    return f"""<style>{base}body{{background:{bg}}}.h{{background:{c1};color:#fff;padding:50px 56px 40px}}.h small{{color:#FACC15;font-size:30px;font-weight:800;letter-spacing:3px}}.h h1{{font-size:92px;font-weight:800;line-height:1}}
.r{{display:grid;grid-template-columns:120px 1fr 1fr;align-items:center;gap:14px;margin:18px 36px;background:#fff;border-radius:24px;padding:18px;box-shadow:0 4px 0 {sh}}}.e{{font-size:78px;text-align:center}}
.x,.o{{font-size:34px;font-weight:800;line-height:1.1;display:flex;gap:12px;align-items:center}}.x{{color:#B91C1C}}.o{{color:#15803D}}.x b,.o b{{font-size:48px}}
.f{{position:absolute;bottom:30px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#555}}</style>
<div class=h><small>{tag}</small><h1>{title}</h1></div>{rows}<div class=f>{foot}</div>"""
def C(title,items,foot):
    big=''.join(f'<div class=b><div class=e>{e}</div><div><div class=q>{a}</div><div class=a>{b}</div></div></div>' for e,a,b in items)
    return f"""<style>{base}body{{background:#FDE047;color:#111}}h1{{font-size:100px;font-weight:800;line-height:.98;padding:60px 56px 36px}}
.b{{display:flex;gap:26px;align-items:center;background:#fff;margin:0 40px 26px;border-radius:32px;padding:26px 30px;border:6px solid #111}}.e{{font-size:120px;line-height:1}}.q{{font-size:50px;font-weight:800;line-height:1.05}}.a{{font-size:34px;font-weight:800;color:#0F766E;margin-top:12px}}
.f{{position:absolute;bottom:36px;left:56px;right:56px;font-size:24px;font-weight:700;color:#333}}</style>
<h1>{title}</h1>{big}<div class=f>{foot}</div>"""
J={'train-a':A('FIRST TIME ON TOKYO TRAINS?','Don’t do this 🚇',[
 ('🚪','Gate won’t open','Top up at the Seisanki'),('🔢','Wrong exit','Find the yellow exit number'),('🌙','Miss the last train','Last trains ~0:00–1:00'),
 ('🧳','Big bags at 8 a.m.','Ride after the rush'),('🚺','Women-only car','Check platform signs'),('📱','Calls on the train','Silent mode, no calls')],
 'Checked Nov 2026 (JR East, Tokyo Metro) · rules and times vary by line'),
 'resto-a':A('EATING OUT IN JAPAN?','Don’t do this 🍜',[
 ('🙋','Wave at the staff','Press the bell or “Sumimasen!”'),('🥢','Surprised by otōshi','Ask: “Otōshi wa ikura?”'),('⏰','Panic at “last order”','It’s last call, not closing'),
 ('🧾','Split the bill at the end','Ask first: “Betsubetsu?”'),('💴','Leave a tip','Just say “Arigato”'),('👉','Stay silent to order','Point: “Kore o onegai shimasu”')],
 'Checked Nov–Dec 2026 (JNTO, GO TOKYO, chain FAQs) · varies by shop',c1='#C2410C',bg='#FFF7ED',sh='#FED7AA'),
 'hotel-a':A('HOTEL CHECK-IN IN JAPAN?','Don’t do this 🏨',[
 ('🛂','Forget your passport','Visitors must show it'),('💴','Surprised by hotel tax','Tokyo: ¥0–200 a night'),('⏰','Arrive at noon to check in','Often from 2–3 p.m.'),
 ('🧳','Drag bags around all day','Ask: “Nimotsu, onegai shimasu”'),('🍳','Assume breakfast is free','Ask: “Chōshoku tsuki?”'),('😶','Nod when you don’t get it','“Mō ichido, yukkuri”')],
 'Checked Nov 2026 (MHLW, Tokyo Tax Bureau, hotel FAQs) · rules vary by hotel and city',c1='#0E7490',bg='#F0F9FF',sh='#BAE6FD'),
 'drug-a':A('SHOPPING TAX-FREE IN JAPAN?','Don’t do this 💊',[
 ('🛂','Shop without your passport','Bring it for tax-free'),('🧾','Expect the discount at the till','Pay full, refund at the airport'),('🧳','Check in your bags first','Do the customs check first'),
 ('🍫','Open it before you fly','Used items don’t qualify'),('🛍️','Take a bag without asking','“Fukuro wa irimasen”'),('💳','Assume your card works','Ask: “Kādo tsukaemasu ka?”')],
 'New rules since Nov 1, 2026 · checked Nov 2026 (Japan Tourism Agency, Japan Customs) · varies by shop',c1='#6D28D9',bg='#FAF5FF',sh='#DDD6FE'),
 'konbini-a':A('AT A JAPANESE KONBINI?','Don’t do this 🏪',[
 ('🍱','Shake your head at “Atatamemasu ka?”','It means “heat it up?” → “Hai”'),('🛍️','Expect a free bag','Bags cost a few yen'),('🥢','Forget to ask for chopsticks','“Ohashi, onegai shimasu”'),
 ('💳','Assume it’s cash only','Big chains take Suica & cards'),('🏧','Panic about cash','7-Eleven ATMs take many foreign cards'),('🗑️','Bring hotel trash to the bin','Store bins are for store trash')],
 'Checked Nov 2026 (7-Eleven, Seven Bank, METI) · varies by store',c1='#0F766E',bg='#ECFDF5',sh='#C7EADF'),
 'ticket-a':A('FIRST RAMEN IN JAPAN?','Don’t do this 🍜',[
 ('🪑','Sit down and wait to order','Buy a ticket at the machine first'),('💴','Bring only big bills','Have ¥1,000 bills & coins'),('🥚','Ask staff for toppings later','Toppings are extra buttons'),
 ('🎫','Keep the ticket in your pocket','Hand it to staff'),('🍜','Stay quiet about noodles','“Katame” = firm, “Futsuu” = regular'),('⏳','Linger after eating','Small shops turn over fast')],
 'Checked Nov 2026 (JNTO, shop sites) · every shop is a little different',c1='#B91C1C',bg='#FFF7ED',sh='#FECACA'),
 'manners-a':A('NEW TO JAPANESE MANNERS?','Don’t do this 🙇',[
 ('💴','Leave a tip','Say “Arigato gozaimashita”'),('🍚','Stick chopsticks up in rice','Rest them on the holder'),('🥢','Pass food chopstick to chopstick','Put it on a plate first'),
 ('🗑️','Hunt for a public bin','Carry a small trash bag'),('🩴','Wear slippers on tatami','Slippers off on tatami'),('🚽','Walk out in toilet slippers','Leave them at the toilet')],
 'Checked Dec 2026 (JNTO) · customs, not laws · places vary',c1='#1E3A8A',bg='#EFF6FF',sh='#BFDBFE'),
 'book-a':A('PLANNING A TOKYO TRIP?','Don’t do this 🎟️',[
 ('🏰','Buy Disney tickets at the gate','No tickets sold at the parks'),('🎨','Buy Ghibli Museum tickets there','On sale the 10th, 10 a.m. JST, month before'),('🌆','Wait to book Shibuya Sky','Adult tickets open 2 weeks ahead'),
 ('⛩️','Visit Meiji Jingu at 5 p.m.','Gates close around sunset'),('🗼','Skytree at 4–7 p.m.','Go right after opening'),('🐟','Tsukiji market at 6 a.m.','Visitors: about 9 a.m.–2 p.m.')],
 'Checked Nov 2026 (official sites) · times change by date, check before you go',c1='#BE185D',bg='#FDF2F8',sh='#FBCFE8'),
 'temple-a':A('VISITING TEMPLES & SHRINES?','Don’t do this ⛩️',[
 ('📸','Film the main hall at Meiji Jingu','No photos there, check signs'),('🙏','Photograph people praying','Ask first, or wait'),('🚁','Fly a drone','Banned at many temples & shrines'),
 ('📷','Set up a tripod on the path','Keep paths clear'),('🍡','Snack in Fushimi Inari grounds','Eat only where allowed'),('👟','Walk into halls in shoes','Take them off when asked')],
 'Checked Dec 2026 (JNTO, Meiji Jingu, Kiyomizu-dera, Fushimi Inari) · rules vary',c1='#92400E',bg='#FFFBEB',sh='#FDE68A'),
 'street-a':A('STREET FOOD IN JAPAN?','Don’t do this 🍡',[
 ('🚶','Eat while walking in Nishiki Market','Eat at the stall you bought from'),('⛩️','Snack inside Kiyomizu-dera','No eating in the grounds'),('🗑️','Hunt for a public bin','Carry a small trash bag'),
 ('🚯','Drop trash in Kyoto','Fines up to ¥30,000 in some areas'),('🍦','Touch shop goods with sticky hands','Wipe your hands first'),('🙅','Think it’s banned everywhere','No national ban, follow signs')],
 'Checked Dec 2026 (JNTO, Kyoto City, Nishiki Market, Kiyomizu-dera, Taito City) · rules vary by place',c1='#A21CAF',bg='#FDF4FF',sh='#F5D0FE'),
 'map-a':A('FIRST TIME IN TOKYO?','Don’t do this 🗺️',[
 ('🐟','Go to Tsukiji for the fish market','Tsukiji = outer market, Toyosu = the market'),('🎨','Look for teamLab Planets in Tsukiji','It’s at Shin-Toyosu Station'),('🔬','Plan a Miraikan visit','Closed until Apr 23, 2027'),
 ('🏯','Think the Palace is at Tokyo Station','It’s a short walk west'),('🚉','Treat Harajuku & Omotesando as one stop','Two stations, walk between them'),('⏱️','Think Shinjuku is far','~15 min from Tokyo Sta. (JR Chuo Rapid)')],
 'Checked Nov 2026 (GO TOKYO, official sites) · times are typical, check before you go',c1='#065F46',bg='#F0FDF4',sh='#BBF7D0'),
 'lights-a':A('TOKYO WINTER LIGHTS?','Don’t do this ✨',[
 ('🎄','Go to Roppongi Keyakizaka after Xmas','It ends Dec 25'),('🕓','Arrive at Keyakizaka at 4 p.m.','Lights on 5–10 p.m.'),('💴','Expect to pay to see them','Marunouchi, Hibiya, Tokyo Dome City: free'),
 ('💎','Miss the giant Baccarat chandelier','Ebisu Garden Place, until Jan 11'),('📅','Think it all ends at Christmas','Marunouchi to Feb 14, Tokyo Dome City to Feb 28'),('🌃','Rush Hibiya before dinner','Lit 4–11 p.m.')],
 'Checked on official sites for the 2026–27 season · times can change, check before you go',c1='#1E293B',bg='#F8FAFC',sh='#CBD5E1'),
 'book2-a':A('PLANNING A TOKYO TRIP? PART 2','Don’t do this 🎟️',[
 ('🪄','Plan a quick stop at the Harry Potter tour','Allow 3–4 hours'),('🎨','Buy teamLab Borderless last minute','Sales open about 2 months ahead'),('🛕','Visit Senso-ji’s main hall at night','Hall closes 5 p.m. (Oct–Mar)'),
 ('🏰','Assume both Disney parks close together','Check your park’s hours'),('🌆','Sold out online? Try the Shibuya Sky counter','Sold out online = sold out there'),('🗼','Walk up for Tokyo Tower Top Deck','Book the tour ahead')],
 'Checked Nov 2026 (official sites) · times change by date, check before you go',c1='#3730A3',bg='#EEF2FF',sh='#C7D2FE'),
 'map2-a':A('FIRST TIME IN TOKYO? PART 2','Don’t do this 🚃',[
 ('🎮','Think Akihabara is far','~5 min from Tokyo Sta. (JR Yamanote)'),('🐼','Plan a long trip to Ueno','~10 min from Tokyo Sta.'),('⛩️','Take a taxi to Asakusa','~20 min: JR to Kanda + Ginza Line'),
 ('🛍️','Think Ginza is far','~3 min on the Marunouchi Line'),('🚸','Expect Shibuya next door','~25 min on the JR Yamanote'),('🌉','Think Odaiba is in central Tokyo','~30 min, change at Shimbashi')],
 'Checked Nov 2026 (GO TOKYO) · times are typical, not counting walking',c1='#0F766E',bg='#F0FDFA',sh='#99F6E4'),
 'map3-a':A('FIRST TIME IN TOKYO? PART 3','Don’t only do this 🗺️',[
 ('🏮','Only see Shibuya & Shinjuku','Old-town Yanaka: ~12 min to Nippori'),('🌸','Skip the quiet side','Nakameguro: riverside cafés'),('👕','Shop only at big malls','Shimokitazawa: vintage & records'),
 ('🌳','Skip parks','Kichijoji: Inokashira Park, 5 min walk'),('🐟','Think the aquarium is far','Ikebukuro: ~17 min on the Marunouchi Line'),('🛍️','Skip anime shopping','Ikebukuro & Akihabara')],
 'Checked Nov 2026 (GO TOKYO, official sites) · times from Tokyo Sta. are typical',c1='#9A3412',bg='#FFF7ED',sh='#FED7AA'),
 'osaka-a':A('GOING TOKYO → OSAKA?','Don’t expect the same food 🍜',[
 ('🦝','Order tanuki soba in Osaka for tempura bits','Osaka: fried tofu. Tokyo: tempura bits'),('🥣','Expect the same noodle broth','Tokyo: darker soy. Osaka: paler kombu dashi'),('🍳','Expect the same tamagoyaki','Tokyo: sweeter. Osaka: savory dashi'),
 ('🍛','Expect the same curry meat','East: often pork. Kansai: often beef'),('🐟','Expect the same eel','Tokyo: steamed, then grilled. Osaka: grilled'),('🍣','Look for the same inari shape','Tokyo: oblong. Osaka: triangle')],
 'Regional traditions, not strict rules · styles vary by shop · sources: MAFF, food makers',c1='#B45309',bg='#FFFBEB',sh='#FDE68A'),
 'views-a':A('FIRST TIME IN TOKYO? PART 4','Don’t pay for every view 🌃',[
 ('🏛️','Pay for every city view','Tokyo Gov’t Bldg 45F, Shinjuku: free'),('🚄','Skip Shiodome','Caretta 46F Sky View: free, open late'),('🍺','Think Ebisu is just bars','Yebisu Garden Place 38F: free view'),
 ('🚉','Rush past Tokyo Station','KITTE 6F garden: free station view'),('🛍️','Only shop in Ginza','GINZA SIX rooftop: free garden'),('✈️','Get bored at Haneda','T1/T2 observation decks: free')],
 'Checked on official sites (Oct 2026) · hours vary, decks may close · check before you go',c1='#0F766E',bg='#F0FDFA',sh='#99F6E4'),
 'areas-a':A('FIRST TIME IN TOKYO? PART 5','Know what each area is for 🧭',[
 ('⛩️','Look for old Tokyo in Shibuya','Asakusa: Senso-ji & old shopping streets'),('🏛️','Skip Ueno','Ueno: museums, a big park & Ameyoko'),('🎮','Hunt for anime shops at random','Akihabara: anime, manga & games'),
 ('🌳','Think Shinjuku is only nightlife','Shinjuku Gyoen: a huge garden too'),('🌲','Only shop in Harajuku','Meiji Jingu: forest shrine by the station'),('🎭','Think Ginza is only shopping','Ginza: Kabuki-za theatre too')],
 'Checked Nov 2026 (GO TOKYO, official sites) · hours vary · check before you go',c1='#1D4ED8',bg='#EFF6FF',sh='#BFDBFE'),
 'mixup-a':A('FIRST TIME IN TOKYO? PART 6','Don’t mix these up 🤔',[
 ('🐟','Mix up Tsukiji and Toyosu','Tsukiji: outer market food. Toyosu: wholesale market'),('🎨','Get off at Toyosu for teamLab','teamLab Planets: Shin-Toyosu Station'),('📅','Visit Toyosu Market on Sunday','Visitor areas close Sun, holidays & market days off'),
 ('🔬','Plan a day at Miraikan','Closed until Apr 22, 2027'),('🚉','Think Harajuku = Omotesando Station','Two different stations'),('🏯','Exit Tokyo Station on any side','Palace side: Marunouchi exits')],
 'Checked Nov 2026 (GO TOKYO, Tokyo market, official sites) · check before you go',c1='#7C3AED',bg='#F5F3FF',sh='#DDD6FE'),
 'hours-a':A('FIRST TIME IN TOKYO? PART 7','Don’t show up at the wrong time ⏰',[
 ('⛩️','Visit Senso-ji’s hall at night','Hall 6:30–17:00 (Oct–Mar), lit up after dark'),('🌲','Go to Meiji Jingu after dark','Gates close around sunset'),('🐟','Go to Tsukiji Outer Market at 3 p.m.','Go 9:00–14:00, many shops close after'),
 ('🗼','Think Tokyo Tower closes early','Main Deck open until 23:00'),('🎨','Plan Ghibli Museum on a Tuesday','Usually closed Tue, book ahead'),('🎍','Expect normal hours at New Year','Many places change hours, check first')],
 'Checked Nov 2026 (official sites) · hours vary by month · check before you go',c1='#9D174D',bg='#FDF2F8',sh='#FBCFE8'),
 'more-a':A('FIRST TIME IN TOKYO? PART 8','Don’t skip these areas 🗺️',[
 ('🎨','Think Roppongi is only nightlife','Big art museums too: ~26 min from Tokyo Sta.'),('🌊','Skip the bay side','Odaiba: waterfront walks & bay views'),('🚝','Take the wrong train to Odaiba','Change at Shimbashi to the Yurikamome'),
 ('🐠','Skip Ikebukuro','Anime shops & Sunshine Aquarium'),('🚇','Take the slow way to Ikebukuro','~17 min on the Marunouchi Line'),('🔬','Plan a day at Miraikan','Closed until Apr 22, 2027')],
 'Checked Nov 2026 (GO TOKYO, official sites) · times are typical · check before you go',c1='#0369A1',bg='#F0F9FF',sh='#BAE6FD'),
 'ic-a':A('FIRST TIME IN TOKYO? PART 9','Don’t buy a paper ticket every ride 🚃',[
 ('🎫','Buy a paper ticket every ride','Get an IC card: Suica or PASMO'),('✈️','Look for Welcome Suica at the airport','TOURIST PASMO: sold near the airports'),('📱','Think only Japanese phones work','Welcome Suica Mobile app for iPhone'),
 ('🚧','Panic when the gate closes','Low balance: use the fare adjustment machine'),('💴','Top up by card at the fare machine','Fare adjustment machines: cash only'),('🏪','Use the card only for trains','Pay at konbini like 7-Eleven too')],
 'Checked Nov 2026 (JR East, PASMO, 7-Eleven) · rules can change · check official sites',c1='#15803D',bg='#F0FDF4',sh='#BBF7D0'),
 'airport-a':A('FIRST TIME IN TOKYO? PART 10','Don’t take a taxi from Narita 🚕',[
 ('🚕','Take a taxi from Narita','Fixed-fare taxi: ~¥20,000+ & tolls'),('🚆','Ride N’EX to get to Ueno','Skyliner: Ueno in ~41 min'),('🏙️','Ride Skyliner to Shinjuku','N’EX: direct to Shibuya & Shinjuku'),
 ('✈️','Think Haneda is far too','Keikyu: ~15–20 min to Shinagawa'),('🎫','Tap Suica and just sit down','Skyliner & N’EX: buy a seat ticket'),('🌙','Land late and hope','Check the last train before you fly')],
 'Checked Dec 2026 (Keisei, JR East, Narita Airport) · fares & times change · check official sites',c1='#0E7490',bg='#ECFEFF',sh='#A5F3FC'),
 'day-a':A('FIRST TIME IN TOKYO? PART 11','Don’t stay in Tokyo every day 🚄',[
 ('♨️','Think Hakone needs a Shinkansen','Romancecar: ~85 min from Shinjuku'),('🗻','Think Mt. Fuji is too far','Bus: ~2 hrs Shinjuku → Kawaguchiko'),('⛩️','Skip Kamakura','~1 hr from Tokyo Sta. (JR)'),
 ('🌉','Think Yokohama is a big trip','~30 min from Tokyo Sta.'),('🏯','Skip Nikko','~2 hrs from Asakusa (Tobu)'),('🍠','Miss “Little Edo” Kawagoe','~30 min from Ikebukuro (Tobu)')],
 'Checked Dec 2026 (Odakyu, official sites) · fastest typical times · check timetables',c1='#4D7C0F',bg='#F7FEE7',sh='#D9F99D'),
 'bags-a':A('FIRST TIME IN TOKYO? PART 12','Don’t drag your bags 🧳',[
 ('🚇','Board at 8 am with a big suitcase','Rush ~7:30–9:30: avoid it'),('🚄','Bring a 160cm+ bag on the Shinkansen','Tokaido line: reserve bag space'),('💴','Skip the booking and hope','No booking: ¥1,000 fee'),
 ('📏','Guess your bag size','Add height + width + depth'),('🔐','Carry bags while sightseeing','Coin lockers at big stations'),('🏨','Drag bags hotel to hotel','Send them ahead (takkyubin)')],
 'Checked Dec 2026 (JR Central, JR West) · rules can change · check official sites',c1='#1E3A8A',bg='#EFF6FF',sh='#BFDBFE'),
 'shinkansen-a':A('FIRST TIME IN TOKYO? PART 13','Don’t overpay for the bullet train 🚄',[
 ('🎫','Buy a JR Pass for 1 round trip','Tokyo⇄Kyoto ~¥28,000 vs pass ~¥50,000'),('🗻','Sit anywhere for Mt. Fuji','To Kyoto: seat E (right side)'),('⏱️','Expect Fuji the whole ride','~40–45 min in, clear days only'),
 ('🚄','Take the slowest train','Nozomi: Kyoto in ~2h15m'),('💳','Ride Nozomi on a JR Pass free','Needs an extra Nozomi ticket'),('📅','Skip booking in peak weeks','Some weeks: all Nozomi seats reserved')],
 'Checked Dec 2026 (JR Central, JR West) · fares change by season · check before you go',c1='#0369A1',bg='#F0F9FF',sh='#BAE6FD'),
 'cash-a':A('FIRST TIME IN TOKYO? PART 14','Don’t count on cards everywhere 💴',[
 ('🍜','Expect cards at small eateries','Many small spots are cash only'),('🏧','Try any bank ATM','Use 7-Eleven or Japan Post ATMs'),('⛩️','Pay temple fees by card','Keep ¥100 & ¥500 coins'),
 ('💱','Accept the ATM conversion','Decline it, pay in yen'),('💸','Leave a tip','No tipping in Japan'),('👛','Carry no cash at all','Keep ¥5,000–10,000 on you')],
 'Checked Dec 2026 (Seven Bank, Japan Post) · card acceptance varies by shop',c1='#A16207',bg='#FEFCE8',sh='#FEF08A'),
 'shinjuku-a':A('FIRST TIME IN TOKYO? PART 15','Don’t get lost in Shinjuku 🚉',[
 ('🌃','Exit anywhere for Kabukicho','East / Central East Exit'),('🏙️','Go east for the free view','West Exit: Metropolitan Gov. Bldg'),('🚌','Look for buses on the street','Busta Shinjuku: South side'),
 ('🌳','Go west for Shinjuku Gyoen','New South Exit: ~10 min walk'),('🔼','Search one floor for exits','East/West below, South above'),('🟨','Panic in the crowd','Follow the yellow exit signs')],
 'Checked Dec 2026 (official station guides) · 3 million+ people use it daily',c1='#7E22CE',bg='#FAF5FF',sh='#E9D5FF'),
 'konbini-c':C('3 things konbini<br>staff ask you 🏪',[
 ('🍱','“Atatamemasu ka?”','Heat it up? → Hai, onegaishimasu'),('🛍️','“Fukuro irimasu ka?”','Need a bag? → Daijoubu desu (no)'),('🥢','“Ohashi otsuke shimasu ka?”','Chopsticks? → Hai (yes)')],
 'Bags cost a few yen since 2020 · checked Nov 2026 · varies by store')}
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for k in (sys.argv[1:] or J):
        f=R/f'tools/_{k}.html'; f.write_text('<!doctype html><meta charset=utf-8>'+J[k]); pg.goto(f.as_uri()); pg.wait_for_timeout(600); pg.screenshot(path=str(R/f'assets/ig-{k}.png')); f.unlink(); print('ok',k)
    b.close()
