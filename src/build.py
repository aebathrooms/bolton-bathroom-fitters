from core import *

for f in ['site.js', 'site.css']: shutil.copyfile(Path('src', f), D / f)
roomdata = [dict(id=r['id'], name=names[i], area=place(i), days=days(i), pair=pairs.get(i),
    photos=[dict(src=media(i, j), mid=media(i, j).replace('.webp', f'-{variants[sizes[f"{i}-{j}"][0]][-1][0]}.webp') if variants[sizes[f"{i}-{j}"][0]] else media(i, j), alt=alt(i, j), stage=stage(i, j)) for j in range(len(r['photos']))]) for i, r in enumerate(rooms)]
(D / 'photos.js').write_text('window.rooms=' + json.dumps(roomdata, ensure_ascii=False) + ';\n', encoding='utf8')

# Counted from the job records, so it stays right as rooms are added.
def spans(kind): return sorted({int(days(i).split()[0]) for i in range(len(rooms)) if kind(i)})
fives = sum(days(i) == '5 days' for i in range(len(rooms)))
TOOK = f'Of the {len(rooms)} rooms on this site, {fives} took five days, two cloakrooms took three and one shower room took six.'
assert sorted(int(days(i).split()[0]) for i in range(len(rooms))) == [3, 3] + [5] * fives + [6], 'Reword TOOK'

FAQ = {
 'supply': ('Do you supply bathrooms as well as fit them?', 'We’re fitters rather than a shop. You choose the suite and tiles from any supplier. We buy the building materials and show you the receipts. If you don’t have a supplier in mind, we work with Clifton Trade Bathrooms on Lever Street in Bolton.'),
 'pay': ('When do I pay?', 'You pay half once the materials are bought and you can see progress, and the other half when the work is finished.'),
 'order': ('Should I order the suite before the visit?', 'Wait if you can. Adrian measures the room and checks the pipes first, so you’ll know what fits. If you’ve already ordered, have the dimensions ready for him.'),
 'suite': ('Can you fit a bathroom I’ve already bought?', 'Yes. Use whichever supplier you like. Send Adrian the product list, the dimensions and a photo of the room so he can check the fit, the pipe positions and any preparation needed.'),
 'long': ('How long will I be without a bathroom?', 'About a working week for most rooms. ' + TOOK + ' Larger jobs can take up to two weeks, particularly if we need to move the plumbing or repair walls. Adrian will talk through access to water and the toilet before work starts.'),
 'only': ('What if it’s my only toilet?', 'Tell Adrian when you book the visit. If there’s no other toilet in the house, the team refits yours at the end of each working day so you can use it overnight.'),
 'waste': ('Do you take the old suite away?', 'We arrange a skip for the old suite, tiles and rubble. You can hire your own skip instead. Agree where it can go with Adrian during the visit.'),
 'bath': ('Can I replace the bath without changing everything else?', 'It depends on the pipework and what’s behind the tiles. Adrian will check where the tray, screen and waste would sit and show you which parts of the room you can keep.'),
 'areas': ('Which areas do you cover?', 'We’re based in Bolton and visit homes in ' + ', '.join(AREAS[1:-1]) + ' and ' + AREAS[-1] + '. If you’re somewhere else nearby, send your postcode and Adrian will tell you.'),
 'free': ('Is the home visit free?', 'Yes. Adrian measures the room and goes through the layout, fittings and finishes before preparing a no-obligation quote. You don’t need to buy the suite first.'),
 'measure': ('Do I need measurements or drawings?', 'No. Adrian measures the room on the visit. A photo from the doorway and a list of what bothers you about the current layout are useful starting points.'),
 'trades': ('Who handles the plumbing and electrics?', 'Adrian and his team do the fitting and plumbing. A qualified electrician does the electrical work, such as spotlights, extractor fans and sockets.'),
 'cover': ('What does the guarantee cover?', 'AE Bathrooms and Kitchens Fitters Ltd guarantees its labour for 12 months. Ask your supplier about the separate manufacturer’s warranty on each product.'),
 'panels': ('Can I compare tiles and wall panels?', 'Yes. Tiles give you more patterns and sizes. Panels have fewer joints to clean. Ask Adrian to check your walls before you decide whether panels can go over the existing finish.'),
 'cost': ('What affects the quote?', 'The size of the room, what’s behind the old tiles, whether pipes need to move, and the finish you choose. Adrian quotes once he’s seen the room, so we don’t give estimates online.')}
