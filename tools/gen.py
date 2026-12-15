import json, os, html
APP={'refrigerator-repair': 'Refrigerator', 'washer-repair': 'Washer', 'dryer-repair': 'Dryer', 'dishwasher-repair': 'Dishwasher', 'oven-range-repair': 'Oven / Range', 'microwave-repair': 'Microwave'}
ROOT = '.'
SITE = 'https://columbus-appliancerepair.com'
import hashlib
JSV = hashlib.md5(open('assets/booking.js','rb').read()).hexdigest()[:8]
TUV = hashlib.md5(open('assets/text-us.js','rb').read()).hexdigest()[:8]
CSSV = hashlib.md5(open('assets/site.css','rb').read()).hexdigest()[:8]
PHONE = '(380) 220-8093'
TEL = '+13802208093'
HOURS = 'Mon–Sat 7 AM – 7 PM · Book online 24/7'

SERVICES = [
 dict(slug='refrigerator-repair', name='Refrigerator Repair', short='Refrigerator',
  intro='A refrigerator that stops cooling can spoil a week of groceries overnight. Our technicians repair top-freezer, bottom-freezer, side-by-side, French-door and built-in refrigerators across Greater Columbus, usually on the first visit.',
  problems=[('Refrigerator not cooling','Often a failed evaporator or condenser fan, a dirty condenser coil, a defrost problem or a start relay. We test each part before replacing anything.'),
            ('Freezer working, fridge warm','Usually a defrost system failure (heater, thermostat or control board) that lets ice block airflow from the freezer.'),
            ('Ice maker not making ice','Frozen fill tube, failed water inlet valve, clogged filter or a bad ice maker module.'),
            ('Water leaking on the floor','Clogged defrost drain, cracked drain pan or a loose water line behind the unit.'),
            ('Loud buzzing or clicking','Worn fan motor, ice on the fan blade, or a compressor relay struggling to start.'),
            ('Frost build-up','Torn door gasket or a defrost component that has stopped working.')],
  tips=['Vacuum the condenser coils once or twice a year.','Keep at least an inch of space behind the unit for airflow.','Replace the water filter every 6 months.','Check door gaskets with a dollar bill: if it slides out easily, the seal is weak.'],
  faq=[('Is it worth repairing a 10-year-old refrigerator?','Usually yes when the problem is a fan, relay, thermostat, defrost part or ice maker. Sealed-system repairs (compressor or refrigerant leaks) cost more, and our technician will tell you honestly if replacement makes more sense.'),
       ('How long does food last if my fridge stops cooling?','About 4 hours with the doors closed, according to USDA food safety guidance. A full freezer holds about 48 hours. Call early so we can schedule you the same day.'),
       ('Do you repair built-in refrigerators?','Yes. We service built-in and counter-depth models including Sub-Zero, KitchenAid, GE Monogram, Viking and Bosch.')]),
 dict(slug='washer-repair', name='Washer Repair', short='Washer',
  intro='We repair top-load, front-load and high-efficiency washing machines in homes across Greater Columbus. Most washer repairs are finished in one visit with parts our technicians carry on the van.',
  problems=[('Washer won\'t drain','Clogged drain pump filter, a sock in the pump, a kinked drain hose or a failed pump motor.'),
            ('Won\'t spin or agitate','Broken lid switch or door lock, worn drive belt, failed coupling or motor control problem.'),
            ('Leaking water','Torn door boot on front-loaders, loose hoses, cracked tub seal or a failed pump.'),
            ('Shaking and walking across the floor','Worn shock absorbers or suspension rods, or an unbalanced load.'),
            ('Door locked or won\'t lock','Failed door lock assembly or a control board that does not release it.'),
            ('Error code on the display','Codes point to drain, water supply, door or balance problems. Tell us the code when you book.')],
  tips=['Clean the pump filter on front-loaders every few months.','Leave the front-load door open after washing to stop mildew.','Use HE detergent only, and less of it than the cap suggests.','Replace rubber fill hoses with braided steel every 5 years.'],
  faq=[('Why does my front-load washer smell?','Detergent residue and moisture in the door boot and drain filter. Run a hot cleaning cycle monthly and leave the door open between washes. If the smell stays, the boot or drain may need service.'),
       ('Can you fix a washer that shows an error code?','Yes. Error codes narrow the problem down, but we still test the part before replacing it.'),
       ('Do you repair stacked washer-dryer units?','Yes, including laundry centers and stacked front-load pairs.')]),
 dict(slug='dryer-repair', name='Dryer Repair', short='Dryer',
  intro='We repair gas and electric dryers across Greater Columbus. A dryer that runs but won\'t heat, or takes two cycles to dry, is usually a single failed part we can replace the same day.',
  problems=[('Dryer not heating','Blown thermal fuse, failed heating element (electric) or igniter and gas valve coils (gas).'),
            ('Takes too long to dry','Clogged vent line is the most common cause and a real fire risk. We check airflow on every call.'),
            ('Won\'t start','Door switch, start switch, thermal fuse or drive motor.'),
            ('Thumping or squealing','Worn drum rollers, idler pulley or drum belt.'),
            ('Drum not turning','Broken drive belt or failed motor.'),
            ('Gets too hot','Cycling thermostat failure or a blocked vent.')],
  tips=['Clean the lint screen after every load.','Have the full vent line cleaned once a year.','Use rigid or semi-rigid metal vent duct, not plastic foil.','Don\'t overload the drum: clothes need room to tumble.'],
  faq=[('Do you repair gas dryers?','Yes. Our technicians repair both gas and electric dryers, including igniters, flame sensors and gas valve coils.'),
       ('Is a dryer that is too hot dangerous?','It can be. Stop using it and call us. Overheating usually means a blocked vent or a failed thermostat, and both are fire risks.'),
       ('Do you clean dryer vents?','Yes, we check and clear vent blockages as part of dryer repair.')]),
 dict(slug='dishwasher-repair', name='Dishwasher Repair', short='Dishwasher',
  intro='We fix dishwashers that won\'t drain, won\'t clean, leak or won\'t start. Our technicians service built-in and drawer dishwashers in homes and condos across Greater Columbus.',
  problems=[('Not draining','Clogged filter, blocked drain hose or garbage disposal knockout, or a failed drain pump.'),
            ('Dishes not clean','Clogged spray arms, weak wash pump, failed inlet valve or low water temperature.'),
            ('Leaking','Worn door gasket, cracked spray arm, loose hose or a failed pump seal.'),
            ('Won\'t start','Door latch switch, control board, thermal fuse or child lock engaged.'),
            ('Not drying','Failed heating element, rinse aid dispenser empty or vent problem.'),
            ('Error codes','Drain, fill and leak codes. Tell us the code when you book so we can bring the right part.')],
  tips=['Clean the filter at the bottom of the tub every month.','Run the kitchen tap hot before starting a cycle.','Scrape plates, but don\'t pre-rinse: detergent needs something to work on.','Use rinse aid for better drying.'],
  faq=[('Why is there standing water in my dishwasher?','Most often a clogged filter or drain hose. If cleaning the filter doesn\'t help, the drain pump may need replacement.'),
       ('How long does a dishwasher repair take?','Most repairs take under an hour once the part is on hand.'),
       ('Do you install new dishwashers?','Call us about installation. We focus on repair but can advise on the right replacement.')]),
 dict(slug='oven-range-repair', name='Oven & Range Repair', short='Oven & Range',
  intro='We repair gas, electric and induction ranges, wall ovens and cooktops across Greater Columbus. Whether the oven won\'t heat or a burner won\'t light, we diagnose and fix it safely.',
  problems=[('Oven won\'t heat','Failed bake or broil element (electric), weak igniter (gas), or a temperature sensor problem.'),
            ('Burner won\'t light or keeps clicking','Wet or dirty igniter, failed spark module or a cracked spark electrode.'),
            ('Temperature is off','Faulty temperature sensor or a control board that needs calibration.'),
            ('Self-clean lock stuck','Door lock motor or control failure after a self-clean cycle.'),
            ('Electric burner not working','Burned-out surface element, infinite switch or loose terminal block.'),
            ('Control panel dead or showing errors','Failed control board or power supply problem.')],
  tips=['Use self-clean sparingly: the high heat is hard on parts.','Wipe spills from gas burners before they block the ports.','Keep burner caps seated correctly so flames stay even.','If you smell gas, leave the home and call your gas utility first.'],
  faq=[('Do you repair gas ranges?','Yes. We repair igniters, spark modules, burners and gas valves on gas ranges and cooktops.'),
       ('My oven bakes unevenly. Can you fix it?','Usually. It is often a weak element, a bad sensor or a convection fan problem.'),
       ('Do you repair wall ovens and double ovens?','Yes, including built-in and double wall ovens.')]),
 dict(slug='microwave-repair', name='Microwave Repair', short='Microwave',
  intro='We repair over-the-range and built-in microwaves across Greater Columbus. Built-in units are expensive to replace and often simple to repair.',
  problems=[('Runs but won\'t heat','Failed magnetron, high-voltage diode, capacitor or door switch.'),
            ('Sparking inside','Damaged waveguide cover or metal in the cavity. Stop using it until it is checked.'),
            ('Turntable not turning','Failed turntable motor or coupler.'),
            ('Keypad not responding','Worn membrane keypad or control board.'),
            ('Light or exhaust fan out','Burned-out bulb, fan motor or switch on over-the-range units.'),
            ('Door won\'t close or latch','Broken door latch or switch assembly.')],
  tips=['Never run a microwave empty.','Replace the waveguide cover if it is burned or greasy.','Clean the range-hood grease filters monthly.','Don\'t try to repair the inside yourself: capacitors hold a dangerous charge.'],
  faq=[('Is it worth repairing a microwave?','For over-the-range and built-in models, often yes. Countertop units are usually cheaper to replace.'),
       ('Why does my microwave run but not heat?','Usually a failed magnetron, diode or door switch. Our technician will test them safely.'),
       ('Do you repair microwave drawers?','Yes, including Sharp-style and built-in microwave drawers.')]),
]

