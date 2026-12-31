// Fixed wording: key, methods.
window.STATUS=[
 ["Match","match","#1a7f4b","Circle with a tick, green","Strong visual match, seen from ground level or good photos.","L1999-project-boca"],
 ["Likely","likely","#1f6fd1","Circle with ?, blue","Good fit, but something is unproven or different.","L1726-project"],
 ["Partial","partial","#7a3fb8","Half-filled circle, purple","Only part matches, such as paint or a chimney.","L657-project"],
 ["Lead","lead","#7a5e00","Star, yellow","Worth checking, not checked properly yet.","L2032-hand-101"],
 ["Couldn't check","blocked","#b4530a","Triangle with !, orange","Blocked, no Street View, bad position, or nothing visible.","L657-hand-063"],
 ["Not a match","no","#c22f2f","Square with X, red","Looked at properly and rejected for one game building, with a reason.","L278-hand-134"],
 ["Glanced at, no match","glance","#5d6670","Small solid dot, grey","Seen only as a small aerial tile. Could be wrong. Some 2014 tiles show bare ground or a car park, so the building wasn't visible at all.","L278-FL_A-1407"],
 ["Not sure it was looked at","unsure","#5d6670","Small hollow dot, grey","It was on a search list, but the notes don't say if anyone viewed it. Treat as unchecked.","L278-EARLIER_H3_LARGE-1"]];
window.HOW={SV:["Street View","Google Street View, from the road.","L1999-project-boca"],PH:["Ground photo","A photo taken from the ground by someone else.","L1726-project"],"A+":["Sharp aerial","A clear picture from above.","L278-hand-134"],"A-":["Small aerial tile","A thumbnail from above, about 130 pixels wide. Easy to miss things.","L278-FL_A-1407"],A:["Aerial, sharpness not recorded","Seen from above, but the notes don't say how clearly.","L278-hand-136"],IMG:["Image search only","Seen only as a result in an image search.","L1999-hand-095"],DATA:["Scored by computer","Picked by a computer from its outline. No record that a person or AI viewed it.","L278-EARLIER_H3_LARGE-1"],"":["Not recorded","The notes don't say how it was checked.","L657-hand-005"]};
window.LISTS=[
 ["FL_A and FL_B","Florida, every county, buildings of 3,300 to 8,000 m² that are fairly square. Seen on 2014 aerials.","L278-FL_A-1407"],
 ["FL_C","Florida, every county, same sizes but longer shapes.","L278-FL_C-900"],
 ["GA_A","Georgia, every county, industrial and unclassified buildings only. Commercial and government ones were left out.","L278-GA_A-850"],
 ["EARLIER_FL_LOOSE, EARLIER_GA_LOOSE","First-pass Florida and Georgia lists with a looser shape filter. The notes say the Georgia one was not viewed after number 360."],
 ["EARLIER_OTHER_STATES","First-pass best scores from other states. Not viewed after number 360."],
 ["EARLIER_SOUTH_CA_TX","First-pass best scores from southern states, California and Texas. Not viewed after number 540."],
 ["EARLIER_SMALL_FL_GA","Smaller Florida and Georgia buildings. Not viewed after number 192."],
 ["EARLIER_OCALA_A, EARLIER_OCALA_B, EARLIER_AUGUSTA, EARLIER_FL14","Areas looked at without a shape filter: Ocala, Augusta and Aiken, and 14 rural or coastal Florida counties."],
 ["EARLIER_H2, H3_LARGE, HU, HP, HIT, R2, RS, SM_SMALL, BB_LARGE, BX, PH_PIECES, PS_PIECES","Other first-pass lists. Only the names survive. Their exact filters weren't written down."],
 ["FAA followed by a number","A tall tank in the FAA obstacle list, checked for the Ambrosia water tower (L657). Many positions in that list are wrong."],
 ["SW followed by a number","An area search. The buildings in it mostly weren't saved one by one, so it isn't drawn on the map."]];
