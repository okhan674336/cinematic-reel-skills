/* the small spinning fan that rides on the progress line. Text layout lives in kit/text.js */
function icon(rx,t){X.save();X.translate(rx,1896);X.rotate(t*7);for(let k=0;k<9;k++){X.rotate(6.28318/9);X.fillStyle=k?'#fff':'#ff5a1f';X.beginPath();X.moveTo(0,0);X.quadraticCurveTo(5,-9,8,-17);X.lineTo(1,-18);X.quadraticCurveTo(-1,-9,0,0);X.fill()}X.restore()}
