init offset = 20

init 1 python:
    def _volna_audio(*paths):
        for p in paths:
            if renpy.loadable(p):
                return p
        return None

    MUSIC = {
        "standard": _volna_audio("audio/music_standard.ogg", "audio/music_standard.wav", "audio/music_standard.mp3"),
        "krampus": _volna_audio("audio/music_krampus.wav", "audio/music_krampus.ogg", "audio/music_krampus.mp3"),
        "good": _volna_audio("audio/music_good.ogg", "audio/music_good.wav", "audio/music_good.mp3"),
    }

    SND = {
        "city": _volna_audio("audio/amb_city_distant.wav"),
        "tv": _volna_audio("audio/amb_tv_murmur.wav"),
        "fridge": _volna_audio("audio/amb_fridge_hum.wav"),
        "clock": _volna_audio("audio/amb_clock_tick.flac"),
        "barwork": _volna_audio("audio/amb_bar_work.wav"),
        "grumble": _volna_audio("audio/amb_grumble.wav"),
        "argument": _volna_audio("audio/amb_argument.wav"),
        "rummage": _volna_audio("audio/amb_search_rummage.mp3"),
        "whisper": _volna_audio("audio/amb_whisper.wav"),
        "heartbeat": _volna_audio("audio/sfx_heartbeat.mp3"),
        "drone": _volna_audio("audio/sfx_low_drone.wav"),
        "ring": _volna_audio("audio/sfx_silence_ring.wav"),
        "wind": _volna_audio("audio/sfx_wind_high.wav"),
        "door": _volna_audio("audio/sfx_door_close_street.mp3"),
        "cloth": _volna_audio("audio/sfx_meshok.mp3"),
        "dishes": _volna_audio("audio/sfx_bottle_set.wav"),
        "bottle": _volna_audio("audio/sfx_bottle_set.wav"),
        "take": _volna_audio("audio/sfx_glass_take.wav"),
        "phone": _volna_audio("audio/sfx_phone_notify.wav"),
        "pen": _volna_audio("audio/sfx_pen_paper.mp3"),
        "scratch": _volna_audio("audio/sfx_pen_paper.mp3"),
        "pour": _volna_audio("audio/sfx_pour_bottle.wav"),
        "thud": _volna_audio("audio/sfx_thud_under_table.flac"),
        "sigh": _volna_audio("audio/sfx_sigh.wav"),
        "swallow": _volna_audio("audio/sfx_swallow.mp3"),
        "ui": _volna_audio("audio/sfx_ui_open.mp3"),
        "ting": _volna_audio("audio/sfx_glass_ting.wav"),
        "cough": _volna_audio("audio/sfx_cough_quiet_first.flac"),
        "cough_l": _volna_audio("audio/sfx_cough_loud.ogg"),
        "lighter": _volna_audio("audio/sfx_lighter.mp3"),
        "rewind": _volna_audio("audio/sfx_clock_rewind.wav"),
        "chain": _volna_audio("audio/sfx_chain_drag_close.mp3"),
        "chain_far": _volna_audio("audio/sfx_chain_drag_close.mp3"),
        "steps": _volna_audio("audio/sfx_steps_heavy.wav"),
        "crack": _volna_audio("audio/sfx_glass_crack.wav"),
        "beast": _volna_audio("audio/sfx_breath_beast.wav"),
        "behind": _volna_audio("audio/sfx_breath_beast_behind.wav"),
        "sniff": _volna_audio("audio/sfx_sniff_wet.wav"),
        "laugh": _volna_audio("audio/sfx_laugh_krampus_long.wav"),
        "sub": _volna_audio("audio/sfx_sub_drop.wav"),
        "pulse": _volna_audio("audio/sfx_low_pulse.wav"),
        "sack": _volna_audio("audio/sfx_meshok.mp3"),
        "neck": _volna_audio("audio/sfx_neck_crack.aiff"),
        "sneeze": _volna_audio("audio/sfx_sneeze.wav"),
        "ferris": _volna_audio("audio/sfx_ferris_creak.wav"),
        "chimes": _volna_audio("audio/sfx_chimes_midnight.flac"),
        "snow": _volna_audio("audio/sfx_snow_crunch.wav"),
        "buzz": _volna_audio("audio/sfx_silence_ring.wav"),
        "firework": _volna_audio("audio/sfx_firework_single.wav"),
        "t_dull": _volna_audio("audio/sfx_title_dull.wav"),
        "t_good": _volna_audio("audio/sfx_ui_open.mp3"),
    }

    TEXT_FONT = _pick("fonts/century.ttf", "fonts/CenturyGothic.ttf", "fonts/GOTHIC.TTF") or gui.text_font
    NAME_FONT = _pick("fonts/angrybirds.ttf", "fonts/AngryBirds.ttf") or gui.name_text_font
    G_CAP_H = _pick("gui/cap_hover.png")

    TB_TARGET_W = int(W * 0.72)
    TB_TARGET_H = int(H * 0.27)
    TB_W = TB_TARGET_W
    TB_H = TB_TARGET_H
    if G_TXT:
        try:
            _tb_iw, _tb_ih = renpy.image_size(G_TXT)
            _tb_scale = min(TB_TARGET_W / float(_tb_iw), TB_TARGET_H / float(_tb_ih))
            TB_W = int(_tb_iw * _tb_scale)
            TB_H = int(_tb_ih * _tb_scale)
        except Exception:
            pass
    TB_BACKGROUND = Transform(G_TXT, xysize=(TB_W, TB_H)) if G_TXT else Solid("#120a08e6")

    DLG_SIZE = int(H * 0.032)
    DLG_X = int(TB_W * 0.07)
    DLG_Y = int(TB_H * 0.22)
    DLG_W = TB_W - 2 * DLG_X
    DLG_LINE = int(H * 0.008)

    NAME_SIZE = int(H * 0.052)
    NAME_X = DLG_X
    NAME_Y = -int(H * 0.070)
    NAME_PAD_X = int(W * 0.030)
    NAME_PAD_Y = int(H * 0.020)
    NAME_BACKGROUND = Frame(G_NAME, 24, 24) if G_NAME else Solid("#1a100cd0")

    CAP_SIZE = (int(H * 0.15), int(H * 0.15))

    LOGO_ZOOM_BIG = LOGO_ZOOM
    if G_LOGO:
        try:
            _lg_w, _lg_h = renpy.image_size(G_LOGO)
            LOGO_ZOOM_BIG = (H * 0.36) / float(_lg_h)
        except Exception:
            pass
    DIV_ZOOM_MENU = DIV_ZOOM
    if G_DIV:
        try:
            _dv_w, _dv_h = renpy.image_size(G_DIV)
            DIV_ZOOM_MENU = (W * 0.32) / float(_dv_w)
        except Exception:
            pass
    MENU_BTN_W = int(W * 0.24)
    MENU_BTN_H = int(H * 0.10)

    CHOICE_IDLE = Frame(G_CH_I, 30, 30) if G_CH_I else None
    CHOICE_HOVER = Frame(G_CH_H, 30, 30) if G_CH_H else CHOICE_IDLE
    CHOICE_PRESSED = Frame(G_CH_P, 30, 30) if G_CH_P else CHOICE_IDLE
    CHOICE_W = int(W * 0.50)
    CHOICE_PAD_X = int(W * 0.02)
    CHOICE_PAD_Y = int(H * 0.010)
    CHOICE_SIZE = int(H * 0.026)
    CHOICE_SPACING = int(H * 0.012)

