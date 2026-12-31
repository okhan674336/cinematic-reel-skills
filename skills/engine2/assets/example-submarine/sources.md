# How a submarine is built: sources and checks
Read on 24 December 2026.

Hooks considered: (1) Yeh SUBMARINE ek saath nahi banti... PAANCH TUKDON mein banti hai! KYUN? [recommended: five separate pieces prove it in the first frame] (2) Paani mein utarne se pehle, submarine ki HAWA kheench lete hain! KYUN? (3) Badi marammat ke liye submarine ka HULL KAATNA padta hai! KYUN?
Answer in one sentence: big machinery cannot go in through a small hatch, so the hull is made in open pieces, filled first and welded shut afterwards.

## Numbers and facts spoken
- **Five sections, welded in "Boot Together" on 30 July 2014.** https://en.wikipedia.org/wiki/INS_Kalvari_(S21) . The Khanderi page also says five sections. WEAK POINT: both are Wikipedia. The Defence Ministry release (PIB, 13 December 2017) refused to load, so it was not checked.
- **Modular build, equipment put on cradles and then moved into the sections:** Indian Defence Review, 2016, https://indiandefencereview.com/kalvari-maiden-sea-trial-of-first-scorpene-submarine/ and 2017, https://indiandefencereview.com/ins-khanderi-indias-second-kalvari-class-scorpene-submarine/
- **67.5 m long, 6.2 m wide, 1,615 t on the surface, test depth 350 m:** INS Kalvari page above. Naval Technology gives 67 m, 6.2 m and "more than 350 m": https://www.naval-technology.com/projects/p75-scorpene-class-attack-submarines/
- **Water pressure like three rail engines on each square metre:** 1,025 kg/m3 x 9.81 x 350 m = 3.52 MPa = 359 tonnes-force on 1 m2. WAG-9 locomotive 123 t (https://en.wikipedia.org/wiki/Indian_locomotive_class_WAG-9), so 2.9 locomotives. OWN SUM. Pressure of the water alone.
- **Special high-strength steel (not spoken):** Indian Defence Review 2016. The grade and thickness are not given in any source read.
- **Plates bent in a press, welded into rings, ribs welded inside:** Popular Science at Electric Boat, 2022, https://www.popsci.com/?p=446112 . This describes US Virginia-class boats. Used as the general method.
- **A hull that is not round is weaker:** US Navy War Damage Report 58, section 16, https://www.ibiblio.org/hyperwar/USN/rep/WDR/WDR58/WDR58-16.html . Strength is "reduced markedly" by an appreciable departure from a true circle; within half the plate thickness there is no appreciable loss. So the script says "gol na ho, toh hull kamzor", not that any tiny error is dangerous.
- **Sections slid in from the shop floor, three times faster than building inside:** Popular Science above (Electric Boat's claim, US boats). Not spoken.
- **Machinery does not fit the hatch:** US Navy catalogue marks "submarine hatchable" items as fitting a 25-inch hatch, http://usnhabeqptcatalog.gdit.com/fsc/intro.asp (search result only, page not opened). Kalvari's own hatch size was not found. INFERENCE for Kalvari, supported by the cradle method and by hull access cuts.
- **60 km of cable, 11 km of pipe:** Indian Defence Review 2016.
- **X-rays on welds:** Popular Science above, together with dye and magnetic tests (US boats). Not found stated for Kalvari.
- **Vacuum test before launch:** Kalvari and Khanderi, both Indian Defence Review articles. Khanderi passed on 5 January 2017, a week before launch. Only part of the air is drawn out. How leaks are found comes from an Oberon-class manual quoted in a search result; that page did not open.
- **Hull cut again for big repairs:** Pearl Harbor Naval Shipyard, "Super-Saw improves submarine maintenance", 2002: access cuts are made to remove or install equipment and the pieces are later put back.

## Left out on purpose
- **Battery:** Kalvari's battery was loaded after the hull was joined, so the script does not say it slides in with the engine.
- **AIP plug for INS Khanderi:** sources disagree on its length (8-10 m or 20 m) and none confirms that cutting has started.

## To be labelled "Simplified illustration"
Section shapes and lengths, frame spacing, plate thickness, machinery layout, cradle design, colours. None of these is public in detail.

## Our own design choices in the 3D model
- Part colours (orange engine heads, blue motor, yellow and orange cables, blue pipes) are for reading the picture, not real colours.
- Hatch size, engine and motor shape, press, rail cart, vacuum pump and the size of the repair cut are drawn by us, not measured from Kalvari.
- The oval ring is exaggerated and says so on screen. The X-ray film is a drawing and says so on screen.
- The three locomotives show the weight of the water pressure on 1 square metre at 350 m (359 t = 2.9 x 123 t). Drawn as three whole engines, rounded.


### People, tools and light (cinema upgrade)
- The workers, their faces, clothes, tools, scaffolds and hall are invented. They show no real person and are not copied from Mazagon Dock.
- The inspector with a torch at the weld and at the leak stands in for the test crew. Real X-ray work clears people from the area, so the film card carries the X-ray idea, not the worker.
- The operator beside the press, the welders on platforms and the welder inside the hull are plausible jobs, not documented Kalvari scenes.

### Finished reel (24 December 2026)
- Voice: the one approved take (740 credits), sped up 6% with 5.5 s of true silence removed. Length 57.97 s.
- Music and effects: original, made in code by music.py and sfx.py. No recordings or samples, so no music credit is needed.
- Frames were drawn on the PC's Intel graphics chip (set FILM_GPU=1 before render.py): 1,739 full-size frames in 4.9 minutes. Two frames compared with the processor's drawing differed by 1.8 and 2.6 out of 255 on average.