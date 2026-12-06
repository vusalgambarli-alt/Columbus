exec(open('tools/gen.py').read())
import json

G = [
 dict(slug='samsung-washer-4c-error', title='Samsung Washer 4C (4E) Error: Causes and Fixes', svc='washer-repair',
  intro='A 4C or 4E code on a Samsung washer means the machine is not getting enough water within the expected time. The cycle stops so the motor and pump are not damaged.',
  causes=['Water supply valves behind the washer are closed or only partly open','A kinked or crushed inlet hose','Clogged filter screens where the hoses connect to the washer','Low household water pressure','A failed water inlet valve inside the washer'],
  steps=['Unplug the washer before touching any connections.','Make sure both hot and cold supply valves are fully open.','Straighten the inlet hoses and check they are not pinched against the wall.','Turn the water off, remove the hoses at the washer and rinse the small mesh screens.','Reconnect, turn the water on, and run a short rinse cycle.'],
  call='If the code returns with good water pressure and clean screens, the inlet valve or the water level sensor has likely failed. That is a repair our technicians do on the first visit in most cases.'),
 dict(slug='samsung-washer-5c-error', title='Samsung Washer 5C (5E, SE) Error: Washer Won\'t Drain', svc='washer-repair',
  intro='Samsung washers show 5C, 5E or SE when water is not draining out fast enough. You may find water left in the drum and wet clothes at the end of a cycle.',
  causes=['A clogged debris filter (front-loaders, behind the small panel at the bottom front)','A kinked drain hose or a hose pushed too far into the standpipe','A sock or small item stuck in the drain pump','A clogged household drain','A failed drain pump motor'],
  steps=['Unplug the washer and put towels and a shallow pan on the floor.','Open the bottom access panel, drain the small emergency hose, then unscrew the debris filter slowly.','Clean the filter and check the pump opening for coins, hair ties and socks.','Check the drain hose for kinks and that it sits about 6–8 inches into the standpipe.','Plug in and run Rinse + Spin.'],
  call='If the drum still won\'t drain, the pump motor has likely failed. Our technicians carry common drain pumps and usually replace them in one visit.'),
 dict(slug='lg-washer-oe-error', title='LG Washer OE Error: Causes and Fixes', svc='washer-repair',
  intro='An OE code on an LG washer means a drain error: the washer could not empty the water within the allowed time.',
  causes=['Clogged drain pump filter on front-load models','A kinked or frozen drain hose','The drain hose pushed too far into the standpipe','A blocked household drain','A failed drain pump'],
  steps=['Unplug the washer.','On front-loaders, open the lower-left access cover, drain the small tube into a pan, then remove and clean the pump filter.','Check the drain hose for kinks and blockages.','Make sure the house drain is not backing up.','Run Rinse + Spin to test.'],
  call='If OE returns after cleaning the filter, the pump or its wiring is the likely cause. We repair LG washers across Greater Columbus.'),
 dict(slug='lg-washer-ie-error', title='LG Washer IE Error: Water Inlet Problem', svc='washer-repair',
  intro='The IE code on an LG washer means water is not filling the drum fast enough.',
  causes=['Closed or partly closed water valves','Kinked inlet hoses','Clogged inlet hose screens','Low water pressure','A failed inlet valve or pressure sensor'],
  steps=['Unplug the washer and check both supply valves are fully open.','Straighten the inlet hoses.','Turn off the water, remove the hoses at the washer and clean the inlet screens.','Reconnect and run a short cycle.'],
  call='If you have good water pressure and clean screens and still see IE, call us to test the inlet valve and pressure sensor.'),
 dict(slug='lg-dryer-d80-error', title='LG Dryer d80, d90, d95 Codes: Vent Blockage', svc='dryer-repair',
  intro='LG dryers with Flow Sense show d80, d90 or d95 when the exhaust vent is about 80%, 90% or 95% restricted. The dryer still runs, but it dries slowly and a blocked vent is a fire risk.',
  causes=['Lint built up in the vent line','A crushed or kinked vent hose behind the dryer','A vent run that is too long or has too many bends','A blocked outside vent hood or bird guard','A full lint screen'],
  steps=['Clean the lint screen.','Pull the dryer out and check the hose behind it is not crushed.','Check the outside vent flap opens when the dryer runs.','Have the full vent line cleaned if it has not been done in a year.'],
  call='If the code stays after the vent is clear, the dryer may have an internal blockage or a sensor problem. Call us and we\'ll check airflow and the dryer itself.'),
 dict(slug='whirlpool-dishwasher-f9-e1-error', title='Whirlpool Dishwasher F9 E1 Error: Long Drain', svc='dishwasher-repair',
  intro='The F9 E1 code on a Whirlpool dishwasher (also KitchenAid and Maytag models built by Whirlpool) means a long drain: water took too long to pump out.',
  causes=['A clogged filter in the bottom of the tub','A kinked or blocked drain hose','A new garbage disposal with the knockout plug still in place','A blocked air gap at the sink','A failed drain pump'],
  steps=['Turn off power to the dishwasher at the breaker.','Remove and clean the filter in the bottom of the tub.','Check the drain hose under the sink for kinks.','If a disposal was just installed, make sure its drain knockout was removed.','Restore power and run a short cycle.'],
  call='If the code comes back, the drain pump is likely the cause. We repair Whirlpool, KitchenAid and Maytag dishwashers across Greater Columbus.'),
 dict(slug='bosch-dishwasher-e24-e25-error', title='Bosch Dishwasher E24 and E25 Errors: Drain Blocked', svc='dishwasher-repair',
  intro='On Bosch dishwashers, E24 means the drain hose or filter is blocked, and E25 means the drain pump or its cover is blocked.',
  causes=['A clogged filter assembly in the bottom of the tub','A kinked drain hose behind or under the dishwasher','A blocked garbage disposal connection','Glass, seeds or labels stuck in the drain pump cover (E25)','A failed drain pump'],
  steps=['Turn off the dishwasher and remove standing water with a cup and sponge.','Twist out and clean the filter assembly.','Remove the pump cover under the filter (it snaps out) and clear any debris from the impeller.','Check the drain hose and disposal connection under the sink.','Run a short cycle.'],
  call='If E24 or E25 returns, call us. The pump or a blockage in the hose may need a technician.'),
 dict(slug='bosch-dishwasher-e15-error', title='Bosch Dishwasher E15 Error: Water in the Base', svc='dishwasher-repair',
  intro='E15 on a Bosch dishwasher means water has collected in the base pan and the leak protection float has shut the machine down.',
  causes=['Too much or the wrong detergent causing suds to overflow','A worn door gasket','A leaking hose or pump seal inside the base','A cracked spray arm or sump'],
  steps=['Turn off power to the dishwasher.','Use only dishwasher detergent, never dish soap.','Check the door seal for tears.'],
  call='Water in the base usually means something is leaking inside. Our technicians find the leak, replace the failed part and dry the base so the dishwasher can run again. Don\'t keep resetting it: the leak can damage your floor.'),
 dict(slug='refrigerator-not-cooling', title='Refrigerator Not Cooling? Common Causes and What to Do', svc='refrigerator-repair',
  intro='A warm refrigerator puts your food at risk. According to USDA guidance, food in a closed refrigerator stays safe for about 4 hours without cooling.',
  causes=['Dirty condenser coils that can\'t release heat','A failed condenser fan or evaporator fan','A defrost system failure that blocks airflow with ice','A failed start relay or compressor','Blocked vents from overpacked shelves'],
  steps=['Check the temperature setting has not been changed.','Make sure vents inside the fridge and freezer are not blocked.','Listen for the fans: silence with the door switch pressed can mean a failed fan.','Vacuum the condenser coils (under or behind the unit).','Check for heavy frost on the back wall of the freezer.'],
  call='If the fridge is still warm after these checks, call us. Fans, defrost parts and relays are usually same-day repairs.'),
 dict(slug='dryer-not-heating', title='Dryer Not Heating? Common Causes and What to Do', svc='dryer-repair',
  intro='A dryer that tumbles but stays cold almost always has one failed part in the heating circuit, and a clogged vent is often what caused it.',
  causes=['A blown thermal fuse (often from a clogged vent)','A burned-out heating element (electric dryers)','A failed igniter or gas valve coils (gas dryers)','A tripped breaker on one side of a 240V circuit (electric dryers)','A failed cycling or high-limit thermostat'],
  steps=['Check the breaker: electric dryers use a double breaker and can run without heat if one side trips.','For gas dryers, make sure the gas valve behind the dryer is open.','Clean the lint screen and check the vent line for blockages.'],
  call='If the dryer still won\'t heat, call us. We test the fuse, element, igniter and thermostats and replace only the failed part.'),
 dict(slug='washer-not-draining', title='Washer Not Draining? Common Causes and What to Do', svc='washer-repair',
  intro='Standing water in the drum after a cycle usually points to a blockage or a failed drain pump.',
  causes=['A clogged pump filter (front-load washers)','A sock or small item in the pump','A kinked drain hose','A clogged house drain or standpipe','A failed lid switch or door lock (the washer won\'t drain if it thinks the lid is open)','A failed drain pump'],
  steps=['Unplug the washer.','Front-loaders: clean the pump filter at the bottom front.','Check the drain hose for kinks.','Pour water into the standpipe to see if the house drain backs up.','Run Drain/Spin.'],
  call='If the washer still won\'t drain, call us. Drain pump and lid switch repairs are usually done in one visit.'),
 dict(slug='dishwasher-not-draining', title='Dishwasher Not Draining? Common Causes and What to Do', svc='dishwasher-repair',
  intro='Water left in the bottom of the dishwasher usually comes from a clogged filter or drain hose.',
  causes=['A clogged filter','A kinked or clogged drain hose','A blocked garbage disposal inlet or air gap','A failed drain pump','A faulty check valve'],
  steps=['Turn off the power.','Remove and clean the filter.','Run the garbage disposal to clear its inlet.','Clean the air gap cap on the sink if you have one.','Check the hose under the sink for kinks.'],
  call='If water still won\'t drain, call us. We\'ll test the pump and clear the line.'),
]