init 21:
    style say_window:
        xalign 0.5
        xfill False
        xsize TB_W
        ysize TB_H
        yalign 1.0
        yoffset -int(H * 0.055)
        background TB_BACKGROUND

    style say_dialogue:
        xpos DLG_X
        ypos DLG_Y
        xsize DLG_W
        font TEXT_FONT
        size DLG_SIZE
        color "#f4e9d8"
        line_spacing DLG_LINE

    style say_label:
        font NAME_FONT
        size NAME_SIZE

    style namebox:
        xpos NAME_X
        ypos NAME_Y
        xanchor 0.0
        xsize None
        ysize None
        background NAME_BACKGROUND
        left_padding NAME_PAD_X
        right_padding NAME_PAD_X
        top_padding NAME_PAD_Y
        bottom_padding NAME_PAD_Y

    style choice_vbox:
        ypos 0.5
        spacing CHOICE_SPACING

    style choice_button:
        background CHOICE_IDLE
        hover_background CHOICE_HOVER
        selected_background CHOICE_HOVER
        insensitive_background CHOICE_PRESSED
        xsize CHOICE_W
        left_padding CHOICE_PAD_X
        right_padding CHOICE_PAD_X
        top_padding CHOICE_PAD_Y
        bottom_padding CHOICE_PAD_Y

    style choice_button_text:
        font NAME_FONT
        size CHOICE_SIZE
        color "#f4e9d8"
        hover_color "#ffcf5c"

    style quick_button_text:
        font NAME_FONT

screen volna_btn(lbl, icon, act):
    $ bw = MENU_BTN_W
    $ bh = MENU_BTN_H
    $ s = int(bh * 0.60)
    $ ipx = int(bw * 0.04)
    button:
        action act
        xsize bw
        ysize bh
        padding (0, 0)
        background (Frame(G_MN_I, 30, 30) if G_MN_I else Solid("#1a100c"))
        hover_background (Frame(G_MN_H, 30, 30) if G_MN_H else Solid("#2a1a10"))
        selected_background (Frame(G_MN_H, 30, 30) if G_MN_H else Solid("#2a1a10"))
        foreground (Transform(ICON[icon], xysize=(s, s), xpos=ipx, yalign=0.5) if ICON.get(icon) else Null())
        hover_foreground (Transform(ICON_H[icon] or ICON[icon], xysize=(s, s), xpos=ipx, yalign=0.5) if ICON.get(icon) else Null())
        text lbl:
            xalign 0.5
            yalign 0.5
            size int(H * 0.026)
            font (FONT_UI or gui.text_font)
            color "#e8dcc8"
            hover_color "#ffcf5c"