window.FIELDS=[
 ["Game building","The building in GTA VI. L278 is its number on gtadb.org. Names starting with ? are unnamed there."],
 ["Checked against","The real place that was compared with it."],
 ["Confidence","A percentage, only where the notes gave one. Never worked out afterwards."],
 ["Reason","The original wording from the data files."],
 ["Matches / Doesn't match","Features compared side by side."],
 ["Position","Latitude and longitude, and who gave it. \"Added by Claude\" means it was filled in from an exact match in this project's own lists."],
 ["Imagery date","When the picture of the real place was taken. The game was scouted before 2017, so older pictures count for more."],
 ["Unsettled","Two sources disagree and nobody has worked out which is right."],
 ["Replaced by","The same building was later checked properly. The newer check is the one shown on the map."],
 ["Source","Which of this project's lists or notes the check came from."],
 ["Review state","\"Unreviewed\" means a contributor added it and nobody has confirmed it. \"Confirmed by\" names the reviewer who checked the place too."]];
window.METHODS=`<h1>What worked, what failed and what to watch for</h1><p class="lead">Taken from the research notes (30 to 31 December 2026).</p><div class="prose">
<h2>What worked</h2><ol>
<li><b>Google Lens first.</b> Use an uncompressed 4K shot, straight on. Brighten it, paint out signs, people and sea, and put a plain sky behind. Then use Visual matches with plain words such as "abandoned brick power house". That found Carter Mining on the first result.</li>
<li><b>Run every side of the building,</b> not only the front.</li>
<li><b>Look at what gtadb matched next door in the game.</b> Then go through every mid-size building in that real area on 2014 aerials. This found Kamar Devon, which has since been demolished.</li>
<li><b>Compare the roof from above</b> with the game map, turned to the same angle. Try it mirrored too.</li>
<li><b>Confirm from the ground,</b> including older Street View dates.</li>
<li><b>Rank by shape when a building type is mapped.</b> The Capri footbridge lead came from ranking 12,248 Florida footbridge ways by how much they loop.</li>
<li><b>Match outlines for buildings with a clear footprint.</b> FEMA's USA Structures outlines can be scored against the game footprint in all 8 turns and mirrors. Ask for one county at a time, because state-wide requests fail.</li></ol>
<h2>What failed</h2><ul>
<li><b>Lens on the Ambrosia water tower.</b> The flag paint takes over the results. Painting the tank grey helped, but nothing had the zigzag bands.</li>
<li><b>Thousands of small tiles from above.</b> About 10,300 tower views didn't find the Ambrosia frame. A miss is possible at that size.</li>
<li><b>Outline scoring for Gray Storage.</b> The best score, 98.6%, was still the wrong building.</li>
<li><b>Roof steepness scans for Allied Crystal.</b> Six state and area scans, plus earlier ones, with no match. Evenly lit roofs score low even when they are steep.</li></ul>
<h2>Known traps</h2><ul>
<li><b>Use pictures from before 2017.</b> The game was scouted then, and some real buildings have gone since.</li>
<li><b>Ignore paint.</b> Go by structure, footprint and the view from above. Rockstar changes colours, floors, signs and use, and mirrors buildings.</li>
<li><b>A roof can fool you.</b> 507 Grant St in Brunswick looked right from above and turned out to be a barrel roof.</li>
<li><b>One game building can mix several real ones.</b> The Ambrosia tower has paint from one tower and a frame from somewhere else.</li>
<li><b>Many FAA tank positions are off,</b> or older than the tower. An empty spot doesn't rule the tower out.</li>
<li><b>Building outlines miss things.</b> FEMA can split joined halls into two, and has no record of buildings demolished before it was made. In Lee and Russell counties, Alabama, the outlines are in the wrong place.</li>
<li><b>OpenStreetMap was thin in 2016.</b> Florida had 215 water towers mapped then and 648 now.</li>
<li><b>A sweep doesn't clear an area.</b> Always read what was left out.</li></ul>
<h2>Useful tools</h2><ul>
<li>Esri Wayback release 10 for 2014 aerials, zoom 19 at most.</li>
<li>Overpass with a date setting shows the map as it was, so vanished towers can be found. Leave long gaps between requests.</li>
<li>The FAA obstacle file gives tank heights. Shadows on aerials show the frame.</li>
<li>Adding <code>!5m1!1e5</code> to a Google Maps satellite link shows where Street View exists.</li></ul></div>`;
