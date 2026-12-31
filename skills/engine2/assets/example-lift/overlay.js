/* the small lift that rides on the progress line */
function icon(rx,t){X.save();X.translate(rx,1890);X.fillStyle='#fff';X.beginPath();X.roundRect(-15,-17,30,34,4);X.fill();X.fillStyle='#10131a';const d=2+3*(.5+.5*Math.sin(t*2));X.fillRect(-11,-11,11-d,25);X.fillRect(d,-11,11-d,25);X.fillStyle='#ffd714';X.fillRect(-2,-26,4,9);X.restore()}