def guide_page(g):
    svc = next(x for x in SERVICES if x['slug']==g['svc'])
    causes=''.join(f'<li>{e(c)}</li>' for c in g['causes'])
    steps=''.join(f'<li>{e(c)}</li>' for c in g['steps'])
    others=[(x['title'].split(':')[0].split('?')[0], f'/guides/{x["slug"]}/') for x in G if x['slug']!=g['slug']][:8]
    body=f'''<section><div class="container" style="max-width:820px">
<p>{e(g["intro"])}</p>
<h2>Common causes</h2>
<ul class="list">{causes}</ul>
<h2>What you can check yourself</h2>
<p><strong>Safety first:</strong> always disconnect power before checking anything inside an appliance. If you smell gas or burning, stop and call a professional.</p>
<ol class="list">{steps}</ol>
<h2>When to call a technician</h2>
<p>{e(g["call"])}</p>
<p>Columbus Appliance Repair serves all of Greater Columbus. The diagnostic visit is $99 and is waived when you go ahead with the repair, and every repair carries a 90-day warranty. See our <a href="/{svc["slug"]}/">{e(svc["name"].lower())}</a> page or <a href="/#book">book online</a>.</p>
</div></section>
<section class="alt"><div class="container">
{links_block("More repair guides", others + [("All guides","/guides/")])}
{links_block("Services", svc_links)}
</div></section>'''
    p=f'/guides/{g["slug"]}/'
    t=g['title']
    art={"@context":"https://schema.org","@type":"Article","headline":t,"author":{"@type":"Organization","name":"Columbus Appliance Repair"},"publisher":{"@id":BUSINESS_ID},"datePublished":"2026-12-03","dateModified":"2026-12-03","mainEntityOfPage":SITE+p}
    return page(p, t+' | Columbus Appliance Repair', g['intro'][:150].rsplit(' ',1)[0]+'…', e(t), 'A plain-English guide from Columbus appliance technicians.', body, [H,('Guides','/guides/'),(t.split(':')[0].split('?')[0],p)], [art], appliance=APP[g['svc']])

