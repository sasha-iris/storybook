import json, os
D = '/Users/oleksandramelnyk/experiments/mammoet/discovery/competitor_analysis/figjam'
def load(n): return json.load(open(os.path.join(D, n), encoding='utf-8'))
def save(n, o): open(os.path.join(D, n), 'w', encoding='utf-8').write(json.dumps(o, ensure_ascii=False, indent=1))

S1 = 'Session 1, 26 Oct'
BR = 'Bram, 28 Oct'

# ---------------- personas_v2.json ----------------
P = load('personas_v2.json')
P['sources']['docs'].insert(3, {"t": "Working session 1, 26 Oct: recording and transcript", "url": "https://app.bluedothq.com/preview/6adf6bcf0c1a92d3007e19f3"})
P['sources']['docs'].insert(4, {"t": "Used Equipment session, 28 Oct: recording and transcript", "url": "https://app.bluedothq.com/preview/6ae1f2a08b651a75fb0c2470"})
pp = {p['key']: p for p in P['personas']}

def setf(p, key, val, src):
    for f in p['fields']:
        if f[0] == key:
            f[1:] = [val, src]
            break
    else:
        p['fields'].append([key, val, src])
    p.setdefault('chg2_fields', [])
    if key not in p['chg2_fields']:
        p['chg2_fields'].append(key)

pi = pp['pieter']
setf(pi, 'Role', 'Lead project engineer at an EPC contractor, yard, equipment maker or grid operator. Staff from many other departments on the project also get in touch.', 'CLIENT · Patricia, 26 Oct')
setf(pi, 'Markets', 'North America and Canada, South America, Middle East, Europe, Japan, Singapore, Australia. Growth sectors: power, nuclear, wind, civil.', 'CLIENT · Justin, 26 Oct')
setf(pi, 'Entry points', 'Often worked with Mammoet before, but buyer teams change and get younger. Some only want information, or click through from LinkedIn. Mammoet has to be easy to find, also through AI tools.', 'CLIENT · Justin, 26 Oct')
setf(pi, 'Risk', 'Sales colleagues expect clients to call and invest little in new relationships. Local visitors find the site too big and call a local rival instead.', 'CLIENT · Patricia and Justin, 26 Oct')

da = pp['dana']
setf(da, 'Path', 'Two groups. Short hires from hours to weeks, often repeated. And big energy clients, such as Shell at a refinery, on 3 to 5 year contracts with 20 to 30 cranes and an on-site office, with a longer lead time.', 'CLIENT · Justin, 26 Oct')
setf(da, 'Markets', 'Only where Mammoet rents cranes: Canada West, Canada Eastern, Netherlands, Belgium, Germany, Saudi Arabia, Denmark, Australia. No crane rental in the USA, only projects.', 'CLIENT · Justin, 26 Oct')
setf(da, 'Decides with', 'In a team, not alone.', 'CLIENT · Patricia, 26 Oct')
setf(da, 'Entry points', 'Most customers phone a contact they know. New customers should find Mammoet online and call.', 'CLIENT · ' + S1)
da['value'] = 'Brings crane rental work, a growing part of Mammoet. Rental revenue and profit both went up in 2025. Priority rental markets are Canada West and East, and the Netherlands and Belgium, where refineries now need fewer cranes.'
da['value_src'] = 'SHV annual report 2025; mammoet.com/crane-rental, checked 22 Oct; ' + S1
da['chg2_fields'].append('Value for Mammoet')
da['about'][2] = da['about'][2].replace('Rental exists in seven markets only', 'Rental exists in eight markets only')