if INSURED: FAQ['insured'] = ('Are you insured?', f'Yes. {ORG} is insured with Covea Insurance for £1 million. The policy runs until {INSURED_UNTIL:%d %B %Y}.')
def ask(*keys): return [FAQ[k] for k in keys if k in FAQ]

# Services by the job someone wants doing: (task line, finished photo)
TASK = {'walk-in-showers': ('Swap the bath for a shower', (11, 3)), 'bathroom-refits': ('Start again with the whole room', (8, 0)),
 'small-bathrooms': ('Make a small room work', (6, 3)), 'en-suites': ('Sort out the en-suite', (2, 4)),
 'bathroom-panels': ('Be rid of the grout', (12, 3)), 'wet-rooms': ('Have a shower with no tray', (7, 0))}
BY = {s['slug']: s for s in services}

HERO = [10, 12, 1, 11, 0]
def picker():
    items = ''.join(f'<button type="button" aria-pressed="{"true" if n == 0 else "false"}" data-case="{i}" aria-label="{names[i]}, {place(i)}">{img(i, pairs[i][1], "72px").replace(' loading="lazy"', '')}</button>' for n, i in enumerate(HERO))
    return f'<div class="picker"><p aria-live="polite" id="picked"><strong>{names[10]}</strong><span>{place(10)}, {days(10)}</span></p><div role="group" aria-label="Choose a bathroom to compare">{items}</div></div>'

def hero():
    return f'''<section class="hero"><div class="say"><h1>Bathroom fitters in Bolton</h1><p>Adrian visits and measures up for free. His Bolton team does the plumbing, tiling and fitting, and most rooms take about a week.</p><div class="acts">{visit(href="#quote")}{whats()}</div><p class="proof">“old bathroom ripped out and new bathroom fitted within 5 days” <a class="u" href="{REV}">Jonathan Atherton, Google review</a></p></div><div class="show">{pair(10, "(min-width:900px) 29vw, 50vw", True, False, True)}{picker()}</div></section>'''

def facts(link=True):
    fit = '<a href="~/fitting-your-own-suite/">we’ll fit that</a>' if link else 'we’ll fit that'
    return f'''<section class="facts" id="quick"><div class="wrap"><p>A small Bolton team, fitting since 2019. Adrian does the visit himself and it’s free. The labour is guaranteed for 12 months. If you’ve already bought your suite, {fit}.</p></div></section>'''

def some_rooms():
    big = card(8, '(min-width:900px) 44vw, 92vw', cover=2)
    return f'''<section class="some wrap" id="best"><div class="head"><h2>Rooms we’ve fitted</h2>{link("projects", "See all 14 rooms")}</div><div class="uneven">{big}{card(4)}{card(0)}</div></section>'''

def planner():
    def group(name, title, opts):
        return f'<fieldset><legend>{title}</legend><div>' + ''.join(f'<label><input type="radio" name="{name}" value="{n}"{" checked" if n == 0 else ""}><span>{t}</span></label>' for n, t in enumerate(opts)) + '</div></fieldset>'
    return f'''<section class="plan sky" id="match" hidden><div class="wrap"><h2>Find a room like yours</h2><div class="cols"><form id="planner">
{group("change", "What should change?", ["Swap the bath for a shower", "More storage", "Less to clean", "More space in a small room", "The whole look"])}
{group("stay", "What’s staying?", ["Nothing, it can all go", "The layout", "The wall tiles", "The bath"])}
{group("only", "Is it your only toilet?", ["Yes", "No"])}</form>
<div class="answer" aria-live="polite"><h3>Two we’ve done that are close</h3><div id="matches"></div><h3>What Adrian will check at yours</h3><ul id="checks"></ul><a class="btn red" id="takeplan" href="~/contact/#quote">Ask Adrian about this</a></div></div></div></section>'''

def tasks(title='What needs doing?', skip=None):
    rows = ''.join(f'<li><a href="~/{s}/">{img(*shot_, sz="150px")}<span><strong>{t}</strong><em>{BY[s]["name"]}</em></span><p>{esc(BY[s]["teaser"])}</p></a></li>' for s, (t, shot_) in TASK.items() if s != skip)
    return f'<section class="tasks wrap"><h2>{title}</h2><ul>{rows}</ul></section>'

