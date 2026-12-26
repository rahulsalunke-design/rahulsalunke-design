"""The profile card's design system: colours, type, corners and motion."""
COLOR = {  # roles, on GitHub's own surfaces so the card belongs to the page
 "dark":  dict(bg="#0d1117", surface="#151b23", selected="#2a313c", border="#3d444d", text="#f0f6fc", muted="#9198a1", accent="#4DB2FF", knob="#ffffff"),
 "light": dict(bg="#ffffff", surface="#f6f8fa", selected="#dfe4ea", border="#d1d9e0", text="#1f2328", muted="#59636e", accent="#0969da", knob="#ffffff"),
}
# One family for the whole card: Space Grotesk. Weight and size carry the hierarchy.
TYPE = dict(display=(50, 700, "d"), body=(16, 500, ""), label=(15, 500, ""), title=(15, 600, ""), caption=(14, 400, ""))  # size, weight, font class
RADIUS = dict(sm=4, md=8, lg=12)
STROKE = dict(hairline=1, selection=1.5)
MOTION = dict(ease="cubic-bezier(.645,.045,.355,1)", loop=22, fade=.18, move=.9, drag=1.4)  # seconds
# Each project brings its own theme, taken from the real product.
OTIUM = {  # Sage, from Otium's DESIGN-SYSTEM.md
 "dark":  dict(bg="#1c1c1e", surface="#262628", border="#333336", text="#f2f2f2", muted="#9f9fa3", track="#38383b", accent="#7fb09f", hover="#2c2c2e"),
 "light": dict(bg="#f7f7f5", surface="#ffffff", border="#e7e7e3", text="#1d1d1f", muted="#68686d", track="#ecece8", accent="#4f7f6f", hover="#ebebe9"),
}
TABBER = {  # from Tabber's popup.css
 "dark":  dict(bg="#202124", text="#e8eaed", muted="#9aa0a6", border="#3c4043", hover="#2d2e31", accent="#8ab4f8"),
 "light": dict(bg="#ffffff", text="#1f1f1f", muted="#6b6b6b", border="#e3e3e3", hover="#f3f3f3", accent="#1a73e8"),
}
REALM = dict(night="#17132e", violet="#513d68", haze="#a58bb0", amber="#e8a964", snow="#472b4e", rock="#2b2036")  # the Everest scene; same in both themes
SCENES = [0, 3.4, 10.2, 17, 22]  # when each scene starts, in seconds: name, Otium, Tabber, Realm, end
# one bold colour per scene, the same in dark and light
SCENE = dict(name=dict(bg="#cf3a1c", deep="#b32d12", ink="#fff4ec"), otium=dict(bg="#2f5145", deep="#274539", ink="#f3f7f1", lit="#8fc4b0"),
             tabber=dict(bg="#1c4fb8", deep="#17439e", ink="#ffffff"), realm=dict(bg="#513d68", ink="#ffffff"))
