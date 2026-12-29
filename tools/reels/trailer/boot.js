(async()=>{await Promise.all(['400','500','600','700','800'].map(w=>document.fonts.load(w+' 20px Inter')));await document.fonts.load('italic 400 20px IS');await import('./src.js')})();
