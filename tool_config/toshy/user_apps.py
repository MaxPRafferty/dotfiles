keymap("User hardware keys", {
    # PUT UNIVERSAL REMAPS FOR HARDWARE KEYS HERE
    # KEYMAP WILL BE ACTIVE IN ALL DESKTOP ENVIRONMENTS/DISTROS


}, when = lambda ctx:
    cnfg.screen_has_focus and
    not ctx_app_is_remote
)

if DESKTOP_ENV == 'kde':
    keymap("User overrides: KDE", {
        C("Super-Up"):              C("Super-w"),                   # Mission Control: Ctrl+Up opens KDE Overview
        C("RC-Shift-Key_4"):        C("Shift-Super-Print"),         # Cmd+Shift+4: select an area (Spectacle)
        C("Alt-f"):                 C("Super-Page_Up"),             # Option+F: maximize/restore
    }, when = lambda ctx:
        cnfg.screen_has_focus and
        ctx_ovl_macos_globals and
        not ctx_app_is_remote
    )

if DESKTOP_ENV in ['gnome', 'cinnamon']:
    keymap("User overrides: GNOME/Cinnamon", {
        C("Alt-f"):                 C("Super-f"),                   # Option+F: full screen (bound by <os>/setup.sh)
    }, when = lambda ctx:
        cnfg.screen_has_focus and
        ctx_ovl_macos_globals and
        not ctx_app_is_remote
    )

if DESKTOP_ENV in ['kde', 'gnome', 'cinnamon']:
    # Window management (like Rectangle on macOS)
    keymap("User overrides: window tiling", {
        C("Alt-Left"):              C("Super-Left"),                # Option+Left: left half
        C("Alt-Right"):             C("Super-Right"),               # Option+Right: right half
        C("Alt-Up"):                C("Super-Up"),                  # Option+Up: top half
        C("Alt-Down"):              C("Super-Down"),                # Option+Down: bottom half
    }, when = lambda ctx:
        cnfg.screen_has_focus and
        ctx_ovl_macos_globals and
        not ctx_app_is_remote
    )