BRANDS = [
 dict(slug='whirlpool', name='Whirlpool', body='Whirlpool is one of the most common brands in Columbus homes, and its parts are widely available, so most repairs are done on the first visit.',
  issues=['Top-load washers that won\'t drain or spin (drain pump, lid lock, shifter)','Dryers not heating (thermal fuse, heating element)','Refrigerator ice makers and water valves','Dishwashers showing F9 E1 (long drain) or not cleaning']),
 dict(slug='samsung', name='Samsung', body='Samsung refrigerators, washers, dryers and ranges are popular across Greater Columbus. We repair both older and current Samsung models.',
  issues=['Refrigerator ice makers freezing up or ice building in the fresh-food section','Washer codes such as 4C/4E (water supply), 5C/5E (drain), UE/UB (unbalanced) and dC (door)','Dryers not heating','Range igniters and control boards']),
 dict(slug='lg', name='LG', body='We repair LG refrigerators, front-load washers, dryers, dishwashers and ranges throughout Greater Columbus.',
  issues=['Refrigerators not cooling, including linear compressor problems','Washer codes OE (drain), IE (water inlet) and UE (unbalanced)','Dryer d80/d90/d95 codes caused by restricted venting','Dishwasher drain and leak problems']),
 dict(slug='ge', name='GE', body='We service GE, GE Profile and GE Café appliances, plus GE Monogram built-ins.',
  issues=['Refrigerators not cooling (evaporator fan, defrost system)','Dishwashers not draining or not cleaning','Gas range igniters and oven bake elements','Washers and dryers that won\'t start']),
 dict(slug='maytag', name='Maytag', body='Maytag washers and dryers are built to work hard, and most problems come down to wear parts we can replace on site.',
  issues=['Top-load washers with lid lock or drain problems','Dryers not heating or squealing (rollers, belt, idler)','Refrigerators not cooling','Dishwashers not draining']),
 dict(slug='kitchenaid', name='KitchenAid', body='We repair KitchenAid dishwashers, built-in refrigerators, ranges and wall ovens across Greater Columbus.',
  issues=['Dishwashers not cleaning or not drying','Built-in refrigerators not cooling','Wall oven and range temperature problems','Ice maker and dispenser issues']),
 dict(slug='bosch', name='Bosch', body='Bosch dishwashers are one of the most common premium appliances in Columbus kitchens. We also repair Bosch ranges, cooktops and refrigerators.',
  issues=['Dishwasher E24/E25 codes (drain blocked or drain pump blocked)','Dishwasher E15 code (water in the base, leak protection)','Dishwashers not drying','Cooktop and range igniter problems']),
 dict(slug='frigidaire', name='Frigidaire', body='We repair Frigidaire, Frigidaire Gallery and Frigidaire Professional appliances.',
  issues=['Refrigerator ice makers and warm fresh-food sections','Range bake elements and igniters','Dishwashers not draining','Washers and dryers not starting']),
 dict(slug='kenmore', name='Kenmore', body='Kenmore appliances were built by several manufacturers, including Whirlpool, LG and Electrolux. The model number tells us who made yours, so we can order the right part.',
  issues=['Washers not draining or spinning','Dryers not heating','Refrigerators not cooling or leaking','Ranges and ovens not heating']),
 dict(slug='electrolux', name='Electrolux', body='We repair Electrolux refrigerators, front-load washers, dryers, ranges and wall ovens.',
  issues=['Front-load washers with drain or door lock problems','Refrigerators with ice maker or cooling issues','Wall oven temperature and control problems','Dryers not heating']),
 dict(slug='sub-zero', name='Sub-Zero', body='Sub-Zero built-in refrigeration needs a technician who knows built-in systems. We repair Sub-Zero refrigerators, freezers and wine storage.',
  issues=['Units not cooling or running constantly','Dirty condensers causing high temperatures','Ice maker and water valve problems','Door seal and hinge problems']),
 dict(slug='viking', name='Viking', body='Viking professional-style ranges and cooktops are built for serious cooking. We repair Viking gas burners, ovens and refrigeration.',
  issues=['Burners that won\'t light or keep clicking','Oven not reaching temperature','Igniters and spark modules','Built-in refrigerators not cooling']),
]