WEEK = [('Day 1', 'Old bathroom out, waste cleared, plumbing started. Your water goes back on.'),
 ('Day 2', 'Plumbing finished. We start on the walls, floor and ceiling.'),
 ('Day 3', 'Preparation and waterproofing done. The first tiles or panels go up.'),
 ('Day 4', 'Tiles or panels finished, ready for the new suite.'),
 ('Day 5', 'Suite fitted, joints sealed, finishing touches.')]
def week():
    strip = ''.join(f'<a href="~/{media(4, j)}" data-room="{rooms[4]["id"]}" data-photo="{j}">{img(4, j, "(min-width:900px) 24vw, 62vw")}</a>' for j in (1, 2, 3, 0))
    return f'''<section class="week"><div class="wrap"><h2>What a typical week looks like</h2><p class="lede">The photos are one Bolton shower room, done in five days. The steps below are how an average job runs. Bigger ones take longer, and Adrian will tell you if yours is one of them.</p></div><div class="strip" tabindex="0" role="group" aria-label="Photos of one Bolton shower room, from bare brick to finished">{strip}</div><div class="wrap"><ol>{"".join(f"<li><h3>{d}</h3><p>{t}</p></li>" for d, t in WEEK)}</ol><p class="note">No second toilet? We refit yours each evening so you can use it overnight.</p></div></section>'''

QUOTE = '“Fantastic company to use, Adrian is easy to deal with, nothing is too much trouble, old bathroom ripped out and new bathroom fitted within 5 days. Absolutely love my new bathroom, fantastic workmanship, highly recommended”'
def review():
    return f'<figure class="said"><blockquote>{QUOTE}</blockquote><figcaption>Jonathan Atherton, <a class="u" href="{REV}">Google review</a> of AE Bathrooms</figcaption></figure>'
def said(text, who): return f'<figure class="said small"><blockquote>“{text}”</blockquote><figcaption>{who}, customer of AE Bathrooms</figcaption></figure>'
def more_reviews():
    return '<section class="wrap voices" aria-label="More reviews">' + said('Tiles cut and placed beautifully, and also hoovered and cleaned up before leaving at the end of each day.', 'Bunnies NorthWest') + said('Adrian and his team did a complete bathroom refurbishment. They were punctual, professional, courteous, knowledgeable and highly skilled. I would recommend them completely.', 'Anne Hampson') + '</section>'
def table(caption, heads, rows):
    return f'<div class="wrap compare"><table><caption>{caption}</caption><thead><tr>{"".join(f"<th scope=col>{h}</th>" for h in heads)}</tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{x[0]}</th>' + ''.join(f'<td data-label="{h}">{c}</td>' for h, c in zip(heads[1:], x[1:])) + '</tr>' for x in rows) + '</tbody></table></div>'
def adrian():
    return f'''<section class="adrian wrap cols" id="quality"><div><h2>You’ll deal with Adrian</h2><p>The number on this page is Adrian Ivanov’s. He comes to your house, measures the room, looks at the pipes and tells you what he’d do.</p><p>He runs {ORG} from Bolton, and he and his team do the fitting and the plumbing. A qualified electrician does the electrics.</p>{link("about", "More about the team")}</div>{review()}</section>{more_reviews()}'''

def form(tag='h2', title='Tell Adrian about your bathroom', bare=False):
    who = f'<p class="who">Bolton Bathroom Fitters is run by {ORG}, company number 11965776.</p>' if tag == 'h1' else ''
    opts = ''.join(f'<option>{s["name"]}</option>' for s in services)
    side = f'''<div class="talk"><{tag}>{title}</{tag}><ol class="next"><li>Adrian rings you to arrange a time.</li><li>He visits, measures up and checks the pipes and walls. It’s free.</li><li>You get a quote, with no obligation.</li></ol><p>Rather talk now? Every day, 8am to 6pm.</p><div class="ways">{phone()}{whats()}<a class="u" href="mailto:{EMAIL}">Email instead</a></div>{who}</div>'''
    return f'''{"" if bare else '<section class="ask sky" id="quote"><div class="wrap cols" id="freeQ">' + side}<form id="enquiry" action="/api/enquiry" method="post"><h2>Request a free visit</h2><p id="demo" hidden>Preview only. Try the form if you like, nothing gets sent.</p>
<label>What are you planning?<span class="select"><select name="service"><option>Help me decide</option>{opts}</select>{ic("down")}</span></label>
<div class="row"><label>Your name<input name="name" autocomplete="name" required minlength="2" maxlength="80"></label><label>Phone number<input type="tel" name="phone" autocomplete="tel" maxlength="24" required></label></div>
<label>Town or postcode<input autocomplete="postal-code" name="area" maxlength="80" required></label>
<label><span>What would you like to change? <small>Optional</small></span><textarea name="message" rows="3" maxlength="1200"></textarea></label>
<input name="website" type="text" autocomplete="off" tabindex="-1" aria-hidden="true" hidden>
<button type="submit" class="btn red" disabled>Request my free visit</button><p class="agree">Adrian only uses this to reply about your bathroom. <a class="u" href="~/privacy/">Privacy notice</a></p><p class="status" role="status"></p><noscript>The form needs JavaScript. Please call Adrian on 07707 768 330 or send an email instead.</noscript></form>{"" if bare else "</div></section>"}'''

