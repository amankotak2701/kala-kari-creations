{ head -n -1 hr.html; sed -n 2,18p hr3_extra.js; cat bs_extra.js bs_thumb.js gl_extra.js gl_thumb.js 2>/dev/null; echo "</script></body></html>"; } > gl.html