CITIES = [
 dict(slug='dublin-oh', name='Dublin', county='Franklin, Delaware and Union counties', zips='43016, 43017', near=['Hilliard','Powell','Upper Arlington','Plain City'],
  body='Dublin is one of the busiest areas we serve in Central Ohio. Many homes here have French-door refrigerators, high-efficiency laundry pairs and built-in kitchen appliances, and our technicians repair all of them.'),
 dict(slug='westerville-oh', name='Westerville', county='Franklin and Delaware counties', zips='43081, 43082', near=['Gahanna','Worthington','Lewis Center','Genoa Township'],
  body='From the older homes near Uptown Westerville to the newer neighborhoods north of town, we repair refrigerators, washers, dryers, dishwashers and ovens across Westerville.'),
 dict(slug='hilliard-oh', name='Hilliard', county='Franklin County', zips='43026', near=['Dublin','Upper Arlington','Galloway','Columbus'],
  body='Hilliard homeowners call us for everything from washers that won\'t drain to refrigerators that stopped cooling. Most repairs are done on the first visit.'),
 dict(slug='upper-arlington-oh', name='Upper Arlington', county='Franklin County', zips='43220, 43221', near=['Grandview Heights','Hilliard','Dublin','Marble Cliff'],
  body='Upper Arlington has many established homes with basement laundry rooms and premium kitchen appliances. We repair Sub-Zero, Bosch, KitchenAid, Viking and every other major brand.'),
 dict(slug='worthington-oh', name='Worthington', county='Franklin County', zips='43085', near=['Clintonville','Westerville','Powell','Columbus'],
  body='We repair appliances all over Worthington, from historic homes around Old Worthington to the newer neighborhoods on the edges of town.'),
 dict(slug='gahanna-oh', name='Gahanna', county='Franklin County', zips='43230', near=['New Albany','Westerville','Reynoldsburg','Columbus'],
  body='Gahanna families keep their laundry and kitchen appliances busy, and we keep them running with same-day service when you call before 3 PM.'),
 dict(slug='grove-city-oh', name='Grove City', county='Franklin County', zips='43123', near=['Columbus','Galloway','Urbancrest','Obetz'],
  body='Grove City on the south side of Columbus is a big part of our service area. We repair every major household appliance and brand here.'),
 dict(slug='reynoldsburg-oh', name='Reynoldsburg', county='Franklin, Licking and Fairfield counties', zips='43068', near=['Pickerington','Whitehall','Blacklick','Gahanna'],
  body='Reynoldsburg spans three counties on the east side of Columbus, and we cover all of it for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='powell-oh', name='Powell', county='Delaware County', zips='43065', near=['Dublin','Lewis Center','Worthington','Delaware'],
  body='Powell homeowners count on us for repairs on built-in refrigerators, wall ovens, dishwashers and laundry pairs.'),
 dict(slug='new-albany-oh', name='New Albany', county='Franklin and Licking counties', zips='43054', near=['Gahanna','Westerville','Blacklick','Johnstown'],
  body='New Albany homes often have premium built-in appliances. Our technicians repair Sub-Zero, Viking, Thermador-style built-ins, Bosch and every other major brand.'),
 dict(slug='pickerington-oh', name='Pickerington', county='Fairfield and Franklin counties', zips='43147', near=['Reynoldsburg','Canal Winchester','Blacklick','Columbus'],
  body='We repair washers, dryers, refrigerators, dishwashers and ranges in Pickerington and Violet Township homes.'),
 dict(slug='bexley-oh', name='Bexley', county='Franklin County', zips='43209', near=['Whitehall','German Village','Columbus','Berwick'],
  body='Bexley is surrounded by the city of Columbus, and many of its homes are older, with tight kitchens and basement laundry rooms. Our technicians are used to working in them.'),
 dict(slug='clintonville-columbus', name='Clintonville', county='Columbus, Franklin County', zips='43202, 43214', near=['Worthington','Beechwold','Old North Columbus','Upper Arlington'],
  body='Clintonville\'s older homes often have basement laundry and long dryer vent runs. We repair washers, dryers, refrigerators, dishwashers and ovens throughout the neighborhood.'),
 dict(slug='german-village-columbus', name='German Village', county='Columbus, Franklin County', zips='43206', near=['Brewery District','Merion Village','Schumacher Place','Downtown Columbus'],
  body='German Village\'s historic brick homes have tight spaces and built-in appliances. Our technicians work carefully in older homes and repair every major brand.'),
 dict(slug='columbus-oh', name='Columbus', county='Franklin County', zips='43201, 43202, 43204, 43206, 43209, 43211, 43213, 43214, 43215, 43219, 43220, 43224, 43227, 43228, 43229, 43231, 43232, 43235', near=['Bexley','Grandview Heights','Upper Arlington','Whitehall'],
  body='Columbus is our home base. Our technicians work in every part of the city, from downtown apartments and condos to single-family homes on the north, east, south and west sides.'),
 dict(slug='canal-winchester-oh', name='Canal Winchester', county='Franklin and Fairfield counties', zips='43110', near=['Groveport','Pickerington','Brice','Columbus'],
  body='We repair appliances in Canal Winchester, from homes near the historic downtown to the newer subdivisions around it.'),
 dict(slug='grandview-heights-oh', name='Grandview Heights', county='Franklin County', zips='43212', near=['Upper Arlington','Marble Cliff','Short North','Valleyview'],
  body='Grandview Heights has many older homes with compact kitchens and basement laundry rooms. Our technicians repair every major brand there.'),
 dict(slug='whitehall-oh', name='Whitehall', county='Franklin County', zips='43213', near=['Bexley','Reynoldsburg','Gahanna','Columbus'],
  body='Whitehall homeowners and renters call us for washers, dryers, refrigerators and ranges that need a fast, honest repair.'),
 dict(slug='groveport-oh', name='Groveport', county='Franklin County', zips='43125', near=['Canal Winchester','Obetz','Lockbourne','Columbus'],
  body='We cover Groveport and Madison Township for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='short-north-columbus', name='Short North', county='Columbus, Franklin County', zips='43201, 43215', near=['Victorian Village','Italian Village','Franklinton','Grandview Heights'],
  body='Short North condos, lofts and townhomes often have stacked laundry and compact built-in appliances. We know how to work in tight spaces.'),
 dict(slug='victorian-village-columbus', name='Victorian Village', county='Columbus, Franklin County', zips='43201, 43215', near=['Short North','Italian Village','Grandview Heights','Franklinton'],
  body='Victorian Village homes are historic, and many have updated kitchens inside old walls. We repair both older appliances and the newest models.'),
 dict(slug='italian-village-columbus', name='Italian Village', county='Columbus, Franklin County', zips='43201, 43215', near=['Short North','Victorian Village','Clintonville','German Village'],
  body='We repair appliances in Italian Village rowhouses, renovated homes and new townhomes, including stacked washer-dryer units.'),
 dict(slug='polaris-columbus', name='Polaris', county='Columbus and Delaware County', zips='43240, 43082', near=['Westerville','Lewis Center','Worthington','Powell'],
  body='The Polaris area has many newer homes and apartments with high-efficiency laundry and French-door refrigerators. We repair them all.'),
 dict(slug='easton-columbus', name='Easton', county='Columbus, Franklin County', zips='43219', near=['Gahanna','New Albany','Westerville','Columbus'],
  body='We serve homes and condos around Easton on the northeast side of Columbus with same-day appliance repair.'),
 dict(slug='blacklick-oh', name='Blacklick', county='Franklin and Licking counties', zips='43004', near=['Reynoldsburg','Gahanna','New Albany','Pataskala'],
  body='Blacklick homeowners call us for refrigerators that stopped cooling, washers that won\'t drain and dryers that won\'t heat.'),
 dict(slug='galloway-oh', name='Galloway', county='Franklin County', zips='43119', near=['Hilliard','Grove City','West Jefferson','Columbus'],
  body='We cover Galloway and Prairie Township on the west side of Columbus for every major appliance and brand.'),
 dict(slug='franklinton-columbus', name='Franklinton', county='Columbus, Franklin County', zips='43215, 43222', near=['Short North','Grandview Heights','Valleyview','Victorian Village'],
  body='Franklinton is changing fast, with new apartments next to older homes. We repair appliances in both.'),
 dict(slug='marble-cliff-oh', name='Marble Cliff', county='Franklin County', zips='43212', near=['Grandview Heights','Upper Arlington','Columbus'],
  body='Marble Cliff is a small village, and its homeowners get the same fast service as the rest of Greater Columbus.'),
 dict(slug='minerva-park-oh', name='Minerva Park', county='Franklin County', zips='43231', near=['Westerville','Gahanna','Columbus'],
  body='We repair refrigerators, washers, dryers, dishwashers and ovens in Minerva Park homes.'),
 dict(slug='lewis-center-oh', name='Lewis Center', county='Delaware County', zips='43035', near=['Powell','Westerville','Polaris','Delaware'],
  body='Lewis Center has many newer family homes with busy laundry rooms and kitchens. We repair every major brand there.'),
 dict(slug='delaware-oh', name='Delaware', county='Delaware County', zips='43015', near=['Powell','Lewis Center','Sunbury','Galena'],
  body='We serve the city of Delaware, from older homes near downtown to newer neighborhoods on the edges of town.'),
 dict(slug='sunbury-oh', name='Sunbury', county='Delaware County', zips='43074', near=['Galena','Johnstown','Delaware','Westerville'],
  body='Sunbury and Berkshire Township homeowners call us for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='galena-oh', name='Galena', county='Delaware County', zips='43021', near=['Sunbury','Westerville','Lewis Center','Delaware'],
  body='We cover Galena and the surrounding area of Delaware County for every major household appliance.'),
 dict(slug='johnstown-oh', name='Johnstown', county='Licking County', zips='43031', near=['New Albany','Sunbury','Pataskala'],
  body='We repair appliances in Johnstown and the surrounding part of Licking County.'),
 dict(slug='pataskala-oh', name='Pataskala', county='Licking County', zips='43062', near=['Etna','Blacklick','Johnstown','Reynoldsburg'],
  body='Pataskala homeowners count on us for washers, dryers, refrigerators, dishwashers and ranges.'),
 dict(slug='etna-oh', name='Etna', county='Licking County', zips='', near=['Pataskala','Reynoldsburg','Blacklick'],
  body='We cover Etna Township for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='plain-city-oh', name='Plain City', county='Madison and Union counties', zips='43064', near=['Dublin','Marysville','Hilliard'],
  body='Plain City homes, from farmhouses to new subdivisions, get the same fast appliance repair as the rest of Central Ohio.'),
 dict(slug='marysville-oh', name='Marysville', county='Union County', zips='43040', near=['Plain City','Dublin','Delaware'],
  body='We repair appliances across Marysville and the surrounding part of Union County.'),
 dict(slug='london-oh', name='London', county='Madison County', zips='43140', near=['West Jefferson','Mount Sterling','Plain City'],
  body='We serve London, the Madison County seat, for every major household appliance and brand.'),
 dict(slug='obetz-oh', name='Obetz', county='Franklin County', zips='43207', near=['Groveport','Lockbourne','Columbus','Canal Winchester'],
  body='Obetz homeowners call us for refrigerators, washers, dryers and ranges that need a reliable repair.'),
 dict(slug='lockbourne-oh', name='Lockbourne', county='Franklin and Pickaway counties', zips='43137', near=['Obetz','Groveport','Ashville'],
  body='We cover Lockbourne and the surrounding area south of Columbus.'),
 dict(slug='harrisburg-oh', name='Harrisburg', county='Franklin County', zips='43126', near=['Grove City','Commercial Point','Mount Sterling'],
  body='We repair appliances in Harrisburg and southwest Franklin County.'),
 dict(slug='commercial-point-oh', name='Commercial Point', county='Pickaway County', zips='43116', near=['Grove City','Harrisburg','Ashville'],
  body='Commercial Point has many newer homes, and we repair their refrigerators, laundry pairs, dishwashers and ranges.'),
 dict(slug='ashville-oh', name='Ashville', county='Pickaway County', zips='43103', near=['Lockbourne','Circleville','Commercial Point'],
  body='We serve Ashville and the northern part of Pickaway County.'),
 dict(slug='circleville-oh', name='Circleville', county='Pickaway County', zips='43113', near=['Ashville','Commercial Point'],
  body='We repair appliances in Circleville, the Pickaway County seat, and nearby communities.'),
 dict(slug='mount-sterling-oh', name='Mount Sterling', county='Madison County', zips='43143', near=['London','Harrisburg'],
  body='We cover Mount Sterling and southern Madison County for every major appliance.'),
 dict(slug='west-jefferson-oh', name='West Jefferson', county='Madison County', zips='43162', near=['Galloway','London','Hilliard'],
  body='West Jefferson homeowners call us for washers, dryers, refrigerators, dishwashers and ovens.'),
 dict(slug='riverlea-oh', name='Riverlea', county='Franklin County', zips='43085', near=['Worthington','Clintonville','Columbus'],
  body='Riverlea is a small village next to Worthington, and its homeowners get the same fast service as the rest of Greater Columbus.'),
 dict(slug='brice-oh', name='Brice', county='Franklin County', zips='43109', near=['Reynoldsburg','Canal Winchester','Pickerington','Columbus'],
  body='We cover Brice and the nearby east side of Columbus for every major appliance and brand.'),
 dict(slug='valleyview-oh', name='Valleyview', county='Franklin County', zips='43204', near=['Franklinton','Grandview Heights','Columbus'],
  body='We repair appliances in Valleyview and the nearby west side of Columbus.'),
]