om = pp['omar']
setf(om, 'Role', 'Owner or buyer at a smaller crane company, or a trader or dealer who buys to resell. Mostly in Europe: Poland, Spain, Greece.', 'CLIENT · Patricia, 26 Oct; ' + BR)
setf(om, 'Buys', "Cranes, trucks and trailers from Mammoet's fleet, mostly 8 to 16 years old.", 'CLIENT · ' + BR)
setf(om, 'Path', 'Gets stock alerts 48 hours before the website, then comes back for weeks while he hunts for a machine.', 'CLIENT · ' + BR)
setf(om, 'Markets', 'Buys worldwide. Machines stand in 80 locations in 40 countries, such as Canada, the Netherlands, Belgium, Germany, Saudi Arabia and Australia. Price requests come from India, Canada, the USA, Australia, the UK and more. Used equipment is little known in Canada, the USA and Australia.', 'CLIENT · Justin, 26 Oct; ' + BR + '; CHECKED · form exports, 27 Oct')
setf(om, 'Entry points', 'Stock alerts, the used equipment website, and ads by product and region. A marketplace brings many leads. Search is mostly Google, about 35%, and much of the rest Bing. Few come from mammoet.com.', 'CLIENT · ' + BR)
setf(om, 'Needs', 'Machines by category and capacity range, not by brand. Then location, condition and a price before he calls. Location decides: shipping can cost as much as the machine, and some machines cannot be sold to some countries.', 'CLIENT · Patricia, 26 Oct; ' + BR)
setf(om, 'Desired action', 'Request a price or an inspection of a specific machine, so the used equipment team can make an offer.', 'CLIENT · ' + BR)
om['tagline'] = 'Buys the machines Mammoet retires. Where they stand decides the deal.'
om['value'] = "Buys the machines Mammoet stops using after more than 10 years. This keeps Mammoet's own fleet new. Crane rental and project clients buy used equipment too."
om['value_src'] = 'Justin at kickoff, 42:39; ' + BR
om['chg2_fields'].append('Value for Mammoet')
om['about'] = ['Omar looks by category and capacity: a 150 t crane means anything from 130 to 200 t. He wants to know where the machine stands, its condition and a price before he calls, because shipping can cost as much as the machine. Older buyers often click the phone number.']
om['devices'] = 'Not measured yet: analytics from 3 Nov. Our estimate: mixed, with repeat visits while he hunts for a machine.'
om['note'] = 'Updated with the Used Equipment team (Bram, Patricia) on 28 Oct.'
pr = om['problems']
pr[0]['isrc'] = "Patricia's deck, p. 23; IA hypothesis H6; CLIENT: Bram and Patricia, 28 Oct"
pr[1]['improve'] = 'Region first, by the big Mammoet regions: about 3 machines from his region, then the rest, so no lead is missed. Location on every card.'
pr[1]['isrc'] = 'CLIENT: ' + BR + "; Patricia's deck"
pr[1]['chg2'] = True
pr[2]['improve'] = 'A short price request, filled in with the machine. He adds his company name and an email or phone. One clear button on every card and machine page.'
pr[2]['isrc'] = 'CLIENT: ' + BR
pr[2]['chg2'] = True
pr[3]['improve'] = 'Location and price on the card, details behind a click. A clear status on every machine and one price format.'
pr[3]['isrc'] = 'CLIENT: ' + BR + '; pattern: Barnhart shows prices on 65 of 85 units'
pr[3]['chg2'] = True

cl = pp['claire']
setf(cl, 'Needs', 'Dated facts she can cite: ownership, governance, safety and ESG figures, and sustainability (called Environment on the site today).', 'CLIENT · ' + S1)
setf(cl, 'Desired action', 'Find dated facts and download a report without contacting Mammoet. For a question, a simple investor relations email address.', 'CLIENT · ' + S1)
cl['value'] = 'Checks Mammoet\'s facts before investing, lending or partnering. Investors know Mammoet from headline projects and see it as hit or miss. The site should show a stable company: steady crane rental income, long contracts, project work in many sectors and regions. Today nothing online is for investors.'
cl['value_src'] = "Patricia's deck; Patricia at kickoff 41:46; Justin and Patricia, 26 Oct"
cl['chg2_fields'].append('Value for Mammoet')
cl['note'] = 'Updated with Justin and Patricia on 26 Oct.'
save('personas_v2.json', P)

# ---------------- journeys.json ----------------
J = load('journeys.json')
jj = {j['key']: j for j in J['journeys']}
def mark(st, *keys):
    st.setdefault('chg2', [])
    for k in keys:
        if k not in st['chg2']:
            st['chg2'].append(k)

d = {s['stage']: s for s in jj['dana']['stages']}
s = d['Search']; s['doing'] = ['A new customer searches crane rental plus her country or city. Most customers phone a contact they know.', 'CLIENT', "Patricia's deck, p. 5; " + S1]; mark(s, 'doing')
s = d['Navigate the site']; s['proposal_src'] = 'CLIENT, Patricia, 26 Oct: yes to rental in the main menu'; mark(s, 'proposal')
s = d['Check it is local']
s['today'] = ['Branch phones start halfway down. No location filter, no regional language, no cranes shown per location. The page lists the USA, where Mammoet rents no cranes.', 'CHECKED', "mammoet.com/crane-rental, 22 Oct; Patricia's deck, p. 5; Justin, 26 Oct"]
s['proposal'] = 'One crane rental page for the eight rental markets: she picks her market, or we suggest it from her location. It shows the nearest branch and its phone.'
s['backstage'] = ['Rental markets: Canada West, Canada Eastern, Netherlands, Belgium, Germany, Saudi Arabia, Denmark, Australia. No crane rental in the USA. Countries without an office, such as Finland, Hungary and Romania, go to the Dutch office.', 'CLIENT', S1]
mark(s, 'today', 'proposal', 'backstage')
s = d['Evaluate']; s['backstage'] = ['Crane availability per market is wanted this year; Patricia checks if it fits the first release. The Benelux crane configurator is out of the main scope for now.', 'CLIENT', "Patricia's deck, p. 6; " + S1]; mark(s, 'backstage')
s = d['Contact']; s['doing'] = ['Most customers phone a contact they know. Others click Send an email for her country.', 'CLIENT', "Patricia's deck, p. 5; " + S1]; mark(s, 'doing')

