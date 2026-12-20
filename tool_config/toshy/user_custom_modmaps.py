modmap("User modmap - Caps Lock is Option", {
    Key.CAPSLOCK:               Key.LEFT_ALT,                   # Caps Lock acts as Option
}, when = lambda ctx:
    cnfg.screen_has_focus
)