GTAG = '''<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18560392892"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18560392892');
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="tel:"]');if(a&&typeof gtag==='function'){gtag('event','conversion',{'send_to':'AW-18560392892/1Od0COST2LMdELy9pJJF'});}},true);</script>'''


FORM_TPL = open('tools/form_tpl.html').read()
def booking_section(path, appliance):
    f = FORM_TPL.replace('<input type="hidden" name="market" value="Columbus">','<input type="hidden" name="market" value="Columbus">\n        <input type="hidden" name="landing_page" value="'+path+'">')
    if appliance:
        f = f.replace('<option>'+appliance+'</option>','<option selected>'+appliance+'</option>',1)
    return f'''<section class="book-section" id="book"><div class="container book-grid">
<div><h2>Book your repair online</h2><p>Takes about 60 seconds. During business hours we call you back within minutes to confirm a 2-hour arrival window.</p>
<ul class="list"><li>$99 diagnostic, waived with repair</li><li>Flat-rate price before any work begins</li><li>90-day warranty on every repair</li><li>Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a></li></ul></div>
<div class="booking-card"><h3>Book a Repair</h3><p class="sub">⚡ Mon–Sat 7 AM – 7 PM we call back within minutes. Book online 24/7.</p>
{f}
</div></div></section>'''

def e(s): return html.escape(s, quote=True)

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

