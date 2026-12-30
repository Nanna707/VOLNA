init offset = 20

init 1 python:
    def _volna_audio(path):
        return path if renpy.loadable(path) else None

    MUSIC = {
        "standard": _volna_audio("audio/music_standard.mp3"),
        "krampus": _volna_audio("audio/music_krampus.wav"),
        "good": _volna_audio("audio/music_good.mp3"),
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
        "chain_far": _volna_audio("audio/sfx_chain_drag_far.wav"),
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

    TB_W = int(W * 0.84)
    TB_H = int(H * 0.31)
    TB_YOFF = -int(H * 0.055)
    TB_BACKGROUND = Frame(G_TXT, 60, 60) if G_TXT else Solid("#120a08e6")

    DLG_SIZE = int(H * 0.034)
    DLG_X = int(TB_W * 0.045)
    DLG_Y = int(TB_H * 0.16)
    DLG_W = TB_W - 2 * DLG_X
    DLG_LINE = int(H * 0.008)

    NAME_SIZE = int(H * 0.044)
    NAME_X = DLG_X
    NAME_Y = -int(H * 0.055)
    NAME_PAD_X = int(W * 0.022)
    NAME_PAD_Y = int(H * 0.014)
    NAME_BACKGROUND = Frame(G_NAME, 30, 30) if G_NAME else Solid("#1a100cd0")

    CAP_SIZE = (int(H * 0.15), int(H * 0.15))

    CHOICE_IDLE = Frame(G_CH_I, 30, 30) if G_CH_I else None
    CHOICE_HOVER = Frame(G_CH_H, 30, 30) if G_CH_H else CHOICE_IDLE
    CHOICE_PRESSED = Frame(G_CH_P, 30, 30) if G_CH_P else CHOICE_IDLE
    CHOICE_W = int(W * 0.55)
    CHOICE_PAD_X = int(W * 0.03)
    CHOICE_PAD_Y = int(H * 0.024)
    CHOICE_SIZE = int(H * 0.028)

init 21:
    style say_window:
        xalign 0.5
        xfill False
        xsize TB_W
        ysize TB_H
        yalign 1.0
        yoffset TB_YOFF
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

screen main_menu():
    tag menu
    on "show" action Function(M, "standard", 0.5, 1.5)
    add (MM_BG if MM_BG else Solid("#120a08")) zoom MM_ZOOM xalign 0.5 yalign 0.5
    $ n_open = len(persistent.volna_endings)
    use volna_topbar

    vbox:
        xpos 0.055
        ypos 0.05
        spacing int(H * 0.012)

        if G_LOGO:
            add G_LOGO zoom LOGO_ZOOM
        else:
            text "VOLNA":
                size int(H * 0.12)
                font (FONT_UI or gui.text_font)
                color "#f4e9d8"
                outlines [(5, "#120a08", 0, 0)]
            text "С НОВЫМ ГОДОМ":
                size int(H * 0.036)
                font (FONT_UI or gui.text_font)
                color "#f5a623"
                kerning int(H * 0.008)
                outlines [(3, "#120a08", 0, 0)]

        if G_DIV:
            add G_DIV zoom DIV_ZOOM

        null height int(H * 0.015)

        vbox:
            spacing int(H * 0.016)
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
    $ s = int(H * 0.085)
    add Solid("#07040390")
    frame:
        xalign 0.5
        yalign 0.5
        xsize int(W * 0.46)
        background (Frame(G_END[e[2]], 60, 60) if G_END[e[2]] else Solid("#1a100c"))
        padding (int(W * 0.035), int(H * 0.05))
        vbox:
            spacing int(H * 0.02)
            xfill True
            text e[1]:
                size int(H * 0.044)
                font (FONT_UI or gui.text_font)
                color ("#2a1a10" if e[2] == "good" else "#f4e9d8")
                xalign 0.5
                text_align 0.5
            text e[3]:
                size int(H * 0.022)
                color ("#5a4530" if e[2] == "good" else "#d9cfbe")
                xalign 0.5
                text_align 0.5
            null height int(H * 0.02)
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