for g in G: paths.append(guide_page(g))
body=f'''<section><div class="container">
<h2>Appliance repair guides</h2>
<p>Error codes and common problems explained by our technicians, with safe checks you can do before calling.</p>
{links_block("Error codes", [(x['title'].split(':')[0], f'/guides/{x["slug"]}/') for x in G[:8]])}
{links_block("Common problems", [(x['title'].split('?')[0], f'/guides/{x["slug"]}/') for x in G[8:]])}
</div></section>'''
paths.append(page('/guides/','Appliance Repair Guides & Error Codes | Columbus Appliance Repair','Error codes and common appliance problems explained by Columbus technicians: Samsung, LG, Whirlpool and Bosch codes, plus fridge, washer, dryer and dishwasher fixes.',
  'Appliance Repair <span class="accent">Guides</span>','Error codes and common problems, explained by local technicians.', body, [H,('Guides','/guides/')]))

# pricing
pfaq=[('How much is the diagnostic fee?','$99. It is waived when you go ahead with the repair.'),
      ('What does a typical repair cost?','Most repairs run between $150 and $450 including parts and labor. You get an exact flat-rate price before any work starts.'),
      ('Are there discounts?','Yes: $25 off your first repair, and 10% off for seniors and military.'),
      ('Is there a warranty?','Every repair comes with a 90-day workmanship warranty.')]