BUSINESS_ID = SITE + '/#business'

def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}

def faq_ld(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def nav_links():
    s = ''.join(f'<a href="/{x["slug"]}/">{e(x["name"])}</a>' for x in SERVICES)
    return s

def _fit_title(t):
    # Google cuts titles after ~65 chars: drop the generic suffix when the title is too long
    for suf in (' | Cincinnati Appliance Repair', ' | Columbus Appliance Repair', ' | Same-Day Service'):
        if len(t) > 65 and t.endswith(suf):
            t = t[:-len(suf)]
    return t


def _fit_desc(d):
    # keep meta descriptions under ~160 chars by dropping whole trailing sentences
    while len(d) > 165 and '. ' in d:
        d = d[:d.rstrip('.').rfind('. ') + 1]
    return d


def page(path, title, desc, h1, lead, body, crumbs, extra_ld=(), appliance=None):
    title, desc = _fit_title(title), _fit_desc(desc)
    url = SITE + path
    crumb_html = ' › '.join(f'<a href="{u}">{e(n)}</a>' for n,u in crumbs[:-1]) + ' › ' + e(crumbs[-1][0])
    lds = [crumbs_ld(crumbs)] + list(extra_ld)
    svc = ''.join(f'<li><a href="/{x["slug"]}/">{e(x["short"])}</a></li>' for x in SERVICES)
    areas = ''.join(f'<li><a href="/areas/{x["slug"]}/">{e(x["name"])}</a></li>' for x in CITIES[:6])
    brands = ''.join(f'<li><a href="/brands/{x["slug"]}-appliance-repair/">{e(x["name"])}</a></li>' for x in BRANDS[:6])
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="geo.region" content="US-OH"><meta name="geo.placename" content="Columbus">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/logo.png">
<link rel="icon" type="image/png" href="/assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
{GTAG}
{''.join(ld(x) for x in lds)}
</head>
<body>
<header><div class="container header-inner">
<a href="/" class="logo"><img src="/assets/logo.webp" alt="Columbus Appliance Repair" width="141" height="45" style="background:#fff;border-radius:8px;padding:3px 6px;box-sizing:content-box"></a>
<nav class="top-nav"><a href="/#services">Services</a><a href="/areas/">Areas</a><a href="/guides/">Guides</a><a href="/blog/">Blog</a></nav>
<div class="header-ctas"><a href="tel:{TEL}" class="btn-outline hide-sm">📞 {PHONE}</a><a href="#book" class="btn-primary">Book Online</a></div>
</div></header>
<div class="hero"><div class="container">
<div class="crumbs">{crumb_html}</div>
<h1>{h1}</h1>
<p class="lead">{e(lead)}</p>
<div class="hero-ctas"><a href="tel:{TEL}" class="btn-primary">📞 Call {PHONE}</a><a href="#book" class="btn-outline">Book Online 24/7 →</a></div>
<ul class="chips"><li>$99 diagnostic, waived with repair</li><li>90-day repair warranty</li><li>Licensed &amp; insured</li><li>Same-day service, call before 3 PM</li></ul>
</div></div>
<main>
{body}
{booking_section(path, appliance)}
</main>
<div class="cta"><div class="container">
<h2>Need an appliance fixed?</h2>
<p>Call before 3 PM for same-day service. Open {HOURS}.</p>
<div class="hero-ctas" style="justify-content:center"><a href="tel:{TEL}" class="btn-primary btn-light">📞 {PHONE}</a><a href="#book" class="btn-outline">Book Online →</a></div>
</div></div>
<footer><div class="container">
<div class="footer-grid">
<div><a href="/"><img src="/assets/logo-footer.png" alt="Columbus Appliance Repair" width="141" height="45" style="background:#fff;border-radius:8px;padding:4px 6px"></a>
<p style="margin-top:12px">Appliance repair across Greater Columbus. Columbus Appliance Repair is a service brand of <strong>Proliance Appliance Repair LLC</strong>.</p>
<p>📞 <a href="tel:{TEL}">{PHONE}</a><br>📍 Greater Columbus, OH<br>🕐 {HOURS}</p></div>
<div><h5>Services</h5><ul>{svc}</ul></div>
<div><h5>Areas</h5><ul>{areas}<li><a href="/areas/">All areas</a></li></ul></div>
<div><h5>Brands</h5><ul>{brands}<li><a href="/brands/">All brands</a></li></ul></div>
</div>
<div class="footer-bottom"><a href="/pricing/">Pricing</a> · <a href="/guides/">Repair Guides</a> · <a href="/blog/">Recent Repairs</a> · <a href="/about/">About</a> · <a href="/areas/">Service Areas</a> · <a href="/brands/">Brands</a><br>© 2026 Proliance Appliance Repair LLC. All rights reserved. · Licensed · Insured · Bonded</div>
</div></footer>
<div class="mobile-bar"><a href="tel:{TEL}" class="mb-call">📞 Call Now</a><a href="#book" class="mb-book">📅 Book Online</a></div>
<script src="/assets/booking.js?v={JSV}" defer></script>
<script src="/assets/text-us.js?v={TUV}" defer></script>
<script>
/* Mobile Call/Book bar: hidden on first screen, slides in after scrolling */
(function(){{var b=document.querySelector('.mobile-bar');if(!b)return;function t(){{b.classList.toggle('show',window.scrollY>window.innerHeight*0.6)}}window.addEventListener('scroll',t,{{passive:true}});t();}})();
</script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(doc)
    return path

def links_block(title, items):
    return f'<h3 style="margin-top:22px">{e(title)}</h3><div class="links">' + ''.join(f'<a href="{u}">{e(n)}</a>' for n,u in items) + '</div>'

svc_links = [(x['name'], f'/{x["slug"]}/') for x in SERVICES]
city_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES]
brand_links = [(x['name']+' Repair', f'/brands/{x["slug"]}-appliance-repair/') for x in BRANDS]