screen main_menu():
    tag menu
    on "show" action Function(M, "krampus", 0.5, 1.5)
    add (MM_BG if MM_BG else Solid("#120a08")) zoom MM_ZOOM xalign 0.5 yalign 0.5
    $ n_open = len(persistent.volna_endings)
    use volna_topbar

    vbox:
        xpos int(W * 0.04)
        xsize int(W * 0.30)
        yalign 0.5
        spacing int(H * 0.012)

        if G_LOGO:
            add G_LOGO zoom LOGO_ZOOM_BIG xalign 0.5
        else:
            text "VOLNA":
                size int(H * 0.12)
                font (FONT_UI or gui.text_font)
                color "#f4e9d8"
                xalign 0.5
                text_align 0.5
                outlines [(5, "#120a08", 0, 0)]
            text "С НОВЫМ ГОДОМ":
                size int(H * 0.036)
                font (FONT_UI or gui.text_font)
                color "#f5a623"
                kerning int(H * 0.008)
                xalign 0.5
                text_align 0.5
                outlines [(3, "#120a08", 0, 0)]

        if G_DIV:
            add G_DIV zoom DIV_ZOOM_MENU xalign 0.5

        vbox:
            spacing int(H * 0.012)
            xalign 0.5
            use volna_btn("НАЧАТЬ СМЕНУ", "start", Start())
            use volna_btn("ЗАГРУЗИТЬ", "back", ShowMenu("load"))
            use volna_btn("КОНЦОВКИ", "star", ShowMenu("endings"))
            use volna_btn("НАСТРОЙКИ", "settings", ShowMenu("preferences"))
            use volna_btn("ВЫХОД", "close", Quit(confirm=True))

    vbox:
        xalign 1.0
        yalign 1.0
        xoffset -int(W * 0.035)
        yoffset -int(H * 0.035)
        spacing int(H * 0.015)

        if G_CAP_I:
            imagebutton:
                idle Transform(G_CAP_I, xysize=CAP_SIZE)
                hover Transform(G_CAP_H or G_CAP_I, xysize=CAP_SIZE)
                action Start()
                xalign 0.5

        text "Открыто концовок: [n_open] / 10":
            xalign 0.5
            size int(H * 0.022)
            font (FONT_UI or gui.text_font)
            color "#cbb9a2"

screen ending_card(k):
    modal True
    zorder 150
    $ e = end_data(k)
    $ s = int(H * 0.11)
    add Solid("#07040390")
    frame:
        xalign 0.5
        yalign 0.5
        xsize int(W * 0.40)
        background (Frame(G_END[e[2]], 60, 60) if G_END[e[2]] else Solid("#1a100c"))
        padding (int(W * 0.03), int(H * 0.04))
        vbox:
            spacing int(H * 0.016)
            xfill True
            text e[1]:
                size int(H * 0.042)
                font (FONT_UI or gui.text_font)
                color ("#2a1a10" if e[2] == "good" else "#f4e9d8")
                xalign 0.5
                text_align 0.5
            text e[3]:
                size int(H * 0.022)
                color ("#5a4530" if e[2] == "good" else "#d9cfbe")
                xalign 0.5
                text_align 0.5
                xmaximum int(W * 0.30)
            null height int(H * 0.018)
            hbox:
                spacing int(W * 0.035)
                xalign 0.5

                if G_CAP_I:
                    fixed:
                        xysize (s, s)
                        yalign 0.5
                        imagebutton:
                            idle Transform(G_CAP_I, xysize=(s, s))
                            hover Transform(G_CAP_H or G_CAP_I, xysize=(s, s))
                            action [Hide("ending_card"), Function(STOPALL), Jump("start")]

                if ICON["star"]:
                    fixed:
                        xysize (s, s)
                        yalign 0.5
                        imagebutton:
                            idle Transform(ICON["star"], xysize=(s, s))
                            hover Transform(ICON_H["star"] or ICON["star"], xysize=(s, s))
                            action [Hide("ending_card"), ShowMenu("endings")]

                if ICON["back"]:
                    fixed:
                        xysize (s, s)
                        yalign 0.5
                        imagebutton:
                            idle Transform(ICON["back"], xysize=(s, s))
                            hover Transform(ICON_H["back"] or ICON["back"], xysize=(s, s))
                            action [Hide("ending_card"), Function(STOPALL), MainMenu()]