def crumbs(*parts): return '<nav class="crumbs" aria-label="Breadcrumb">' + ''.join(f'<a href="~/{s}/">{t}</a>' for s, t in parts) + '</nav>'
def head(h, deck, nav='', extra=''): return f'<section class="top"><div class="wrap">{nav}<h1>{esc(h)}</h1><p>{esc(deck)}</p>{extra}</div></section>'
def lead(h, deck, i, nav, acts, single=None, note=''):
    pic = shot(*single, sz='(min-width:900px) 50vw, 100vw', note=note).replace('loading="lazy" decoding="async"', 'fetchpriority="high"') if single else pair(i, high=True)
    return f'<section class="hero inner"><div class="say">{nav}<h1>{esc(h)}</h1><p>{esc(deck)}</p>{acts}</div><div class="show">{pic}</div></section>'
def body_rows(sections, pics, note=''):
    out = ''
    for s, p in zip(sections, pics):
        figs = ''.join(shot(*x, note=note) for x in p)
        out += f'<section class="tell{" two-up" if len(p) > 1 else ""}{" plain" if not p else ""}"><div><h2>{esc(s["heading"])}</h2><p>{esc(s["body"])}</p></div>{f"<div class=figs>{figs}</div>" if figs else ""}</section>'
    return f'<div class="wrap tells">{out}</div>'
def related(ids, title): return f'<section class="wrap some"><div class="head"><h2>{title}</h2>{link("projects", "See all 14 rooms")}</div><div class="grid">{"".join(card(i, cover=0 if i == 7 else None) for i in ids)}</div></section>'

# ---------- Home and listings
render('', 'Bathroom Fitters in Bolton | Real Refits by AE Bathrooms', 'See bathroom refits in Bolton, compare before and after photos and arrange a free home visit with Adrian. We fit customer-supplied suites, showers and wet rooms.',
    hero() + facts() + some_rooms() + planner() + tasks() + week() + adrian() + faq(ask('supply', 'long', 'only', 'pay', 'areas', 'cost'), wash=False) + form())

order = [10, 11, 12, 4, 8, 0, 3, 13, 1, 2, 6, 9, 7, 5]
chips = ''.join(f'<button type="button" aria-pressed="{"true" if not n else "false"}" data-filter="{s}">{s}</button>' for n, s in enumerate(['All rooms', BATH, SHOWER, SMALL]))
areas = ''.join(f'<option>{s}</option>' for s in ['All areas', 'Bolton', 'Bromley Cross', 'Westhoughton', 'Walkden', 'Salford'])
render('projects', 'Bathroom Projects in Bolton | Before & After Photos', 'Look through 14 local refits by AE. Filter by area and room, compare before and after photos and see how long each fit took.',
    head('Find a room like yours', 'Fourteen bathrooms, shower rooms and cloakrooms Adrian’s team has fitted. The days are what each job actually took.')
    + f'<section class="wrap gallery" aria-label="Project gallery"><div class="filters"><div class="chips" role="group" aria-label="Filter by room">{chips}</div><label class="select"><select aria-label="Filter by area">{areas}</select>{ic("down")}</label><p class="total" role="status">14 rooms</p><button type="button" class="reset u" hidden>Clear filters</button></div><div class="grid">{"".join(card(i, h="h2") for i in order)}</div></section>' + closing('Seen one you like?', 'Tell Adrian which. He’ll check what would work in yours.'))