paths = []
H = ('Home','/')

for s in SERVICES:
    probs = ''.join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d in s['problems'])
    tips = ''.join(f'<li>{e(t)}</li>' for t in s['tips'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in s['faq'])
    body = f'''<section><div class="container">
<h2>{e(s["name"])} in Columbus, OH</h2>
<p>{e(s["intro"])}</p>
<p>Every visit starts with a full diagnosis. The diagnostic fee is $99 and is waived when you go ahead with the repair. You get a flat-rate price before any work begins, and every repair carries our 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Common {e(s["short"].lower())} problems we fix</h2>
<div class="grid">{probs}</div>
</div></section>
<section><div class="container">
<h2>How to keep your {e(s["short"].lower())} running longer</h2>
<ul class="list">{tips}</ul>
</div></section>
<section class="alt faq"><div class="container">
<h2>{e(s["short"])} repair questions</h2>
{faq}
</div></section>
<section><div class="container">
<h2>Where we provide {e(s["name"].lower())}</h2>
<p>We cover Columbus and the surrounding suburbs across Franklin, Delaware, Fairfield and Licking counties.</p>
{links_block("Service areas", city_links)}
{links_block("Brands we repair", brand_links)}
{links_block("Other services", [l for l in svc_links if l[1]!=f"/{s['slug']}/"])}
</div></section>'''
    service_ld = {"@context":"https://schema.org","@type":"Service","serviceType":s['name'],"name":s['name']+' in Columbus, OH',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"City","name":"Columbus","containedInPlace":{"@type":"State","name":"Ohio"}},"url":SITE+f'/{s["slug"]}/'}
    paths.append(page(f'/{s["slug"]}/', f'{s["name"]} Columbus, OH | Same-Day Service', f'{s["name"]} in Columbus and nearby suburbs. Same-day service, $99 diagnostic waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(s["name"])} in <span class="accent">Columbus, OH</span>', f'Same-day {s["name"].lower()} across Greater Columbus. All major brands, flat-rate pricing, done right the first time.', body, [H,(s['name'],f'/{s["slug"]}/')], [service_ld, faq_ld(s['faq'])], appliance=APP[s['slug']]))

