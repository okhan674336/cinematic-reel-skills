/* the small submarine that rides on the progress line. Text layout lives in kit/text.js */
function icon(rx,t){X.save();X.translate(rx,1893);X.fillStyle='#fff';X.beginPath();X.ellipse(0,0,30,8,0,0,7);X.fill();X.beginPath();X.roundRect(-3,-17,13,12,3);X.fill();X.fillStyle='#ff5a1f';for(const s of[-1,1])X.fillRect(-34,s>0?0:-7*Math.abs(Math.cos(t*9)),4,7*Math.abs(Math.cos(t*9)));X.restore()}