render('services', 'Bathroom Fitting Services in Bolton | AE Bathrooms', 'Explore the fitting work Adrian’s team does in Bolton, from small cloakrooms and en-suites to complete renovations, walk-in showers and wet rooms.',
    head('Which job is yours?', 'Come to us with a suite you’ve already bought, or just a room that annoys you. We’ll check what fits before you commit to anything.')
    + tasks('Six kinds of job') + planner() + faq(ask('supply', 'bath', 'panels'), wash=False) + closing(), pic=(8, 0))

# ---------- Services: pair room, heading, photos per section, related rooms
SERVICE = {
 'bathroom-refits': (5, 'Full bathroom refits in Bolton', [[(3, 0)], [(4, 2)], [(9, 1)]], [3, 8, 12]),
 'walk-in-showers': (10, 'Walk-in showers and bath conversions in Bolton', [[(10, 4)], [(13, 4)], [(1, 2), (1, 0)]], [11, 13, 1]),
 'small-bathrooms': (0, 'Small bathrooms and cloakrooms', [[(0, 5)], [(6, 3)], [(12, 3)]], [0, 6, 2]),
 'en-suites': (2, 'En-suite bathroom fitting', [[(2, 0)], [(2, 4)], [(5, 3)]], [2, 0, 5]),
 'wet-rooms': (7, 'Wet room fitting in Bolton', [[(7, 0)], [(4, 2)], [(11, 3)]], [7, 13, 10]),
 'bathroom-panels': (12, 'uPVC bathroom wall panels', [[(12, 2)], [(12, 3)], [(8, 1)]], [12, 8, 3])}
def span(kind):
    d = spans(lambda i: kinds[i] == kind and i != 2)
    return f'{d[0]} days' if len(d) == 1 else f'{d[0]} to {d[-1]} days'
def many(kind): return str(sum(kinds[i] == kind and i != 2 for i in range(len(rooms))))
TABLES = {
 'bathroom-refits': table(f'How long our {len(rooms)} jobs took', ['Room', 'Jobs', 'Time on site'], [('Shower room', many(SHOWER), span(SHOWER)), ('Bathroom with a bath', many(BATH), span(BATH)), ('En-suite', '1', days(2)), ('Downstairs cloakroom', many(SMALL), span(SMALL))]),
 'wet-rooms': table('Wet room or walk-in shower?', ['', 'Wet room', 'Walk-in shower with a tray'], [('Floor', 'Slopes to a drain. No tray.', 'A tray takes the water.'), ('Waterproofing', 'The whole floor and the walls', 'The shower area'), ('Getting in', 'Can be level, if the floor and drainage allow it', 'Usually a small step, depending on the tray'), ('Worth choosing when', 'You want a level entrance and the floor can be sloped', 'The floor can’t be sloped, or you want the rest of the room to stay drier')]),
 'bathroom-panels': table('Panels or tiles?', ['', 'uPVC panels', 'Tiles'], [('Cleaning', 'Wipe down. Very few joints.', 'Grout lines need more cleaning'), ('Choice', 'Several finishes, with a smooth look', 'A wide choice of sizes, colours and patterns'), ('Over old tiles', 'Often possible if the wall is sound', 'We prepare and waterproof the wall first'), ('Typical time', '4 to 5 working days', 'About 5 working days')])}
for s in services:
    slug = s['slug']; i, h, pics, rel = SERVICE[slug]
    wet = slug == 'wet-rooms'
    acts = f'<div class="acts">{visit()}{whats()}</div>'
    body = lead(h, s['deck'], i, crumbs(('services', 'Services')), acts, (7, 2) if wet else None, 'A walk-in shower with a tray, the usual alternative to a wet room. ' if wet else '')
    body += body_rows(s['sections'], pics) + TABLES.get(slug, '') + related(rel, 'Walk-in showers, to compare' if wet else 'Jobs like this') + faq(s['faq'], 'Worth knowing') + closing()
    render(slug, s['title'], s['description'], body.replace('~/contact/#quote', f'~/contact/?service={slug}#quote'), pic=(i, covers[i]), service=s['name'], questions=True)