body=f'''<section><div class="container" style="max-width:820px">
<h2>How our pricing works</h2>
<ul class="list"><li><strong>$99 diagnostic visit</strong>, waived when you go ahead with the repair.</li><li><strong>Flat-rate quote</strong> before any work begins. No hourly surprises.</li><li><strong>Most repairs: $150–$450</strong> including parts and labor.</li><li><strong>$25 off</strong> your first repair. <strong>10% off</strong> for seniors and military.</li><li><strong>90-day warranty</strong> on every repair.</li></ul>
<h2>What affects the price</h2>
<ul class="list"><li><strong>The part:</strong> a door switch or igniter costs far less than a control board or compressor.</li><li><strong>The appliance type:</strong> built-in and premium brands (Sub-Zero, Viking, Bosch) use more expensive parts.</li><li><strong>Access:</strong> stacked laundry and built-in units take longer to open up.</li><li><strong>Sealed-system work:</strong> refrigerant leaks and compressors are the most expensive refrigerator repairs.</li></ul>
<h2>Repair or replace?</h2>
<p>A good rule: if the repair costs less than half the price of a comparable new appliance, and the appliance is not near the end of its life, repairing usually makes sense. Our technicians will tell you honestly when it doesn\'t.</p>
<div class="faq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in pfaq)}</div>
</div></section>'''
paths.append(page('/pricing/','Appliance Repair Cost in Columbus, OH | Pricing','How much appliance repair costs in Columbus: $99 diagnostic waived with repair, most repairs $150–$450, flat-rate quotes, 90-day warranty.',
  'Appliance Repair Cost in <span class="accent">Columbus</span>','Simple, upfront pricing. You know the price before we start.', body, [H,('Pricing','/pricing/')], [faq_ld(pfaq)]))

# about
body=f'''<section><div class="container" style="max-width:820px">
<h2>Local appliance repair, done honestly</h2>
<p>Columbus Appliance Repair is a service brand of Proliance Appliance Repair LLC, an Ohio company. Our technicians repair refrigerators, washers, dryers, dishwashers, ovens and microwaves in homes across Greater Columbus.</p>
<p>We keep things simple: a $99 diagnostic that is waived when you repair, a flat-rate price before work begins, 2-hour arrival windows, and a 90-day warranty on every repair. If a repair doesn\'t make financial sense, we\'ll tell you.</p>
<h2>What you can expect</h2>
<ul class="list"><li>Same-day service when you call before 3 PM, Monday to Saturday</li><li>Licensed and insured technicians</li><li>Quality replacement parts</li><li>Online booking 24/7</li></ul>
{links_block("Services", svc_links)}
{links_block("Service areas", city_links)}
</div></section>'''
paths.append(page('/about/','About Us | Columbus Appliance Repair','Columbus Appliance Repair is a service brand of Proliance Appliance Repair LLC, repairing appliances across Greater Columbus.',
  'About <span class="accent">Columbus Appliance Repair</span>','Local technicians, upfront pricing, and a 90-day warranty on every repair.', body, [H,('About','/about/')]))

open('tools/paths.json','w').write(json.dumps(paths))
print(len(paths))