o = jj['omar']
o['scenario'] = "Looks for an 8 to 16 year old crane, truck or trailer from Mammoet's fleet. Where it stands decides the deal."
o['scenario_src'] = 'Justin at the kickoff, 42:39; ' + BR
o.pop('draft', None)
o['moment'] = 'The moment he sees the machine is on another continent. Today that happens too late.'
d = {s['stage']: s for s in o['stages']}
s = d['Search']
s['touch'] = ['Stock alerts first, 48 hours before the website. Then Google and Bing, ads by product and region, and a marketplace that brings many leads. Few come from mammoet.com.', 'CLIENT', BR]
s['proposal'] = 'On mammoet.com: Used equipment in the Equipment menu and the top bar, marked as a separate site, and the used equipment block higher on the Equipment page.'
s['proposal_src'] = 'CLIENT, Bram and Patricia, 28 Oct'
mark(s, 'touch', 'proposal')
s = d['Navigate the site']
s['touch'] = ['Categories, then a capacity range: a 150 t crane means 130 to 200 t. Not by brand or model.', 'CLIENT', "Patricia's deck, p. 17; " + BR]
s['today'] = ['Clicks a category, then a model. The site language is not set by his region. Search fails on a model typed with a space, such as LTM 1090.', 'CLIENT', "Patricia's deck, p. 17; " + BR]
s['proposal'] = 'Language and region suggested from his location. He can change it.'
s['proposal_src'] = 'CLIENT, ' + BR
mark(s, 'touch', 'today', 'proposal')
s = d['Check it is local']
s['proposal'] = 'Region first, by the big Mammoet regions: about 3 machines from his region, then the rest, so no lead is missed. Location on every card.'
s['proposal_src'] = 'CLIENT, ' + BR
mark(s, 'proposal')
s = d['Evaluate']
s['proposal'] = 'Location and price on the card, details behind a click. A clear status on every machine, one price format and a tech sheet.'
s['proposal_src'] = 'CLIENT, ' + BR
mark(s, 'proposal')
s = d['Contact']
s['touch'] = ['Request a Quote form, or the phone number: older buyers often call.', 'CLIENT', "Patricia's deck, p. 17; " + BR]
s['proposal'] = 'A short form, filled in with the machine. He adds his company name and an email or phone. One clear price request on every card and machine page.'
s['proposal_src'] = 'CLIENT, ' + BR
mark(s, 'touch', 'proposal')
s = d['After contact']
s['touch'] = ['Email or call from the used equipment team', 'CLIENT', BR]
s['today'] = ['The team replies well within 24 hours and logs the request in the CRM. It follows up after 24 hours or later. Every buyer passes a compliance check: financial, geopolitical and tariffs.', 'CLIENT', BR]
s['proposal'] = 'Confirm the request on screen and say when the team will reply.'
mark(s, 'touch', 'today', 'proposal')
save('journeys.json', J)

# ---------------- ia.json ----------------
A = load('ia.json')
H = {h['id']: h for h in A['hyp']}
H['H1']['since'] = 'Patricia, 26 Oct: yes to crane rental in the main menu. Patricia: one global list of industries, and CMS editors choose which ones each country page shows; to check with the tech team. Justin wants each country to show its own segments, such as no nuclear in Austria and almost only mining in Australia.'
H['H2']['since'] = 'Justin, 26 Oct: local visitors find the site too big and call a local rival. He wants navigation by visitor country and suggested regions instead of countries, such as Europe. Countries without an office, such as Finland, Hungary and Romania, go to the Netherlands office. Bram, 28 Oct: on the used site, region first by the big Mammoet regions, and language and region suggested from location.'
H['H3']['since'] = "Justin, 26 Oct: proof it works in that country, such as Chile, matters most. Patricia: show cases from the visitor's country first. Case pages without a next step was one of the pains they stressed. Patricia, 28 Oct: cases list the equipment used."
H['H5']['since'] = 'Session 1, 26 Oct: most rental customers phone a contact they know, and new customers should find Mammoet and call. Patricia: website leads go into the CRM as marketing leads. Bram, 28 Oct: a short form filled in with the machine, plus company name and an email or phone; replies well within 24 hours.'
H['H6']['since'] = 'Confirmed by Bram and Patricia, 28 Oct: a clear link from mammoet.com to used equipment. Patricia: it makes the Mammoet brand stronger. The Academy part is still open.'
H['H6']['wrong'] = 'We settle the Academy part with your Academy team on 29 Oct.'
H['H7']['since'] = 'Bram, 28 Oct: link equipment pages to used equipment categories, such as crawler cranes, mobile cranes and special devices, or to an ask about availability action. No manual linking. Patricia, 26 Oct: crane availability per market is wanted this year, if it fits the first release.'