# ---------- Customer-supplied suites
BUY = [('The room', 'Measure wall to wall at the height the bath or tray will sit. Older walls are rarely straight.'), ('The door', 'Open it fully. Check it clears the basin and any drawers.'),
 ('The toilet waste', 'See whether it leaves through the wall or the floor, and how far out it sits.'), ('Water pressure', 'Some showers and taps need more pressure than others. The product page gives the minimum.'),
 ('The walls', 'Heavy or wall-hung pieces need something solid behind them. Tell Adrian before you order one.'), ('The shower waste', 'Its position decides which trays will work. This is the one most worth checking with Adrian first.')]
render('fitting-your-own-suite', 'Fitting a Bathroom Suite You’ve Bought | Bolton Fitters', 'Already bought your bathroom, or about to? Adrian’s Bolton team fits suites from any supplier. Six things to check before you order.',
    lead('We’ll fit the bathroom you’ve bought', 'Buy your suite, taps and tiles wherever you like. Adrian checks the sizes against your room, and his team does the plumbing, tiling and fitting.', 3, crumbs(('services', 'Services')), f'<div class="acts">{visit()}{whats(wa("Hi Adrian, could you fit a bathroom suite I’m buying myself?"))}</div>', (3, 0))
    + '<div class="wrap about"><div class="read"><h2>Six things to check before you order</h2><dl class="checks">' + ''.join(f'<div><dt>{a}</dt><dd>{b_}</dd></div>' for a, b_ in BUY) + '</dl><h2>Who buys what</h2><p>You buy the parts you’ll see: the suite, taps, shower, tiles or panels and furniture. We buy the building materials, such as plasterboard and pipework, and show you the receipts.</p><h2>When it’s delivered</h2><p>Open the boxes and check everything against the order before the start date. A cracked basin is easy to swap while the old bathroom is still in. It’s much harder on day three.</p></div><aside>' + said('Adrian even picked up some of the order for us. Great job all round and very happy with the finished work.', 'James Marsland') + '</aside></div>'
    + related([3, 8, 9], 'Bathrooms we’ve fitted') + faq(ask('order', 'supply', 'cover', 'pay'), 'Worth knowing') + closing(), pic=(3, 0), questions=True)

# ---------- Case studies
STORY = {10: ('walk-in-showers', [[(10, 3), (10, 1)], [(10, 4)], [(10, 5)]]), 11: ('walk-in-showers', [[(11, 2)], [(11, 3)], []]),
 12: ('bathroom-panels', [[], [(12, 2)], [(12, 3)]]), 4: ('bathroom-refits', [[(4, 3)], [(4, 2)], [(4, 4)]]),
 0: ('small-bathrooms', [[(0, 2), (0, 3)], [(0, 5)], [(0, 4)]])}
ring = [10, 11, 12, 4, 0]
for n, i in enumerate(ring):
    s = stories[i]; svc, pics = STORY[i]; nxt = ring[(n + 1) % len(ring)]
    facts_ = f'<dl><div><dt>Where</dt><dd>{place(i)}</dd></div><div><dt>How long</dt><dd>{days(i)}</dd></div><div><dt>Type of job</dt><dd>{link(svc, BY[svc]["name"])}</dd></div></dl>'
    body = lead(s['title'], s['deck'], i, crumbs(('projects', 'Our work')), facts_) + body_rows(s['sections'], pics)
    body += f'<div class="wrap onward"><a href="~/projects/{stories[nxt]["slug"]}/">{img(nxt, None, "160px")}<span>Next job<strong>{esc(stories[nxt]["title"])}</strong></span></a></div>' + closing('Planning something similar?', 'Tell Adrian which part of this room you like. He’ll check what works in yours.', i)
    render('projects/' + s['slug'], s['title'] + ' | AE', s['description'], body, pic=(i, covers[i]), article=s)