for b in BRANDS:
    iss = ''.join(f'<li>{e(i)}</li>' for i in b['issues'])
    svc = ''.join(f'<div class="card"><h3>{e(b["name"])} {e(x["short"].lower())} repair</h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())} and more.</p></div>' for x in SERVICES)
    body = f'''<section><div class="container">
<h2>{e(b["name"])} appliance repair in Greater Columbus</h2>
<p>{e(b["body"])}</p>
<p>Columbus Appliance Repair is an independent repair company and is not affiliated with {e(b["name"])}. Our technicians work on {e(b["name"])} appliances every week, use quality replacement parts, and back every repair with a 90-day workmanship warranty.</p>
<h3 style="margin-top:20px">Common {e(b["name"])} problems we fix</h3>
<ul class="list">{iss}</ul>
<p>When you book, tell us the model number (usually on a sticker inside the door or on the back) and any error code. It helps us bring the right part on the first visit.</p>
</div></section>
<section class="alt"><div class="container">
<h2>{e(b["name"])} appliances we repair</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
{links_block("Services", svc_links)}
{links_block("Service areas", city_links)}
{links_block("Other brands", [l for l in brand_links if not l[1].startswith(f"/brands/{b['slug']}-")])}
</div></section>'''
    p = f'/brands/{b["slug"]}-appliance-repair/'
    paths.append(page(p, f'{b["name"]} Appliance Repair Columbus, OH | Same-Day', f'{b["name"]} refrigerator, washer, dryer, dishwasher and oven repair in Columbus. $99 diagnostic waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(b["name"])} Appliance Repair in <span class="accent">Columbus</span>', f'Fast, honest repair for {b["name"]} appliances across Greater Columbus.', body, [H,('Brands','/brands/'),(b['name'],p)]))