T = {n['label']: n for n in A['to_be']['top']}
n = T['Crane rental']
n['children'] = 'One rental page. The visitor picks a market, or we suggest it from their location: Canada West, Canada Eastern, Netherlands, Belgium, Germany, Saudi Arabia, Denmark, Australia. No crane rental in the USA. Each market has its own address. It shows the branch, its phone and a short quote request. Cranes per market: to confirm.'
n['src'] = "Patricia: Do you want to rent a crane?; Patricia's deck, p. 6 and 8; Patricia, 26 Oct: yes to rental in the main menu; Justin, 26 Oct on markets"
n = T['Industries']
n['children'] = 'One global list: the 9 sectors plus data centres and other growth markets. Editors choose which industries each country shows. Each page shows local cases and the local expert.'
n['tag'] = 'CLIENT'
n['src'] = 'Patricia and Justin, 26 Oct; Jana on growth markets; SHV annual report 2025'
n = T['Equipment']
n['children'] = 'Fleet with key facts, filter by capacity, links to the cases where each machine worked. Ask about availability on every machine. Link to Used equipment by category, with no manual linking.'
n['src'] = "Patricia's deck, p. 21; Bram and Patricia, 28 Oct"
n = T['Projects and stories']
n['children'] = "Cases, news and social stories in one stream, filtered by sector and by countries that have cases. Each case lists the equipment used, linked to its page. Cases from the visitor's country first."
n['src'] = 'Damira on news; IA hypothesis H4; Patricia, 26 and 28 Oct'
n = T['Contact']
n['children'] = 'Starts with what you need, in plain words. Crane rental as its own short route to the branch. Countries without an office go to the Netherlands office.'
n['src'] = "Patricia's deck, p. 23; Jana on the contact search; " + S1
L = A['to_be']['local']
L['children'] = 'mammoet.com stays one site for all countries, with a suggested location that changes projects, contacts and phone numbers. Country pages only where a local team exists. Location by country or by big region, such as Europe: to settle in session 2.'
L['src'] = 'Justin at the kickoff, 20:11 and 23:35; Justin, 26 Oct; ' + BR

C = {c['l']: c for c in A['to_be']['tree']['cols']}
c = C['Crane rental']
c['k'] = ['*One rental page: pick your market, each market its own address',
          '*Markets: Canada West, Canada Eastern, Netherlands, Belgium, Germany, Saudi Arabia, Denmark, Australia. No USA',
          '*Shows: nearest branch, phone, quote request',
          '*Cranes per market: to confirm']
c = C['Industries']
c['t'] = 'CLIENT'
c['k'].insert(0, '*Global list, editors choose per country')
c = C['Equipment']
c['k'] = ['Cranes', 'Transport', 'Special equipment', 'Filter by capacity', 'Linked to cases', '*Ask about availability', '*Used equipment ↗ by category']
c['kh'] = {'*Used equipment ↗ by category': 'H6'}
c = C['Projects and stories']
c['k'] = ['Cases (255)', 'News (252)', 'Stories and video', '*Equipment used, linked', '*Filter: sector, region, countries with cases']
c['kh'] = {'*Filter: sector, region, countries with cases': 'H3'}
c = C['Contact']
c['k'].append('*No office: Netherlands office')
A['to_be']['tree']['local'] = 'Local layer: mammoet.com stays one site for all countries, with a suggested location that changes projects, contacts and phone numbers. Country pages only where a local team exists. Location by country or by big region: to settle in session 2. (CLIENT: Justin at the kickoff and on 26 Oct)'
A['to_be']['tree']['local_chg2'] = True

HW = A['how']
for t in HW['tags']:
    if t[1] == 'Country or market':
        t[2] = 'Only countries that have cases or a local team, grouped in big regions, such as Europe.'
        t[3] = 'Today the filter lists every country in the world (checked 22 Oct); Justin, 26 Oct; ' + BR
for pg in HW['pages']:
    if pg[1] == 'Equipment page':
        pg[3] = [['Case page', 'where it worked'], ['Ask about availability', 'request'], ['Used equipment by category, separate site', 'buy used']]
save('ia.json', A)
print('ok')