# ---------- About, FAQs, contact, paid page, privacy, 404
ins = f'<p>Insured with Covea Insurance for £1 million, until {INSURED_UNTIL:%d %B %Y}</p>' if INSURED else ''
render('about', 'Meet Adrian Ivanov | Bolton Bathroom Fitters', 'Meet the Bolton team at AE Bathrooms and Kitchens Fitters Ltd. Learn who visits your home, who fits the bathroom and what the labour guarantee covers.',
    head('Who’s coming to your house?', f'Adrian Ivanov. He runs {ORG}, does the visits himself, and works on site with his team.')
    + f'''<div class="wrap about"><div class="read"><h2>In construction since 2012</h2><p>Adrian has worked in construction since 2012, and the company has been fitting bathrooms since 2019. In November 2020 he was awarded the ProQual Level 4 NVQ Diploma in Construction Site Supervision (Construction) – Building and Civil Engineering.</p><p><a class="u" href="{AEROOT}about-adrian">See the certificate on AE’s main site</a></p><h2>Who does what</h2><p>Adrian and his small team do the fitting and the plumbing. A qualified electrician does the lights, fans and sockets. If this is your only bathroom, say so at the visit so we can plan the toilet around you.</p><h2>Buying the bathroom</h2><p>We work with Clifton Trade Bathrooms in Bolton, and we’re just as happy fitting a suite from somewhere else. We buy the building materials and show you the receipts.</p><h2>Where we work</h2><p>We’re based in Bolton. We also visit homes in {', '.join(AREAS[1:-1])} and {AREAS[-1]}. Ask Adrian if you’re not sure he covers your postcode.</p><p>{link("projects", "Look round the rooms")}</p></div><aside><img src="~/media/ae.png" width="160" height="160" alt="AE Bathrooms and Kitchens Fitters Ltd shield logo" loading="lazy"><p><strong>{ORG}</strong><br>Company number 11965776</p><p>12-month guarantee on labour</p>{ins}<p><a class="u" href="https://find-and-update.company-information.service.gov.uk/company/11965776">Companies House record</a></p></aside></div><div class="wrap solo">{review()}</div>''' + closing(), pic=(1, 7))
render('faqs', 'Bathroom Fitting FAQs | Preparing for a Refit in Bolton', 'Find out who supplies your fittings, what happens to your only toilet, how waste is removed and what to prepare for Adrian’s visit.',
    head('Before the first tile comes off', 'Living through it, buying the bits, and what happens when Adrian comes round.')
    + faq(ask('free', 'measure', 'areas', 'cost', 'pay'), 'The visit', False) + faq(ask('long', 'only', 'waste', 'trades'), 'The work', False, True) + faq(ask('supply', 'suite', 'order', 'cover', 'insured', 'bath', 'panels'), 'Fittings and guarantee', False) + closing(), pic=(4, 4), questions=True)
render('contact', 'Request a Free Bathroom Quote in Bolton | Contact Adrian', 'Arrange a free home visit in Bolton. Call Adrian on 07707 768 330, send photos by WhatsApp or leave your details for a call back.',
    form('h1') + faq(ask('free', 'measure', 'areas', 'cost')))
render('quote', 'Bathroom Fitters Bolton | Request a Free Quote', 'Arrange a visit with Adrian and see examples of our bathroom installations in Bolton.',
    f'''<section class="ask paid" id="quote"><div class="wrap cols" id="freeQ"><div class="talk"><h1>Bathroom fitters in Bolton</h1><p>Adrian will ring you, come and measure up, and give you a free, no-obligation quote. We’ll fit a suite you’ve already bought, too.</p><div class="ways">{phone()}{whats()}</div>{pair(10)}</div>{form(bare=True)}</div></section>''' + facts(False)
    + f'<section class="some wrap" id="best"><div class="head"><h2>Fitted in Bolton</h2></div><div class="grid">{"".join(card(i) for i in (12, 11, 4))}</div></section>' + adrian() + faq(ask('suite', 'long', 'only', 'pay', 'insured', 'cost'), more=False)
    + f'<section class="closing"><div class="wrap"><div><h2>Ready when you are</h2><p>Every day, 8am to 6pm.</p></div><div class="acts">{visit(href="#quote")}{whats()}</div></div></section>', private=True)