for c in CITIES:
    svc = ''.join(f'<div class="card"><h3><a href="/{x["slug"]}/" style="color:inherit">{e(x["name"])}</a></h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())}, {e(x["problems"][2][0].lower())}.</p></div>' for x in SERVICES)
    near = [(n, None) for n in c['near']]
    near_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES if x['name'] in c['near']]
    body = f'''<section><div class="container">
<h2>Appliance repair in {e(c["name"])}, OH</h2>
<p>{e(c["body"])}</p>
<p>We serve all of {e(c["name"])} ({e(c["county"])}){(', ZIP code'+('s' if ',' in c['zips'] else '')+' '+e(c['zips'])) if c['zips'] else ''}, plus nearby {e(", ".join(c["near"]))}. Call before 3 PM for same-day service, or book online any time and we\'ll call you to confirm.</p>
<p>The diagnostic visit is $99 and is waived when you go ahead with the repair. You get a flat-rate price before work begins, and every repair has a 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Appliances we repair in {e(c["name"])}</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
<h2>Brands we service in {e(c["name"])}</h2>
<p>Whirlpool, Samsung, LG, GE, Maytag, KitchenAid, Bosch, Frigidaire, Kenmore, Electrolux, Sub-Zero, Viking and more.</p>
{links_block("Brand repair", brand_links)}
{links_block("Nearby areas", near_links + [("All service areas","/areas/")])}
</div></section>'''
    p = f'/areas/{c["slug"]}/'
    svc_ld = {"@context":"https://schema.org","@type":"Service","serviceType":"Appliance Repair","name":f'Appliance Repair in {c["name"]}, OH',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"Place","name":f'{c["name"]}, OH'},"url":SITE+p}
    paths.append(page(p, ('Columbus Appliance Repair Service Area & Suburbs' if c['slug']=='columbus-oh' else (f'Appliance Repair {c["name"]}, Columbus OH' if c['slug'].endswith('-columbus') else f'Appliance Repair {c["name"]}, OH')+' | Same-Day Service'), f'Appliance repair in {c["name"]}, OH{(' ('+c["zips"]+')') if c['zips'] and len(c['zips'])<30 else ''}. Refrigerator, washer, dryer, dishwasher and oven repair. $99 diagnostic waived with repair. Call {PHONE}.',
        f'Appliance Repair in <span class="accent">{e(c["name"])}, OH</span>', f'Same-day refrigerator, washer, dryer, dishwasher and oven repair in {c["name"]} and nearby.', body, [H,('Service Areas','/areas/'),(c['name'],p)], [svc_ld]))

# hub pages
ALL_AREAS = ['Columbus', 'Dublin', 'Westerville', 'Hilliard', 'Gahanna', 'Reynoldsburg', 'Grove City', 'Worthington', 'Upper Arlington', 'Bexley', 'Powell', 'New Albany', 'Pickerington', 'Canal Winchester', 'Grandview Heights', 'Whitehall', 'Groveport', 'Clintonville', 'German Village', 'Short North', 'Victorian Village', 'Italian Village', 'Polaris', 'Easton', 'Blacklick', 'Galloway', 'Franklinton', 'Marble Cliff', 'Minerva Park', 'Lewis Center', 'Delaware', 'Sunbury', 'Galena', 'Johnstown', 'Pataskala', 'Etna', 'Plain City', 'Marysville', 'London', 'Obetz', 'Lockbourne', 'Harrisburg', 'Commercial Point', 'Ashville', 'Circleville', 'Mount Sterling', 'West Jefferson', 'Riverlea', 'Brice', 'Valleyview']
body = f'''<section><div class="container">
<h2>Areas we serve</h2>
<p>Our technicians cover Columbus and the surrounding suburbs in Franklin, Delaware, Fairfield and Licking counties.</p>
{links_block("Area pages", city_links)}
{('<h3 style="margin-top:22px">Also serving</h3><p>'+e(", ".join(_rest))+'.</p>') if (_rest:=[a for a in ALL_AREAS if a not in [c["name"] for c in CITIES]]) else ''}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/areas/', 'Service Areas | Columbus Appliance Repair', f'Appliance repair across Greater Columbus: Dublin, Westerville, Hilliard, Upper Arlington, Gahanna and 40+ more communities. Call {PHONE}.',
    'Appliance Repair <span class="accent">Service Areas</span>', 'Same-day appliance repair across Greater Columbus and Central Ohio.', body, [H,('Service Areas','/areas/')]))
body = f'''<section><div class="container">
<h2>Brands we repair</h2>
<p>We repair every major appliance brand. Columbus Appliance Repair is an independent repair company and is not affiliated with these manufacturers.</p>
{links_block("Brand pages", brand_links)}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/brands/', 'Appliance Brands We Repair | Columbus Appliance Repair', f'Whirlpool, Samsung, LG, GE, Bosch, KitchenAid, Sub-Zero and more. Appliance repair across Greater Columbus. Call {PHONE}.',
    'Appliance Brands <span class="accent">We Repair</span>', 'Every major brand, repaired by experienced local technicians.', body, [H,('Brands','/brands/')]))

open('tools/paths.json','w').write(json.dumps(paths))
print(len(paths))
