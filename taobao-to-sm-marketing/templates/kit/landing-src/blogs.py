"""8 English blog articles (6 paragraphs each, six-step order) for the SM-500 / SM-506 jumper wire forming machine page.
Facts only from facts.md / models.py / the EN copy pack. No prices, delivery times, warranty or saving percentages."""
import json, sys
import os as _os, sys as _sys
EXAMPLE_FROM = "jumper-forming-machine kit (SM-500 / SM-506), 2026-12-09"  # set to "" once every string below is rewritten for THIS product
if EXAMPLE_FROM and not _os.environ.get("SM_ALLOW_EXAMPLE"):
    _sys.exit(f"STOP: {_os.path.basename(__file__)} still holds the example content from the {EXAMPLE_FROM}. "
              "Rewrite it from facts.md / models.py / the approved copy pack, then set EXAMPLE_FROM = \"\".")

CT = "Send it to info@smthelp.com or WhatsApp +86 136 0256 2576, or use the form on this page."
B = [
[
"A board on a through-hole line needs twelve wire jumpers in three different spans, and the kit for the next work order is short of one of them.",
"Jumpers look like the simplest part on the board, yet they arrive by one of three routes: bought in pre-formed, cut and bent by hand, or made on a machine. Bought-in jumpers mean one more part number per span and a wait for every new size. Hand forming is slow, the leg lengths spread, and somebody still has to count the batch.",
"The cheapest jumper is the one you form yourself, from coil, at the moment you need it, in exactly the span on the drawing.",
"The Southern Machinery SM-500 does that: load a coil of 0.5-0.8 mm tinned copper wire, set the span between 5 and 30 mm, press start, and the machine feeds, cuts, forms and unloads finished U-shaped jumpers on its own, at up to 7,200 pcs/h (catalogue figure).",
"List every jumper size on your current boards and note where each one comes from today. The list shows which jumpers you could stop buying.",
"Send us that list or your jumper drawing. " + CT
],
[
"Look into the scrap bin beside a wire-cutting machine and you often find a small pile of short wire ends.",
"Many cutting methods leave a piece of wire between two parts. Each piece is small, but it is cut from every jumper, all day, from every coil. You pay for that wire and then pay to throw it away.",
"Scrap-free means that each jumper is cut straight from the coil with no offcut between parts. The end of one jumper is the start of the next.",
"The SM-500 is built that way. Southern Machinery's catalogue gives its wire utilisation as up to 100% - an SM catalogue figure, which in practice depends on the setup and the coil.",
"When you compare jumper machines, ask one question first: does it leave an offcut between parts, and how long is it?",
"Tell us your wire diameter and jumper span and we explain how the SM-500 cuts it. " + CT
],
[
"A buyer sends a photo of a jumper and asks: can your machine make this?",
"A photo alone does not answer the question. A U-shaped jumper is fixed by four dimensions, and without them nobody can say whether a machine fits.",
"L is the span between the two legs. H1 and H2 are the two lead (leg) lengths. W is the wire diameter. With these four values the machine choice is usually clear.",
"On the SM-500 the span is adjustable from 5 to 30 mm and the wire diameter is 0.5-0.8 mm with one die set per diameter. The catalogue table gives lead lengths of H1 3-8 mm and H2 1-12 mm, a range Southern Machinery confirms per order. The SM-506 takes wire from 0.5 to 1.2 mm for special shapes.",
"Measure L, H1, H2 and W for each jumper on your board and write them in one table. Mark the shapes that are not a simple U.",
"Send us the table or the drawing and we confirm the setup. " + CT
],
[
"Two production engineers look at the same catalogue page and pick different machines - and both can be right.",
"Jumper forming machines are built for one of two jobs: very high volumes of a few standard shapes, or many different shapes in smaller runs. A machine bought for the wrong job either sits idle or holds up the line.",
"Choose by the shape first and the volume second. Standard U-shaped and straight jumpers in large numbers need speed; many bent shapes need flexibility.",
"The SM-500 is full mechanical with a counter and makes U-shaped jumpers at up to 7,200 pcs/h without compressed air. The SM-506 uses a PLC, a touch screen, a stepper wire feed and a multi-group die combination to form U, L, Z, zigzag and multi-bend parts from 0.5-1.2 mm wire at 3,600 pcs/h, and needs compressed air.",
"Sort your jumper list into standard U-shapes and everything else. The larger group usually decides the first machine.",
"Send us the sorted list and the daily quantity and we recommend the machine. " + CT
],
[
"Some machines need an engineer with a laptop before the first part comes out. Others need a spanner.",
"On a job as repetitive as cutting and bending wire, every electronic part is one more thing to set up, update or replace. For a standard U-jumper, the motion is the same thousands of times an hour.",
"A shaft-driven mechanism ties feeding, cutting and forming to one rotation, so each stroke repeats the last one.",
"The SM-500 uses shaft-driven cutting and forming dies on a full mechanical structure, with Japan SKD11 tools and Omron / Delixi electrical parts. It sits on a bench at L320 x W300 x H490 mm and runs from 220 VAC (catalogue values; power and weight to be confirmed).",
"Ask who on your team will set the machine up and keep it running, and choose the control type they can live with.",
"Ask us for the SM-500 setup steps for your jumper size. " + CT
],
[
"\"How many machines do we need?\" is usually asked after the purchase order, not before.",
"Jumper demand is easy to underestimate: a few jumpers per board turn into tens of thousands per day on a busy line. Too little capacity means jumpers become the bottleneck; too much means a machine stands idle.",
"Work from the daily volume: PCBs per day times jumpers per PCB gives the jumpers you need. Divide by the machine output to get machine hours, and by your running hours to get the number of machines.",
"Use the catalogue output as the starting point - up to 7,200 pcs/h on the SM-500 and 3,600 pcs/h on the SM-506 - and remember it is a maximum that depends on span, shape and setup. The calculator on this page does the arithmetic and labels the result as an estimate.",
"Enter your own numbers in the calculator and keep a margin for changeovers and coil changes.",
"Send us the result and your jumper list, and we check it against the machine. " + CT
],
[
"The drawing shows a jumper with a step in it, and the standard U-jumper machine cannot make it.",
"Not every jumper is a simple U. Some boards need offset or K-bend jumpers to clear a component; some designs need a Teflon sleeve over the wire; others use thicker wire or very long spans.",
"Treat these as die or machine choices, not as reasons to go back to hand forming.",
"The SM-500K is the SM-500 with a custom K-bend die made to your drawing (code to be confirmed). The SM-506 forms many special shapes from one machine. The SM-505 sleeves, cuts and forms jumpers with 1.2, 1.5 or 2.0 mm Teflon sleeve, and custom versions cover wire up to 1.6 mm, or 1.5-2.0 mm on a heavy-duty bender. Specifications are confirmed per project.",
"Collect the drawings of every non-standard jumper you use and note the quantity of each.",
"Send us the drawings and we tell you which machine or die fits. " + CT
],
[
"A first enquiry that says only \"jumper machine, price?\" usually takes several emails before the right answer comes back.",
"The right jumper machine depends on a handful of facts: the shape, the dimensions, the wire, the volume and the power at your site. Without them any recommendation is a guess.",
"Send everything at once and you get the matching machine in the first reply.",
"Southern Machinery needs: the jumper drawing or a sample photo with span L and lead lengths H1 / H2; wire type and diameter; jumpers needed per day; any special shapes or sleeves; and the power supply at your site. We reply with the matching code and a written quotation; price and terms are quoted per order.",
"Copy the list above into your enquiry and fill in each line.",
CT
],
]
assert len(B) == 8 and all(len(x) == 6 for x in B)
if __name__ == "__main__":
    json.dump(B, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(B), "articles")