render('privacy', 'Privacy notice | Bolton Bathroom Fitters', 'How AE Bathrooms and Kitchens Fitters Ltd handles details you give us when asking about a bathroom.',
    head('Privacy notice', 'How we use your information when you get in touch.') + f'''<div class="wrap about"><div class="read"><h2>Who handles your details</h2><p>{ORG}, 17 Duddon Avenue, Bolton, England, BL2 5EZ, company number 11965776, is the data controller. Contact Adrian at <a class="u" href="mailto:{EMAIL}">{EMAIL}</a> or call 07707 768 330.</p><h2>Your enquiry</h2><p>We use the details you give us, including your name, phone number, area, service choice and optional message, to reply, arrange a visit and provide a quote. We use them because you’ve asked us to take steps towards a possible contract. If you hire us, we also use the details needed to do the work and meet our legal obligations.</p><h2>Who processes the information</h2><p>Our website host handles technical requests. On the live site, Web3Forms processes form messages for delivery to our business Gmail inbox. If you choose WhatsApp, Meta processes that conversation. Providers may process data outside the UK. We don’t sell your information or sign you up for marketing.</p><h2>Retention and your choices</h2><p>We delete enquiries that don’t lead to work after 12 months. Where we undertake work, we usually keep the necessary records for up to six years for accounts, guarantees and legal duties. Contact us if you wish to ask for a copy or correction, request deletion or restriction, or object to processing. You can also contact the <a class="u" href="https://ico.org.uk/">Information Commissioner’s Office</a>.</p><h2 id="cookies-used">Cookies</h2><p>We ask before using any that aren’t essential. If you say yes, Google Tag Manager loads Google Ads tags. They set cookies that show us when an advert led to an enquiry or a phone call, and the phone number on the page may change to a Google forwarding number. If you say no, those tags don’t load. We remember your answer in your browser, and you can change it with “Cookie choices” at the bottom of any page. The gallery and room finder don’t use cookies. External services such as Google and WhatsApp have their own privacy policies when you follow their links.</p></div></div>''')
render('404', 'Page not found | Bolton Bathroom Fitters', 'Return to the Bolton Bathroom Fitters homepage.',
    head('That page isn’t here', 'It may have moved. The rooms and the contact details are a click away.', extra=f'<div class="acts">{btn("~/projects/", "See the rooms", "red")}{btn("~/", "Go to the homepage", "line")}</div>'), private=True)
# Apache hosting only. Other hosts ignore this file.
(D / '.htaccess').write_text('''ErrorDocument 404 /404.html
DirectoryIndex index.html
Options -Indexes
RewriteEngine On
RewriteCond %{HTTPS} !=on [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^(?!\\.well-known/)(.*)$ https://boltonbathroomfitters.uk/$1 [R=301,L]
<IfModule mod_headers.c>
Header set X-Content-Type-Options "nosniff"
Header set Referrer-Policy "strict-origin-when-cross-origin"
<FilesMatch "\\.(webp|woff2|png|svg)$">
Header set Cache-Control "public, max-age=2592000"
</FilesMatch>
<FilesMatch "\\.(html|css|js)$">
Header set Cache-Control "no-cache"
</FilesMatch>
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript image/svg+xml application/xml text/plain
</IfModule>
''')
(D / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + URL + 'sitemap.xml\n')
def pics(a):
    h = (D / a.removeprefix(URL) / 'index.html').read_text(encoding='utf8')
    return ''.join(f'<image:image><image:loc>{URL}{m}</image:loc></image:image>' for m in dict.fromkeys(re.findall(r'(media/[\w-]+\.webp) \d+w"', h)))
(D / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + ''.join(f'<url><loc>{a}</loc><lastmod>{UPDATED}</lastmod>{pics(a)}</url>\n' for a in pages) + '</urlset>\n')
(D / 'llms.txt').write_text(f'''# Bolton Bathroom Fitters

> Bathroom fitters in Bolton, Greater Manchester. Adrian Ivanov visits, measures and quotes for free. His team does the plumbing, tiling and fitting. Run by {ORG}, company number 11965776, fitting since 2019.

- Phone and WhatsApp: 07707 768 330, every day 8am to 6pm
- Areas: {', '.join(AREAS)}
- Time: about a working week. {TOOK}
- Suites: fits bathrooms bought from any supplier
- Guarantee: 12 months on labour
- Prices: quoted after a free home visit, not published online

## Services
''' + ''.join(f'- [{s["name"]}]({URL}{s["slug"]}/): {s["teaser"]}\n' for s in services) + f'- [Fitting your own suite]({URL}fitting-your-own-suite/): what to check before ordering\n\n## Finished jobs\n' + ''.join(f'- [{s["title"]}]({URL}projects/{s["slug"]}/): {place(i)}, {days(i)}\n' for i, s in stories.items()) + f'\n## About\n- [Adrian and the team]({URL}about/)\n- [Questions answered]({URL}faqs/)\n- [Request a visit]({URL}contact/)\n', encoding='utf8')
print('Indexable:', len(pages))
