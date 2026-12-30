# Turn 4:5 image posts into ~10s silent reels (image posts get ~0 reach at 0 followers; reels get ~100).
import pathlib,subprocess,sys
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent; F=(R/'tools/fonts').as_uri()
JOBS=[('compare-japan-uk','Visiting Japan<br>from the UK? 🇬🇧','reels/2026-10-26-japan-vs-uk-reel.mp4'),
      ('ig-free-tokyo-views-v2','Why pay ¥2,000<br>for a view?','reels/2026-10-27-free-views-reel.mp4'),
      ('ig-tokyo-illuminations','Tokyo lights up<br>this winter ✨','reels/2026-10-28-illuminations-reel.mp4'),
      ('ig-tokyo-gyoza','12 gyoza spots<br>to try in Tokyo 🥟','reels/2026-10-31-gyoza-reel.mp4'),
      ('ig-tokyo-unagi','12 unagi spots<br>to try in Tokyo 🍱','reels/2026-11-03-unagi-reel.mp4'),
      ('ig-tokyo-ramen','12 ramen shops<br>to try in Tokyo 🍜','reels/2026-11-05-ramen-reel.mp4'),
      ('ig-tokyo-yakitori','12 yakitori spots<br>to try in Tokyo 🍢','reels/2026-11-04-yakitori-reel.mp4'),
      ('ig-tokyo-vs-osaka','Tokyo or Osaka?<br>Pick your side 🍜','reels/2026-11-07-tokyo-osaka-reel.mp4'),
      ('ig-tokyo-area-map','First time in Tokyo?<br>12 areas, 1 map 🗺️','reels/2026-11-08-area-map-reel.mp4'),
      ('ig-harajuku-walk','Harajuku → Aoyama<br>half-day walk 🚶','reels/2026-11-09-harajuku-walk-reel.mp4'),
      ('compare-japan-usa','Visiting Japan<br>from the US? 🇺🇸','reels/2026-11-10-japan-vs-usa-reel.mp4'),
      ('compare-japan-au','Visiting Japan<br>from Australia? 🇦🇺','reels/2026-11-11-japan-vs-au-reel.mp4'),
      ('compare-japan-ca','Visiting Japan<br>from Canada? 🇨🇦','reels/2026-11-12-japan-vs-ca-reel.mp4'),
      ('compare-japan-sg','Visiting Japan<br>from Singapore? 🇸🇬','reels/2026-11-13-japan-vs-sg-reel.mp4'),
      ('compare-japan-nz','Visiting Japan<br>from New Zealand? 🇳🇿','reels/2026-11-14-japan-vs-nz-reel.mp4'),
      ('compare-japan-au2','Visiting Japan<br>from Australia? Part 2 🇦🇺','reels/2026-11-15-japan-vs-au2-reel.mp4'),
      ('compare-japan-nz2','Visiting Japan<br>from New Zealand? Part 2 🇳🇿','reels/2026-11-16-japan-vs-nz2-reel.mp4'),
      ('ig-shinjuku-food','Hungry in Shinjuku?<br>5 spots near the station 🍜','reels/2026-11-16-shinjuku-food-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('compare-japan-ph','Visiting Japan<br>from the Philippines? 🇵🇭','reels/2026-11-17-japan-vs-ph-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('compare-japan-my','Visiting Japan<br>from Malaysia? 🇲🇾','reels/2026-11-19-japan-vs-my-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-ginza-food','Hungry in Ginza?<br>5 spots near the station 🍱','reels/2026-11-18-ginza-food-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-howto-ticket','First ramen in Japan?<br>Ticket machine 101 🎫','reels/2026-11-21-howto-ticket-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-howto-konbini','At a Japanese konbini?<br>Know these 3 questions 🏪','reels/2026-11-22-howto-konbini-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-howto-train','Tokyo trains:<br>6 first-timer mistakes 🚇','reels/2026-11-23-howto-train-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-finds-tokyo','Only in Japan:<br>6 things visitors love 🛍️','reels/2026-11-24-finds-tokyo-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-sweet-potato','Sweet potato:<br>Japan vs the world 🍠','reels/2026-11-25-sweet-potato-reel.mp4','💬 How do you eat it? Tell me below'),
      ('ig-tokyo-booking','Tokyo trip?<br>Book these early 🎟️','reels/2026-11-26-tokyo-booking-reel.mp4','💬 Comment JAPAN · free guide in your DMs'),
      ('ig-ask-restaurant','What staff ask you #2:<br>restaurants 🍽️','reels/2026-11-27-ask-restaurant-reel-v2.mp4','➕ Follow for #3 · 💬 Comment JAPAN'),
      ('ig-ask-hotel','What staff ask you #3:<br>hotel check-in 🏨','reels/2026-11-28-ask-hotel-reel-v2.mp4','➕ Follow for #4 · 💬 Comment JAPAN'),
      ('ig-ask-drugstore','What staff ask you #4:<br>drugstores 💊','reels/2026-11-29-ask-drugstore-reel-v2.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-manners-1','6 manners mistakes<br>visitors make in Japan 🙇','reels/2026-12-03-manners-1-reel.mp4','➕ Follow for #2 · 💬 Comment JAPAN'),
      ('ig-manners-2','Shoes & photos:<br>6 easy mistakes in Japan 👟','reels/2026-12-04-manners-2-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-manners-b','Which one did<br>you get wrong? 👀','reels/2026-12-05-manners-b-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-train-a','Tokyo trains:<br>which one did you do? 😅','reels/2026-12-06-train-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-konbini-c','Konbini:<br>could you answer these? 🤔','reels/2026-12-07-konbini-c-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-resto-a','Eating out in Japan:<br>which one did you do? 😅','reels/2026-12-08-resto-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-hotel-a','Hotel check-in:<br>which one did you do? 😅','reels/2026-12-09-hotel-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-drug-a','Tax-free shopping:<br>don’t make these 😬','reels/2026-12-10-drug-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-konbini-a','Konbini in Japan:<br>which one did you do? 😅','reels/2026-12-11-konbini-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-ticket-a','First ramen in Japan?<br>Don’t do this 😬','reels/2026-12-12-ticket-a-reel.mp4','➕ Follow · 💬 Comment JAPAN'),
      ('ig-manners-a','Japan manners:<br>which one did you do? 😅','reels/2026-12-13-manners-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-book-a','Tokyo trip?<br>Don’t do this 😬','reels/2026-12-14-book-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-temple-a','Temples in Japan:<br>which one did you do? 😅','reels/2026-12-15-temple-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-street-a','Street food in Japan:<br>which one did you do? 😅','reels/2026-12-17-street-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-map-a','First time in Tokyo?<br>Don’t do this 😬','reels/2026-12-18-map-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-lights-a','Tokyo winter lights:<br>save this before you go ✨','reels/2026-12-19-lights-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-book2-a','Tokyo trip, part 2:<br>save this before you book 🎟️','reels/2026-12-20-book2-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-map2-a','First time in Tokyo?<br>Part 2: save this 🚃','reels/2026-12-21-map2-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-map3-a','First time in Tokyo?<br>Part 3: beyond Shibuya 🗺️','reels/2026-12-22-map3-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-osaka-a','Tokyo → Osaka?<br>Same name, different food 😮','reels/2026-12-23-osaka-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-views-a','First time in Tokyo? Part 4<br>Free city views 🌃','reels/2026-12-24-views-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-areas-a','First time in Tokyo? Part 5<br>What each area is for 🧭','reels/2026-12-25-areas-a-reel.mp4','🎁 Free Japan guide · link in bio'),
      ('ig-hours-a','First time in Tokyo? Part 7<br>Don’t show up at the wrong time ⏰','reels/2026-12-27-hours-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-more-a','First time in Tokyo? Part 8<br>Don’t skip these areas 🗺️','reels/2026-12-28-more-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-ic-a','First time in Tokyo? Part 9<br>Trains made easy 🚃','reels/2026-12-29-ic-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-airport-a','First time in Tokyo? Part 10<br>Airport to the city ✈️','reels/2026-12-30-airport-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-day-a','First time in Tokyo? Part 11<br>Easy day trips 🗻','reels/2026-12-31-day-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-bags-a','First time in Tokyo? Part 12<br>Luggage made easy 🧳','reels/2027-01-01-bags-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-shinkansen-a','First time in Tokyo? Part 13<br>Bullet train tips 🚄','reels/2027-01-02-shinkansen-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-cash-a','First time in Tokyo? Part 14<br>Cash & cards 💴','reels/2027-01-03-cash-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-shinjuku-a','First time in Tokyo? Part 15<br>Shinjuku Station exits 🚉','reels/2027-01-04-shinjuku-a-reel.mp4','💬 Comment JAPAN for my free guide'),
      ('ig-mixup-a','First time in Tokyo? Part 6<br>Don’t mix these up 🤔','reels/2026-12-26-mixup-a-reel.mp4','🎁 Free Japan guide · link in bio')]
if sys.argv[1:]: JOBS=[j for j in JOBS if j[0] in sys.argv[1:]]  # build only the named images
CSS=f'''@font-face{{font-family:I;src:url({F}/Inter-ExtraBold.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:I;background:transparent}}
.t{{position:absolute;left:60px;right:60px;top:70px;height:160px;display:flex;align-items:center;justify-content:center;text-align:center;color:#fff;font-size:68px;line-height:1.02;letter-spacing:-2px;text-shadow:0 4px 18px rgba(0,0,0,.7)}}
.b{{position:absolute;left:0;right:0;bottom:236px;text-align:center}}
.b span{{display:inline-block;background:#fff;color:#141B2D;font-size:40px;padding:16px 30px;border-radius:40px}}'''
with sync_playwright() as pw:
    br=pw.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1920})
    for job in JOBS:
        img,hook,out=job[:3]; cta=job[3] if len(job)>3 else '📌 Save it · 🍜 Tokyo Food Map: link in bio'
        src=R/f'assets/{img}.png'; tmp=R/'tools/_ir.html'
        tmp.write_text(f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body><div class=t>{hook}</div><div class=b><span>{cta}</span></div></body></html>')
        pg.goto(tmp.as_uri()); pg.wait_for_timeout(400); ov=R/'tools/_ir_ov.png'; pg.screenshot(path=str(ov),omit_background=True); tmp.unlink()
        # bg: blurred, darkened image filling 1080x1920; fg: image 1080 wide, slow zoom
        fc=("[0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.18[bg];"
            "[0]scale=2160:-1,zoompan=z='1+0.05*on/300':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=300:s=1080x1350:fps=30[fg];"
            "[bg]fps=30,loop=300:1:0[bgl];[bgl][fg]overlay=0:240:shortest=1[v1];[v1][1]overlay=0:0,format=yuv420p[v]")
        subprocess.run(['ffmpeg','-y','-loop','1','-t','10','-i',str(src),'-loop','1','-t','10','-i',str(ov),'-f','lavfi','-i','anullsrc=r=44100:cl=stereo',
            '-filter_complex',fc,'-map','[v]','-map','2:a','-t','10','-c:v','libx264','-profile:v','high','-crf','19','-g','60','-c:a','aac','-b:a','128k','-movflags','+faststart',str(R/out)],check=True,capture_output=True)
        subprocess.run(['ffmpeg','-v','error','-y','-ss','0.2','-i',str(R/out),'-frames:v','1','-vf','scale=360:-1',str(R/out).replace('.mp4','-f0.jpg')],check=True)
        ov.unlink(); print('ok',out)
    br.close()
