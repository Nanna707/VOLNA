# ============================================================================
#  С НОВЫМ ГОДОМ, VOLNA!   —   game/script.rpy
# ============================================================================

define config.name = "С новым годом, VOLNA!"
define config.language = "russian"
define gui.show_name = True

# ---------------------------------------------------------------- ПЕРСОНАЖИ
define narrator = Character(None, what_color="#d9cfbe", what_italic=True)
define emil     = Character("Эмиль",  color="#8fa2ff")
define maxim    = Character("Максим", color="#ff4fa3")
define egor     = Character("Егор",   color="#ffb84d")
define daniil   = Character("Данил",  color="#7de08a")
define vanya    = Character("Ваня",   color="#d8c9a3")
define krampus  = Character("[kr_name]", color="#ff4444")
define me       = Character("[pname]",   color="#f4e9d8")
define golos    = Character("Голос", color="#ff4444", what_bold=True)
define everyone = Character("Все",   color="#f4e9d8")

default pname    = "Гость"
default kr_name  = "Страшный чёрт"
default suspect  = ""
default tips     = 0
default searched = 0
default nagged   = False
default s_counter = False
default s_fridge  = False
default s_box     = False
default sp1 = None
default sp2 = None
default eid = ""
default gone = ""
default stay = []
default n_open = 0

# ---------------------------------------------------------------- АССЕТЫ
init 5 python:
    import random
    import unicodedata

    def _pick(*cands):
        for c in cands:
            if renpy.loadable(c):
                return c
        return None

    def _volna_audio(*paths):
        for p in paths:
            if renpy.loadable(p):
                return p
        return None

    def is_muted():
        try:
            return all(renpy.game.preferences.mute.get(c, False) for c in ("music", "sfx", "voice"))
        except Exception:
            return False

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
        "neck": _volna_audio("audio/sfx_neck_crack.mp3"),
        "sneeze": _volna_audio("audio/sfx_sneeze.wav"),
        "ferris": _volna_audio("audio/sfx_ferris_creak.wav"),
        "chimes": _volna_audio("audio/sfx_chimes_midnight.flac"),
        "snow": _volna_audio("audio/sfx_snow_crunch.wav"),
        "buzz": _volna_audio("audio/sfx_silence_ring.wav"),
        "firework": _volna_audio("audio/sfx_firework_single.wav"),
        "t_dull": _volna_audio("audio/sfx_title_dull.wav"),
        "t_good": _volna_audio("audio/sfx_ui_open.mp3"),
    }

    renpy.music.register_channel("bgm", "music", True)
    for _i in range(1, 5):
        renpy.music.register_channel("amb%d" % _i, "sfx", True)
        renpy.music.register_channel("sfx%d" % _i, "sfx", False)

    AMB_CH = {
        "city": "amb1", "tv": "amb1", "wind": "amb1", "beast": "amb1", "behind": "amb1",
        "clock": "amb2", "barwork": "amb2",
        "grumble": "amb3", "argument": "amb3", "rummage": "amb3", "whisper": "amb3",
        "heartbeat": "amb4", "drone": "amb4", "ring": "amb4",
    }
    _sfx_i = [0]

    def X(key, vol=1.0):
        f = SND.get(key)
        if not f:
            return
        _sfx_i[0] = (_sfx_i[0] + 1) % 4
        ch = "sfx%d" % (_sfx_i[0] + 1)
        renpy.music.set_volume(vol, delay=0.0, channel=ch)
        renpy.music.play(f, channel=ch, loop=False)

    def XN(key, n=2, vol=0.8, gap=0.15):
        for _k in range(n):
            X(key, vol)
            renpy.pause(gap, hard=True)

    def A(key, vol=0.3, fade=0.6):
        f = SND.get(key)
        if not f:
            return
        ch = AMB_CH.get(key, "amb1")
        renpy.music.set_volume(vol, delay=0.0, channel=ch)
        renpy.music.play(f, channel=ch, loop=True, fadein=fade)

    def AV(key, vol, delay=0.5):
        renpy.music.set_volume(vol, delay=delay, channel=AMB_CH.get(key, "amb1"))

    def AO(key, fade=0.8):
        renpy.music.stop(channel=AMB_CH.get(key, "amb1"), fadeout=fade)

    def AALL(fade=0.8):
        for _i in range(1, 5):
            renpy.music.stop(channel="amb%d" % _i, fadeout=fade)

    def M(key, vol=0.5, fade=1.5):
        f = MUSIC.get(key)
        if not f:
            return
        renpy.music.set_volume(vol, delay=0.0, channel="bgm")
        renpy.music.play(f, channel="bgm", loop=True, fadein=fade)

    def MV(vol, delay=0.8):
        renpy.music.set_volume(vol, delay=delay, channel="bgm")

    def MO(fade=1.5):
        renpy.music.stop(channel="bgm", fadeout=fade)

    def PAUSE(t=1.0):
        renpy.pause(t, hard=True)

    def SHAKE(strong=False):
        renpy.with_statement(hpunch if strong else vpunch)

    def FLASH(c="#ffffff", t=0.12):
        renpy.show_screen("flashfx", c, t)

    def STOPALL():
        AALL(0.6)
        MO(0.6)

    W = config.screen_width
    H = config.screen_height
    DLG_SIZE = int(H * 0.028)

    def _shake(amp):
        def f(trans, st, at):
            trans.xoffset = random.uniform(-amp, amp)
            trans.yoffset = random.uniform(-amp, amp)
            return 0.045
        return f

    def _sc_tag(tag, argument, contents):
        try:
            amp = float(argument) if argument else 3.0
        except Exception:
            amp = 3.0
        s = ""
        for kind, txt in contents:
            if kind == renpy.TEXT_TEXT:
                s += txt
            elif kind == renpy.TEXT_TAG:
                s += "{%s}" % txt
        d = Text(s, size=DLG_SIZE, color="#f4e9d8", font=gui.text_font,
                 outlines=[(2, "#120a08", 0, 0)], slow_cps=False)
        return [(renpy.TEXT_DISPLAYABLE, Transform(d, function=_shake(amp)))]

    config.custom_text_tags["sc"] = _sc_tag

    BAR_SRC = _pick("images/bar.png")
    STREET_SRC = _pick("images/street.jpg", "images/street.png", "images/Фон зимний город.jpeg")
    MM_BG = _pick("images/menu_bg.jpg", "images/menu_bg.png",
                  "images/заставка в главном меню.jpeg", "gui/main_menu.png")

    def _fit_bg(path, img=None):
        base = img if img is not None else path
        try:
            iw, ih = renpy.image_size(path)
            z = max(W / float(iw), H / float(ih))
            scaled_w = int(iw * z) + 1
            scaled_h = int(ih * z) + 1
            cx = max(0, (scaled_w - W) // 2)
            cy = max(0, (scaled_h - H) // 2)
            return im.Crop(im.FactorScale(base, z), (cx, cy, W, H))
        except Exception:
            return base

    if STREET_SRC:
        renpy.image("street", _fit_bg(STREET_SRC))
    else:
        renpy.image("street", Solid("#0b1020"))

    if BAR_SRC:
        renpy.image("bar", _fit_bg(BAR_SRC))
        renpy.image("bar_bw", _fit_bg(BAR_SRC, im.MatrixColor(BAR_SRC, im.matrix.desaturate())))
        renpy.image("bar_red", _fit_bg(BAR_SRC, im.MatrixColor(BAR_SRC, im.matrix.tint(1.0, 0.40, 0.40))))
        renpy.image("bar_dark", _fit_bg(BAR_SRC, im.MatrixColor(BAR_SRC,
                    im.matrix.tint(1.0, 0.35, 0.35) * im.matrix.brightness(-0.22))))
    else:
        renpy.image("bar", Solid("#160c12"))
        renpy.image("bar_bw", Solid("#1b1b1b"))
        renpy.image("bar_red", Solid("#2a0a0a"))
        renpy.image("bar_dark", Solid("#120508"))

    renpy.image("black", Solid("#000000"))

    GUY_H = int(H * 0.86)
    KR_H = int(H * 0.93)

    BASES = {
        "emil": ["Emil"], "maxim": ["Maksim", "Maxim"], "egor": ["Egor"],
        "daniil": ["Danil", "Daniil"], "vanya": ["Vanya"], "krampus": ["Krampus"],
    }
    EMOS = ["norm", "happy", "sad", "angry"]
    HAVE = set()

    def _reg(tag, emo, target):
        cands = []
        for b in BASES[tag]:
            cands += ["images/%s %s.png" % (b, emo),
                      "images/%s_%s.png" % (b, emo),
                      "images/%s %s — копия.png" % (b, emo),
                      "images/%s %s - копия.png" % (b, emo)]
            if emo == "norm":
                cands += ["images/%s.png" % b, "images/%s happy.png" % b]
        p = _pick(*cands)
        if not p:
            return
        try:
            w, h = renpy.image_size(p)
            img = im.FactorScale(p, target / float(h))
        except Exception:
            img = p
        renpy.image(tag + " " + emo, img)
        HAVE.add(tag + " " + emo)

    for _t in BASES:
        for _e in EMOS:
            _reg(_t, _e, KR_H if _t == "krampus" else GUY_H)

    for _t in BASES:
        for _e in EMOS:
            if (_t + " " + _e) not in HAVE:
                for _a in EMOS:
                    if (_t + " " + _a) in HAVE:
                        renpy.image(_t + " " + _e, _t + " " + _a)
                        HAVE.add(_t + " " + _e)
                        break

    G_TXT   = _pick("gui/textbox.png")
    G_NAME  = _pick("gui/namebox.png")
    G_CH_I  = _pick("gui/choice_idle.png", "gui/choice_idel.png")
    G_CH_H  = _pick("gui/choice_hover.png")
    G_CH_P  = _pick("gui/choice_pressed.png")
    G_MN_I  = _pick("gui/menu_idle.png", "gui/menu_idel.png")
    G_MN_H  = _pick("gui/menu_hover.png")
    G_DIV   = _pick("gui/divider.png", "gui/diviger.png")
    G_STAMP = _pick("gui/stamp.png")
    G_CAP_I = _pick("gui/cap_idle.png")
    G_LOGO  = _pick("gui/logo.png")
    G_END = {"good": _pick("gui/end_good.png"),
             "bad": _pick("gui/end_bad.png"),
             "secret": _pick("gui/end_secret.png")}

    ICON = {
        "start":    _pick("gui/cap_idle.png"),
        "back":     _pick("gui/icon_back_idle.png"),
        "close":    _pick("gui/icon_close_idle.png"),
        "sound":    _pick("gui/icon_sound_idle.png"),
        "settings": _pick("gui/icon_settings_idle.png"),
        "star":     _pick("gui/icon_star_idle.png"),
    }
    ICON_H = {
        "start":    _pick("gui/cap_hover.png"),
        "back":     _pick("gui/icon_back_hover.png"),
        "close":    _pick("gui/icon_close_hover.png"),
        "sound":    _pick("gui/icon_sound_hover.png"),
        "settings": _pick("gui/icon_settings_hover.png"),
        "star":     _pick("gui/icon_star_hover.png"),
    }

    LOGO_ZOOM = 0.5
    if G_LOGO:
        try:
            _lw, _lh = renpy.image_size(G_LOGO)
            LOGO_ZOOM = (H * 0.30) / float(_lh)
        except Exception:
            pass

    DIV_ZOOM = 0.85
    if G_DIV:
        try:
            _dw, _dh = renpy.image_size(G_DIV)
            DIV_ZOOM = (W * 0.36) / float(_dw)
        except Exception:
            pass

    END_W = int(W * 0.285)
    END_SIZE = {}
    for _k, _ep in G_END.items():
        _h = int(H * 0.20)
        if _ep:
            try:
                _iw, _ih = renpy.image_size(_ep)
                _h = int(END_W * _ih / float(_iw))
            except Exception:
                pass
        END_SIZE[_k] = (END_W, _h)

    # ---- расстановка: сколько фигур на экране -> равномерные позиции
    ORDER = ["emil", "maxim", "egor", "daniil", "vanya", "krampus"]
    POSX = {1: [0.5],
            2: [0.28, 0.72],
            3: [0.20, 0.50, 0.80],
            4: [0.16, 0.39, 0.62, 0.85],
            5: [0.12, 0.31, 0.50, 0.69, 0.88],
            6: [0.10, 0.26, 0.42, 0.58, 0.74, 0.90]}
    EMO = dict((t, "norm") for t in ORDER)
    POS = {}
    ON = set()

    def _tf(n):
        return getattr(renpy.store, n)

    def _show(tag, x, z=1.0, extra=None):
        atl = [place(x, z)]
        if tag == "krampus" and x > 0.5:
            atl.append(fliph)
        if extra:
            atl.append(_tf(extra))
        renpy.show(tag + " " + EMO[tag], at_list=atl)
        POS[tag] = (x, z)
        ON.add(tag)

    def _drop(tag):
        if tag in ON:
            renpy.hide(tag)
            ON.discard(tag)
            POS.pop(tag, None)

    def CAST(*tags):
        for t in ORDER:
            if t not in tags:
                _drop(t)
        xs = POSX.get(len(tags), POSX[6])
        i = 0
        for t in ORDER:
            if t in tags:
                z = 1.06 if t == "krampus" else 1.0
                _show(t, xs[i], z)
                i += 1
        renpy.transition(Dissolve(0.20))

    def N():
        for t in list(ON):
            _drop(t)
        renpy.transition(dissolve)

    def S(tag, emo="norm"):
        EMO[tag] = emo
        CAST(tag)

    def D(a, b, ea=None, eb=None):
        if ea:
            EMO[a] = ea
        if eb:
            EMO[b] = eb
        CAST(a, b)

    def T3(a, b, c):
        CAST(a, b, c)

    def G(*tags):
        CAST(*tags)

    def E(tag, emo, extra=None):
        EMO[tag] = emo
        if tag in ON:
            x, z = POS[tag]
            _show(tag, x, z, extra)

    def FX(tag, extra):
        if tag in ON:
            x, z = POS[tag]
            _show(tag, x, z, extra)
            renpy.pause(0.35, hard=True)
            _show(tag, x, z)

    def HOP(*tags):
        for t in tags:
            if t in ON:
                x, z = POS[t]
                _show(t, x, z, "hop")
        renpy.pause(0.25, hard=True)
        for t in tags:
            if t in ON:
                x, z = POS[t]
                _show(t, x, z)

    ENDINGS = [
        ("trick", "ВЫ НАЕБАЛИ КРАМПУСА", "good",
         "Чай ушёл в коньячной бутылке. Крампус узнал об этом на колесе обозрения. Поздно."),
        ("tea", "КРАМПУСУ ЗАШЁЛ ЧАЙ", "good",
         "Откупились чаем открыто. Ваня договорился. Термос пожертвован, дверь закрылась вежливо."),
        ("loop", "ВЕЧНАЯ ИНВЕНТАРИЗАЦИЯ", "bad",
         "23:47 навсегда. Минус одна бутылка. Снова. Насечек под столом уже не сосчитать."),
        ("blame_emil", "ЭМИЛЬ В МЕШКЕ", "bad",
         "«Ты же эмарь. Грусть, смерть, все дела». Передумал поздно."),
        ("blame_maksim", "МАКСИМ В МЕШКЕ", "bad",
         "Брыкался, кричал, не помогло. Катка не доиграна."),
        ("blame_egor", "ЕГОР В МЕШКЕ", "bad",
         "Просил передать родным, что любит их. И не продавать барабаны."),
        ("blame_daniil", "ДАНИЛ В МЕШКЕ", "bad",
         "Не сопротивлялся — неудобно. Просил сказать родным, что любит их."),
        ("blame_vanya", "ВАНЯ В МЕШКЕ", "bad",
         "Загородил их собой, а торговался уже из мешка. Тщетно."),
        ("vrushka", "ТЫ ВРУШКА", "secret",
         "Назвался Крампусом. Крампус не оценил. Шея."),
        ("stingy", "УВЫ, НО ТЫ ЖМОТЯРА", "secret",
         "Три раза по полтиннику. Крампус посчитал это личным оскорблением."),
    ]

    if persistent.volna_endings is None:
        persistent.volna_endings = []

    def unlock(k):
        if k not in persistent.volna_endings:
            persistent.volna_endings.append(k)

    def has(k):
        return k in persistent.volna_endings

    def end_data(k):
        for e in ENDINGS:
            if e[0] == k:
                return e
        return ENDINGS[0]

    if "volna_topbar" not in config.overlay_screens:
        config.overlay_screens.append("volna_topbar")

# ---------------------------------------------------------------- ТРАНСФОРМЫ
transform place(px, pz=1.0):
    xanchor 0.5
    xpos px
    yanchor 1.0
    ypos 1.0
    zoom pz

transform hop:
    yoffset 0
    ease 0.09 yoffset -22
    ease 0.13 yoffset 0

transform shakefig:
    xoffset 0
    linear 0.04 xoffset 14
    linear 0.04 xoffset -14
    linear 0.04 xoffset 9
    linear 0.04 xoffset -6
    linear 0.04 xoffset 0

transform tremble:
    xoffset 0
    linear 0.12 xoffset 2
    linear 0.12 xoffset -2
    repeat

transform zoomslow:
    zoom 1.0
    linear 2.5 zoom 1.07

transform zoomhard:
    zoom 1.0
    linear 3.0 zoom 1.14

transform stepforward:
    zoom 1.0
    ease 0.4 zoom 1.05

transform fliph:
    xzoom -1

# ---------------------------------------------------------------- ШРИФТЫ И РАСПОЛОЖЕНИЕ
init 10 python:
    FONT_TEXT = "fonts/century.ttf"
    FONT_UI = "fonts/Angry_Birds.ttf"
    TEXT_FONT = FONT_TEXT
    NAME_FONT = FONT_UI

    gui.text_font = FONT_TEXT
    gui.name_text_font = FONT_UI
    gui.interface_text_font = FONT_UI
    gui.button_text_font = FONT_UI
    gui.choice_button_text_font = FONT_UI
    gui.label_text_font = FONT_UI
    gui.quick_button_text_font = FONT_TEXT
    gui.navigation_button_text_font = FONT_UI
    gui.history_text_font = FONT_TEXT
    gui.file_slot_text_font = FONT_TEXT
    gui.notify_text_font = FONT_TEXT
    style.default.font = FONT_TEXT
    style.button_text.font = FONT_UI

    def _volna_adjust_view_size(pwidth, pheight):
        vwidth, vheight = config.screen_width, config.screen_height
        ratio = max(1.0 * pwidth / vwidth, 1.0 * pheight / vheight)
        return (max(1, int(vwidth * ratio)), max(1, int(vheight * ratio)))

    config.adjust_view_size = _volna_adjust_view_size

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

    DLG_SIZE = int(H * 0.028)
    DLG_X = int(TB_W * 0.07)
    DLG_Y = int(TB_H * 0.22)
    DLG_W = TB_W - 2 * DLG_X
    DLG_LINE = int(H * 0.008)

    NAME_SIZE = int(H * 0.034)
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
    CHOICE_W = int(W * 0.45)
    CHOICE_PAD_X = int(W * 0.02)
    CHOICE_PAD_Y = int(H * 0.018)
    CHOICE_SIZE = int(H * 0.026)
    CHOICE_H = int(H * 0.12)
    CHOICE_SPACING = int(H * 0.006)
    gui.choice_button_width = CHOICE_W
    gui.choice_button_height = CHOICE_H
    gui.choice_button_text_size = CHOICE_SIZE

init 11:
    style gui_text:
        font TEXT_FONT

    style label_text:
        font NAME_FONT

    style prompt_text:
        font TEXT_FONT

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
        ypos 0.65
        yanchor 1.0
        spacing CHOICE_SPACING

    style choice_button:
        ysize CHOICE_H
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
        xalign 0.5
        yalign 0.5
        text_align 0.5
        layout "subtitle"
        xmaximum CHOICE_W - 2 * CHOICE_PAD_X
        color "#f4e9d8"
        hover_color "#ffcf5c"

    style quick_button_text:
        font TEXT_FONT

    style history_text:
        font TEXT_FONT

    style history_name_text:
        font NAME_FONT

    style file_slot_text:
        font TEXT_FONT

    style notify_text:
        font TEXT_FONT

    style pref_label_text:
        font NAME_FONT

    style radio_button_text:
        font NAME_FONT

    style check_button_text:
        font NAME_FONT

    style slider_button_text:
        font NAME_FONT

    style mute_all_button_text:
        font NAME_FONT

    style about_label_text:
        font NAME_FONT

    style about_text:
        font TEXT_FONT

    style game_menu_label_text:
        font NAME_FONT

    style return_button_text:
        font NAME_FONT

    style radio_label_text:
        font NAME_FONT

    style check_label_text:
        font NAME_FONT

    style slider_label_text:
        font NAME_FONT

    style history_label_text:
        font NAME_FONT

    style page_label_text:
        font NAME_FONT

    style page_button_text:
        font NAME_FONT

    style slot_button_text:
        font TEXT_FONT

    style slot_time_text:
        font TEXT_FONT

    style slot_name_text:
        font TEXT_FONT

    style confirm_prompt_text:
        font TEXT_FONT

    style confirm_button_text:
        font NAME_FONT

    style skip_text:
        font TEXT_FONT

# ---------------------------------------------------------------- ЭКРАНЫ
screen flashfx(c, t):
    zorder 200
    add Solid(c)
    timer t action Hide("flashfx", dissolve)

screen choice(items):
    style_prefix "choice"
    vbox:
        xalign 0.5
        ypos 0.65
        yanchor 1.0
        spacing CHOICE_SPACING
        for i in items:
            textbutton i.caption action i.action

screen quick_menu():
    zorder 101
    if not main_menu:
        vbox:
            xalign 0.5
            yalign 0.995
            hbox:
                spacing int(W * 0.014)
                textbutton _("Назад") action Rollback() style "quick_button"
                textbutton _("История") action ShowMenu("history") style "quick_button"
                textbutton _("Пропуск") action Skip() style "quick_button"
                textbutton _("Авто") action Preference("auto-forward", "toggle") style "quick_button"
                textbutton _("Сохранить") action ShowMenu("save") style "quick_button"
                textbutton _("Б.Сохр") action QuickSave() style "quick_button"
                textbutton _("Б.Загр") action QuickLoad() style "quick_button"
                textbutton _("Опции") action ShowMenu("preferences") style "quick_button"

screen volna_topbar():
    zorder 120
    $ s = int(H * 0.085)
    fixed:
        xanchor 1.0
        xpos (W - int(W * 0.055))
        ypos int(H * 0.035)
        xysize (s, s)
        button:
            xysize (s, s)
            padding (0, 0)
            background Solid("#00000000")
            hover_background Solid("#00000000")
            foreground (Transform(ICON["sound"], xysize=(s, s), xalign=0.5, yalign=0.5) if ICON["sound"] else Null())
            hover_foreground (Transform(ICON_H["sound"] or ICON["sound"], xysize=(s, s), xalign=0.5, yalign=0.5) if (ICON_H["sound"] or ICON["sound"]) else Null())
            action ToggleMute(["music", "sfx", "voice"])
        if is_muted():
            text "✕":
                xalign 0.5 yalign 0.5
                size int(s * 0.62)
                color "#ff4444"
                outlines [(2, "#120a08", 0, 0)]

screen volna_btn(lbl, icon, act):
    $ bw = MENU_BTN_W
    $ bh = MENU_BTN_H
    $ s = int(bh * 0.72)
    $ ipx = int(bw * 0.03)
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
            font FONT_UI
            color "#e8dcc8"
            hover_color "#ffcf5c"


screen volna_nav(lbl, icon, act):
    $ bw = int(W * 0.185)
    $ bh = int(H * 0.062)
    $ s = int(bh * 0.58)
    $ ipx = int(bw * 0.05)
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
            xpos int(bw * 0.24)
            yalign 0.5
            size int(H * 0.023)
            font FONT_UI
            color "#e8dcc8"
            hover_color "#ffcf5c"

screen main_menu():
    tag menu
    on "show" action Function(M, "krampus", 0.5, 1.5)
    add (_fit_bg(MM_BG) if MM_BG else Solid("#120a08"))
    $ n_open = len(persistent.volna_endings)
    use volna_topbar

    vbox:
        xpos int(W * 0.04)
        xsize int(W * 0.30)
        yalign 0.5
        yoffset -int(H * 0.03)
        spacing int(H * 0.004)

        if G_LOGO:
            add G_LOGO zoom LOGO_ZOOM_BIG xalign 0.5
        else:
            text "VOLNA":
                size int(H * 0.12)
                font FONT_UI
                color "#f4e9d8"
                xalign 0.5
                text_align 0.5
                outlines [(5, "#120a08", 0, 0)]
            text "С НОВЫМ ГОДОМ":
                size int(H * 0.036)
                font FONT_UI
                color "#f5a623"
                kerning int(H * 0.008)
                xalign 0.5
                text_align 0.5
                outlines [(3, "#120a08", 0, 0)]

        if G_DIV:
            add G_DIV zoom DIV_ZOOM_MENU xalign 0.5 yoffset -int(H * 0.015)

        vbox:
            spacing int(H * 0.006)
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
            font TEXT_FONT
            color "#cbb9a2"


screen navigation():
    vbox:
        xpos gui.navigation_xpos
        yalign 0.5
        spacing int(H * 0.012)
        if main_menu:
            use volna_nav("Начать", "start", Start())
        else:
            use volna_nav("История", "back", ShowMenu("history"))
            use volna_nav("Сохранить", "star", ShowMenu("save"))
        use volna_nav("Загрузить", "back", ShowMenu("load"))
        use volna_nav("Настройки", "settings", ShowMenu("preferences"))
        use volna_nav("Концовки", "star", ShowMenu("endings"))
        if _in_replay:
            use volna_nav("Закончить повтор", "close", EndReplay(confirm=True))
        elif not main_menu:
            use volna_nav("Главное меню", "back", [Function(STOPALL), MainMenu()])
        use volna_nav("Выход", "close", Quit(confirm=not main_menu))

screen endings():
    tag menu
    $ n_open = len(persistent.volna_endings)
    use game_menu(_("Концовки"), scroll="viewport"):
        vbox:
            spacing int(H * 0.026)
            text "СОБРАНО: [n_open] / 10":
                size int(H * 0.030)
                font FONT_UI
                color "#f5a623"
            grid 2 5:
                xspacing int(W * 0.025)
                yspacing int(H * 0.035)
                for e in ENDINGS:
                    $ k, title, kind, desc = e
                    $ opened = has(k)
                    $ cw, chh = END_SIZE[kind]
                    $ tcol = "#2a1a10" if kind == "good" else "#f4e9d8"
                    $ dcol = "#6b5540" if kind == "good" else "#cbb9a2"
                    fixed:
                        xysize (cw, chh)
                        if G_END[kind]:
                            add G_END[kind] xysize (cw, chh)
                        else:
                            add Solid("#1a100c") xysize (cw, chh)
                        vbox:
                            xpos int(cw * 0.10)
                            ypos int(chh * 0.28)
                            spacing int(H * 0.008)
                            text (title if opened else "? ? ?"):
                                size int(H * 0.026)
                                font FONT_UI
                                color tcol
                            text (desc if opened else "Ещё не открыта."):
                                size int(H * 0.019)
                                font TEXT_FONT
                                color dcol
                                xmaximum int(cw * 0.68)
                        if opened and G_STAMP:
                            add G_STAMP zoom 0.20 xpos (cw - int(cw * 0.035)) ypos (chh - int(chh * 0.045)) xanchor 0.5 yanchor 0.5

screen ending_card(k):
    modal True
    zorder 150
    $ e = end_data(k)
    $ s = int(H * 0.10)
    $ s2 = int(H * 0.13)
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
            null height int(H * 0.025)
            text e[1]:
                size int(H * 0.042)
                font FONT_UI
                color ("#2a1a10" if e[2] == "good" else "#f4e9d8")
                xalign 0.5
                text_align 0.5
            text e[3]:
                size int(H * 0.022)
                font TEXT_FONT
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
                        xysize (s2, s2)
                        yalign 0.5
                        imagebutton:
                            idle Transform(ICON["star"], xysize=(s2, s2))
                            hover Transform(ICON_H["star"] or ICON["star"], xysize=(s2, s2))
                            action [Hide("ending_card"), ShowMenu("endings")]

                if ICON["back"]:
                    fixed:
                        xysize (s2, s2)
                        yalign 0.5
                        imagebutton:
                            idle Transform(ICON["back"], xysize=(s2, s2))
                            hover Transform(ICON_H["back"] or ICON["back"], xysize=(s2, s2))
                            action [Hide("ending_card"), Function(STOPALL), MainMenu()]


screen input(prompt):
    modal True
    zorder 60
    frame:
        xalign 0.5
        yalign 0.30
        xsize int(W * 0.50)
        background (Frame(G_CH_I, 30, 30) if G_CH_I else Solid("#1a100ce0"))
        padding (int(W * 0.035), int(H * 0.035))
        vbox:
            spacing int(H * 0.018)
            xfill True
            text prompt:
                size int(H * 0.028)
                font FONT_UI
                color "#ffcf5c"
                xalign 0.5
                text_align 0.5
            input id "input":
                size int(H * 0.032)
                font TEXT_FONT
                color "#f4e9d8"
                xalign 0.5
                text_align 0.5

# ---------------------------------------------------------------- ПЕРЕВОД
translate russian strings:

    old "Back"
    new "Назад"

    old "History"
    new "История"

    old "Skip"
    new "Пропуск"

    old "Auto"
    new "Авто"

    old "Save"
    new "Сохранить"

    old "Q.Save"
    new "Б.Сохр"

    old "Q.Load"
    new "Б.Загр"

    old "Prefs"
    new "Опции"

    old "Load"
    new "Загрузить"

    old "Preferences"
    new "Настройки"

    old "End Replay"
    new "Закончить повтор"

    old "Main Menu"
    new "Главное меню"

    old "About"
    new "Об игре"

    old "Help"
    new "Помощь"

    old "Quit"
    new "Выход"

    old "Return"
    new "Вернуться"

    old "Begin Skipping"
    new "Начать пропуск"

    old "Stop Skipping"
    new "Остановить пропуск"

    old "Keep Skipping"
    new "Продолжить пропуск"

    old "Save Slot"
    new "Слот сохранения"

    old "Load Slot"
    new "Слот загрузки"

    old "Automatic saves"
    new "Автосохранения"

    old "Quick saves"
    new "Быстрые сохранения"

    old "Empty slot."
    new "Пустой слот."

    old "Display"
    new "Экран"

    old "Window"
    new "Окно"

    old "Fullscreen"
    new "Полный экран"

    old "Transitions"
    new "Переходы"

    old "All"
    new "Все"

    old "None"
    new "Нет"

    old "Text Speed"
    new "Скорость текста"

    old "Auto-Forward Time"
    new "Время автопрокрутки"

    old "Music Volume"
    new "Громкость музыки"

    old "Sound Volume"
    new "Громкость звуков"

    old "Voice Volume"
    new "Громкость голоса"

    old "Mute All"
    new "Выключить всё"

    old "Test"
    new "Тест"

    old "After Choices"
    new "После выбора"

    old "Unseen Text"
    new "Непрочитанный текст"

    old "Yes"
    new "Да"

    old "No"
    new "Нет"

    old "Are you sure?"
    new "Уверена?"

# ============================================================================
#  ИГРА
# ============================================================================
label start:
    $ pname = "Гость"
    $ kr_name = "Страшный чёрт"
    $ suspect = ""
    $ tips = 0
    $ searched = 0
    $ nagged = False
    $ s_counter = False
    $ s_fridge = False
    $ s_box = False
    $ N()

    scene bar with fade
    $ M("standard", 0.40, 2.0)
    $ A("city", 0.30)

    "Внимание. Автор не претендует на достоверность — ни в сюжете, ни в характерах, ни в том, как персонажи разговаривают."
    "Опыт написания текстов и сборки новелл у автора нулевой. Просьба не судить строго, понять и простить."
    "Могло быть хуже."
    "Это хотя бы не порно-фанфик."
    "Итак."
    "31 декабря. 23:00."
    "Кто-то уже сидел в кругу семьи, красный от духоты и алкоголя. Кто-то пил с друзьями под музыку, которую соседи слышали лучше, чем сами гости."
    "В квартирах пахло мандаринами, хвоей и домашней едой."
    "Все ждали одного."
    "Нового года."
    "Звенели бокалы. Столы прогибались под едой. В углах стояли нарядные ёлки, которым предстояло стоять до апреля и осыпаться к майским."
    "Все уже включили телевизоры. Страна готовилась слушать обращение президента."
    $ A("tv", 0.15)
    "Такая вот русская традиция: провожать год под речь деда из телевизора, который снова начнёт с фразы «Этот год был тяжёлым...»."
    "Ага."
    "Как и все остальные."
    "Как же так? Никогда не было — и вот опять."
    "И люди слушали. Слушали и пили, с тайной надеждой, что уж в следующем-то году всё точно будет по-другому."
    "Ведь так говорят по телевизору."
    $ AO("tv", 1.0)
    "Но."
    scene black with Fade(0.25, 0.25, 0.25)
    scene bar with Fade(0.25, 0.25, 0.25)
    "Сегодня у нас другая сказка."
    "Сказка про барменов, у которых в этот Новый год пошло не так всё, что могло пойти. Даже время."
    "Посмотрим же, что у них там случилось."

    $ AO("city", 1.0)
    $ MV(0.30)
    $ A("clock", 0.35)
    "31 декабря, 23:00. Бар «VOLNA» готовился к последнему закрытию в этом году."
    "Холодильник гудел, лампы над стойкой держали тёплый круг света, за пределами которого зал тонул в синем полумраке."
    "Пахло мандаринами, хвоей и пивом."
    "Над полками висели часы. Стрелка шла громко, с щелчком, будто каждый раз преодолевала сопротивление."
    $ AV("clock", 0.55, 0.2)
    "Охранник выпроводил последних пьяных гостей, которые наотрез отказывались уходить."
    $ AV("clock", 0.35, 0.4)
    $ X("door", 0.5)
    "Музыка стихла. Без неё тиканье часов будто стало ещё громче."
    $ MV(0.18, 1.5)
    $ AV("clock", 0.60, 0.5)
    "Бармены готовили смену к закрытию."

    $ G("emil", "maxim", "egor", "daniil", "vanya")
    $ A("barwork", 0.20)

    emil "Наконец-то все съебались."
    $ E("emil", "norm")
    emil "Жёстко нас сегодня поимели, конечно."
    maxim "Ещё бы. Полный бар одиноких людей, которым праздновать не с кем и негде, кроме бара."
    $ E("maxim", "happy")
    maxim "Я столько потерявшихся в жизни людей даже в Доте не видел."
    maxim "Я уже мысленно дома. Пьяный. Под ёлкой."
    $ E("egor", "happy")
    egor "Такой себе подарочек."
    $ E("egor", "norm")
    egor "Давайте в темпе: замываемся, закрываем кассу и по домам."
    $ E("egor", "happy")
    egor "У меня дома жена и еда. Оба остынут, ха-ха."
    $ E("daniil", "happy")
    daniil "Меня тоже дома ждут."
    daniil "Хрен уйдём ещё. Все таксисты сейчас со своими семьями."
    $ E("vanya", "happy")
    vanya "Вряд ли они все разом улетели обратно в Узбекистан."
    vanya "Вы сегодня отлично поработали. Нам даже чай хороший оставили."
    $ E("emil", "norm")
    emil "Вань... Пятёра на пятерых — это херня для Нового года."
    $ E("vanya", "angry")
    $ FX("vanya", "shakefig")
    vanya "Так. Не дизморалить мне тут."
    $ E("vanya", "norm")
    vanya "Пойду закрывать кассу."

    $ N()
    $ AV("barwork", 0.25, 0.4)
    "Каждый занялся своим делом."
    "Эмиль протирал барную стойку, Максим замывал инвентарь."
    $ X("cloth", 0.35)
    $ X("dishes", 0.30)
    "Данил расставлял бутылки по местам, Егор носил посуду."
    $ XN("bottle", 2, 0.35, 0.2)
    $ X("dishes", 0.30)
    "Все хотели домой: кто к семье, кто к друзьям, кто к одинокой бутылке. У каждого свой адрес счастья."
    "Тишину разрезал звук уведомления. Это был телефон Вани."
    $ X("phone", 0.70)
    "И этот звук не предвещал ничего хорошего."
    "Ваня опустил глаза в экран, прочитал, тихо выругался и посмотрел на ребят с сочувствием человека, который сейчас испортит им вечер."

    $ S("vanya", "angry")
    vanya "Блять..."
    $ D("vanya", "maxim", "angry", "norm")
    maxim "Мне уже страшно. Что там...?"
    $ E("vanya", "sad")
    vanya "Инвентаризация. Конец месяца. Поставили на конец смены."
    $ AV("clock", 0.70, 0.2)

    $ T3("vanya", "maxim", "emil")
    $ E("emil", "norm")
    emil "Ваня. Нет."
    $ E("emil", "angry")
    emil "Как всегда, вовремя предупреждают."
    $ E("vanya", "norm")
    vanya "Я пытался перенести. Не дали. Бухгалтерия, конец года, все дела..."
    vanya "Ладно, давайте быстро посчитаемся и по домам."
    $ E("maxim", "angry")
    maxim "Инвентаризацию — и быстро? Когда такое было?"
    $ E("maxim", "norm")
    maxim "Вань, может, пораньше некоторых отпустишь?"
    $ E("maxim", "happy")
    maxim "Например, меня."
    vanya "Ну уж нет. Страдать будут все. Вы пока договариваться будете, только время потратите. Вместе быстро посчитаем."
    vanya "За работу, девочки!"

    $ N()
    $ AV("clock", 0.35, 0.4)
    "Спорить действительно было бессмысленно, и все это понимали."
    "Считали оперативно. Остатки пива, бутылированный алкоголь, заготовки, настойки, расходники."
    "Ваня писал в ведомость, шевеля губами. Эмиль переливал содержимое бутылок в мерник, Максим называл числа и порой сбивался от усталости."
    $ X("pen", 0.30)
    $ X("pour", 0.30)
    "Сопровождалось это недовольным, усталым ворчанием, конечно же."
    $ A("grumble", 0.15)
    "{i}Стук.{/i}"
    $ X("thud", 0.60)
    $ AALL(0.2)
    $ SHAKE()
    "Глухой удар из-под дальнего столика."
    "Пять человек замерли с бутылками в руках и посмотрели в тень под столом."
    "Оттуда донеслось недовольное, сонное мычание."
    "Фигура медленно поднялась, ударилась затылком о столешницу ещё раз, сказала «ай» и, щурясь от света, посмотрела на барменов."
    $ X("thud", 0.30)
    "Это был постоянник. Тот самый, который обычно молчал с бокалом пива на одном и том же месте и оставлял хорошие чаевые."
    "Никто не помнил, чтобы он приходил сегодня. Никто не помнил, чтобы он уходил."
    $ X("pulse", 0.20)
    "Представься, пожалуйста."
    $ A("clock", 0.35)
    jump ask_name

label ask_name:
    $ X("ui", 0.5)
    $ raw = renpy.input("Представься, пожалуйста.", length=16, default="").strip()
    $ nm = raw.lower().replace("ё", "е")

    if nm == "крампус":
        jump ending_vrushka

    $ known = {"егор": "egor", "эмиль": "emil", "максим": "maxim", "ваня": "vanya", "данил": "daniil", "даниил": "daniil"}

    if nm in known:
        $ who = known[nm]
        $ S(who, "angry")
        $ FX(who, "shakefig")
        if who == "egor":
            egor "Нет, это я Егор. Придумай себе своё имя, гений."
        elif who == "emil":
            emil "Нет, это я Эмиль. Придумай себе своё имя, гений."
        elif who == "maxim":
            maxim "Нет, это я Максим. Придумай себе своё имя, гений."
        elif who == "vanya":
            vanya "Нет, это я Ваня. Придумай себе своё имя, гений."
        else:
            daniil "Нет, это я Данил. Придумай себе своё имя, гений."
        $ N()
        jump ask_name

    if raw == "":
        $ pname = "Постоянник"
    else:
        $ pname = raw
    jump scene2

label scene2:
    scene bar
    $ D("vanya", "emil", "norm", "norm")
    $ A("clock", 0.35)

    "[pname] спал здесь, кажется, часа два."
    "В баре сегодня было много людей, его любимое место заняли, и он сел в угол за стол. Напился. Уснул. Скатился под стол."
    "Никто и не заметил."
    "Бывает."
    vanya "Так. [pname], давай-ка домой, мы закрыты уже."
    me "Да никто меня там не ждёт. Давно уже."
    $ PAUSE(1.0)
    "Это было сказано легко, будто уже принял для себя эту правду и не видит в ней ничего печального."
    emil "Ну а нам закрываться надо. Давай домой."
    me "Я понял. Понял... Щас."
    "[pname] достал из куртки кошелёк, заглянул в него и тяжело вздохнул."
    $ X("cloth", 0.35)
    $ X("sigh", 0.45)
    "Он решил оставить чаевые, чтобы ему позволили остаться ещё немного и чтобы кто-то хоть ещё раз сегодня окликнул его по имени."

label tips_menu:
    $ X("ui", 0.5)
    $ MV(0.20, 1.0)
    menu:
        "Чаевые"
        "50 рублей":
            $ tips += 1
            if tips >= 3:
                jump ending_stingy
            jump tips_small
        "10 000 рублей":
            jump tips_big

label tips_small:
    $ G("emil", "maxim", "egor", "daniil", "vanya")
    if tips == 1:
        python:
            for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
                E(_t, "norm")
    else:
        python:
            for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
                E(_t, "sad")
        $ MV(0.15)
    $ AV("clock", 0.60, 0.3)
    vanya "..."
    $ PAUSE(0.4)
    emil "..."
    $ PAUSE(0.4)
    maxim "..."
    $ PAUSE(0.4)
    egor "..."
    $ PAUSE(0.4)
    daniil "..."
    $ PAUSE(0.4)
    jump tips_menu

label tips_big:
    $ G("emil", "maxim", "egor", "daniil", "vanya")
    python:
        for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
            E(_t, "happy")
    $ X("cloth", 0.30)
    $ MV(0.50)
    $ HOP("emil", "maxim", "egor", "daniil", "vanya")
    "Купюры легли в банку чаевых двумя крупными купюрами."
    "За весь вечер полный зал людей оставил пять тысяч. Один спящий человек под столом — вдвое больше."
    "Ваня посмотрел на деньги, потом на [pname], и в его лице впервые за смену что-то дрогнуло."
    maxim "Вот это другой разговор!"
    $ E("vanya", "norm")
    vanya "Ладно, посиди тут, пока мы считаемся. Но наливать ничего не будем."
    me "Да без б, у меня всё с собой."
    "[pname] достал из внутреннего кармана термос. Сталь была тёплой, как грелка, и вся в мелких вмятинах. Кажется, этот термос падал чаще, чем его владелец."
    $ X("cloth", 0.35)
    "Он открутил крышку, и пошёл густой пар."
    $ E("emil", "norm")
    emil "Что-то крепкое?"
    me "Крепкое. Чифир."
    $ X("swallow", 0.45)
    $ X("sigh", 0.45)
    "[pname] сделал глоток и удовлетворённо выдохнул."

    $ N()
    $ A("barwork", 0.20)
    $ A("clock", 0.40)
    "Бармены продолжили считаться. Часы над кассой щёлкали. Холодильник гудел. Всё было на своих местах."
    "23:40. Всё было подсчитано, и Ваня стоял с ведомостью и напряжённым лицом человека, у которого цифра не сходится, а значит, смена ещё не закончилась."
    $ AV("clock", 0.60, 0.4)
    $ MV(0.25, 1.5)

    $ S("vanya", "sad")
    vanya "У нас бутылка коньяка пропала. Вы точно всё посчитали?"
    $ X("pulse", 0.30)
    $ D("vanya", "emil", "sad", "norm")
    emil "В смысле пропала?"
    $ E("vanya", "norm")
    vanya "В прямом. Я пересчитал дважды, обошёл всё, заглянул даже в мусорку. Нет её. Признавайтесь, кто видел последней?"
    $ X("cloth", 0.25)

    $ G("emil", "maxim", "egor", "daniil", "vanya")
    $ E("maxim", "norm")
    maxim "Да хуй его знает... Я не видел."
    $ E("egor", "norm")
    egor "Без понятия."
    $ E("daniil", "norm")
    daniil "Может, погрешность? Усушка там... Или наливали слишком много."
    daniil "Погрешность! Вы джиггером-то когда в последний раз пользовались?"
    vanya "У нас не так часто его берут, чтобы такая погрешность была. Целая бутылка, Дань."
    vanya "Может, кто-то {sc=4}СЛУЧАЙНО{/sc} выпил?"
    $ E("emil", "norm")
    emil "Ууу, понеслась..."
    $ E("emil", "happy")
    emil "В истории России такие моменты назывались «предпосылки смуты»."
    $ E("maxim", "angry")
    maxim "Не умничай. Ты первый под подозрением."
    $ E("emil", "angry")
    emil "Я? С чего бы это?"

    $ N()
    $ A("argument", 0.20)
    "Они выясняли это долго. Кто где стоял, кто куда отходил, кто с кем курил."
    "Спорили, подкалывали друг друга, злились, вспоминали прошлые смены и прошлые пропажи."
    "Никто не признался."
    "Это ни к чему не привело."
    $ AO("argument", 0.6)

    $ S("vanya", "norm")
    vanya "Успокоились. По камерам смотреть долго, а когда он пропал — неизвестно. Я сейчас с этим ебаться не хочу."
    $ X("ui", 0.4)
    $ A("clock", 0.40)

    menu:
        "Кто выпил коньяк?"
        "Эмиль":
            $ suspect = "emil"
            $ D("emil", "maxim", "sad", "happy")
            emil "Я? Да вы гоните."
            maxim "Да-да, а кто вчера пьяный на смене был?"
            $ E("emil", "angry")
            emil "Клевета! Меня гость угостил. Я пью — мне оставляют чай!"
            maxim "Продажная ш..."
            $ E("emil", "happy")
            emil "Мы все тут такие! Это же общепит."
            "Перебил Эмиль, не давая Максиму закончить фразу."
        "Максим":
            $ suspect = "maxim"
            $ D("maxim", "egor", "happy", "happy")
            maxim "Я? Я упиваюсь только женщинами. И не ворую у своих!"
            egor "А женщины об этом знают?"
            $ E("maxim", "norm")
            maxim "Спроси у мамы."
            $ E("egor", "norm")
            egor "Понахватался из своей Доты..."
        "Егор":
            $ suspect = "egor"
            $ D("egor", "daniil", "norm", "happy")
            egor "Я взрослый, женатый человек. Мне вообще напиваться нельзя."
            daniil "Ну как же. Всё в дом, всё в дом."
            $ E("egor", "happy")
            egor "Не такие от меня жена подарки ждёт. Не надо мне тут..."
        "Данил":
            $ suspect = "daniil"
            $ D("daniil", "emil", "norm", "happy")
            daniil "Меня зимняя хандра меньше всех коснулась! Это точно не я."
            emil "Ну знаешь... В тихом омуте..."
            $ E("daniil", "happy")
            daniil "Это не про меня."
        "Ваня":
            $ suspect = "vanya"
            $ D("vanya", "maxim", "norm", "happy")
            vanya "..."
            maxim "Отмалчиваешься?"
            vanya "Серьёзно?"
            vanya "Если бы я взял, я бы аккуратно списал. Вы бы даже не поняли."
            maxim "Хитрый жук."
    jump scene3

label scene3:
    $ N()
    $ SHAKE()
    scene bar_bw with Dissolve(0.8)
    $ MV(0.12, 1.5)
    $ AO("clock", 0.1)
    "Музыка пропала полностью."
    "Холодильник перестал гудеть."
    "Капля воды из крана, которая должна была вот-вот упасть, будто застыла. Наступала тяжёлая, давящая, неестественная тишина."
    $ A("ring", 0.08)
    $ PAUSE(1.5)
    "Гирлянда замерла на полувспышке."
    "Часы щёлкнули один раз. И встали."
    $ X("clock", 0.70)
    "{sc=4}23:47{/sc}"

    $ T3("maxim", "egor", "daniil")
    $ E("maxim", "norm", "tremble")
    maxim "Это что сейчас было? Где свет?"
    $ E("egor", "norm")
    egor "Электричество скакануло. Здание старое, проводка старая. Знак, что пора по домам."
    $ E("daniil", "sad")
    daniil "Егор. Холодильник не гудит, но светится. А часы стоят. Это не проводка..."
    daniil "Как-то резко холодно стало..."
    $ X("wind", 0.25)
    $ X("sigh", 0.30)

    $ D("emil", "vanya", "norm", "norm")
    emil "Тише. Вы слышали..?"
    $ X("chain_far", 0.15)
    vanya "Какого.."

    $ N()
    $ SHAKE(True)
    $ M("krampus", 0.60, 0.3)
    scene bar_red with Dissolve(0.6)
    $ AO("ring", 0.5)
    "С улицы донёсся звон цепи. Тяжёлой, влажной, будто её волокли по мокрому асфальту."
    $ X("chain", 0.50)
    "Звено ложилось на звено неторопливо, с оттяжкой. Кто-то, кто волочил её, явно не торопился. Он знал, что никто не уйдёт раньше, чем ему нужно."
    $ X("chain", 0.65)
    "К цепи присоединились шаги. Медленные, тяжёлые. Пол под ними отзывался дрожью, и в стойке тихо дребезжало стекло."
    $ XN("steps", 3, 0.55, 1.2)
    $ X("fridge", 0.15)
    "Бармены затаили дыхание и посмотрели на дверь."

    $ D("vanya", "maxim", "norm", "sad")
    vanya "Замрите. Ни звука."
    maxim "Мы что, в дешёвом ужастике...?"

    scene bar_dark
    $ N()
    $ X("door", 0.90)
    $ SHAKE(True)
    $ FLASH("#ffffff", 0.10)
    "Красный свет протёк сквозь щели двери и разлился по полу."
    "Дверь распахнулась сама. С такой силой, что створка ударилась о стену, и по стеклу пошла тонкая белая трещина."
    $ X("crack", 0.60)
    "Первым вошёл холод и скользнул по полу, лёг на ноги, а затем поднялся по спинам."
    $ X("wind", 0.40)
    "За холодом пришёл запах. Мокрая шерсть. Железо. Погребной лёд. Земля. И под всем этим что-то мерзкое, сладковатое, гниющее."
    $ A("drone", 0.20)
    "Никто не закричал. Крик требует вздоха, а дышать глубоко сейчас никто не хотел. Вдохнуть пробившиеся ароматы означало стошнить сегодняшний ужин на только что вымытый пол."

    scene bar_red with Dissolve(0.6)
    $ A("beast", 0.60)
    $ S("krampus", "norm")
    "Шаги приблизились. Дыхание стало слышно отчётливо — животное, влажное, с присвистом в глубине груди, будто дышали прямо у уха."
    "В проёме стояло нечто. Бараньи рога, обросшие у основания старой грязью. Шерсть, слипшаяся от растаявшего снега, грязный мешок за плечом, массивная цепь в кулаке."
    $ X("sack", 0.45)
    $ X("chain", 0.45)
    "Глаза существа бешено метались от человека к человеку."
    $ kr_name = "Страшный чёрт"
    krampus "Кто-то плохо вёл себя в этом году."
    $ E("krampus", "sad")
    krampus "Праздник окончен. Настало время платить по счетам."
    $ E("krampus", "sad", "zoomslow")

    $ D("krampus", "emil", "sad", "norm")
    emil "Твою мать! Шурале!!!"
    $ FX("emil", "shakefig")
    $ E("krampus", "angry")
    $ FX("krampus", "shakefig")
    $ SHAKE()
    $ X("chain", 0.70)
    $ MV(0.80)
    krampus "Я.. КТО? Шурале?!"
    krampus "Ты серьёзно сравнил владыку зимнего солнцестояния с лесным щекотуном из-под Казани?!"
    $ kr_name = "Крампус"
    krampus "{sc=5}Я КРАМПУС!{/sc} Древний ужас Йоля! Перепутать МЕНЯ с татарским лешим...?! У вас тут в Поволжье совсем со сказками плохо, да? Где мои Альпы, где снег, где уважение к классике?!"
    $ E("krampus", "sad")
    krampus "Вы все очень плохо вели себя в этом году. И я пришёл по ваши души."
    $ E("krampus", "happy")
    krampus "Сегодня меня ждёт пир!"

    $ N()
    "Крампус медленно подошёл к стойке. Положил на неё ладонь. Когти легли на дерево с тихим скрипом, и лак под ними побелел."
    $ XN("steps", 3, 0.55, 0.5)
    "Он облизнулся. Язык был длинный, тёмный, и двигался слишком свободно в его уродливой пасти."
    "Глаза метались по лицам барменов, задерживаясь на каждом ровно настолько, чтобы человек успел понять: Крампус уже мысленно обгладывает их косточки."
    "Он выбирал порядок подачи."
    $ A("heartbeat", 0.25)

    $ D("krampus", "vanya", "happy", "sad")
    vanya "Вот чёрт... Сначала недостача, теперь смерть. Это официально самый худший Новый год."
    $ E("krampus", "norm")
    krampus "Перед тобой сам Крампус, смертный. А ты переживаешь о какой-то недостаче? Неужели она страшнее меня?"
    $ E("vanya", "norm")
    vanya "Ну целая бутылка коньяка пропала. Там возиться потом с этим, отчитываться, списывать... Ещё и с зарплаты спишут. Один гемор."
    vanya "Смерть — это один раз. А инвентаризация каждый месяц. Может, смерть — это даже подарок..."
    "Крампус опешил. Он замер, чуть склонив голову набок."
    $ PAUSE(1.0)
    "Потом хрипло рассмеялся и посмотрел на Ваню бешеными, почти довольными глазами."
    $ X("laugh", 0.55)
    $ E("krampus", "happy")
    krampus "В таком случае, у меня для вас есть наказание хуже, чем смерть!"

    $ S("krampus", "happy")
    $ E("krampus", "happy", "zoomhard")
    $ E("krampus", "norm")
    krampus "У вас теперь будет вечная инвентаризация с вечной недостачей!"
    krampus "Вы останетесь в этом месте, в этом времени, без возможности выйти отсюда."
    $ E("krampus", "happy")
    krampus "{sc=8}НАВСЕГДА!{/sc}"
    $ SHAKE(True)
    $ X("sub", 0.85)
    $ MV(0.90)

    $ N()
    "Крампус разразился диким хохотом, довольный своей проказой до глубины души."
    $ X("laugh", 0.80)
    $ X("fridge", 0.30)
    "Лучшим наказанием, чем смерть, могут быть только вечные страдания."
    "Бармены переглянулись. В их глазах впервые проскочила тень настоящего ужаса. Они представили это во всех красках."
    "Ваня сделал шаг вперёд, загораживая собой ребят."

    $ D("krampus", "vanya", "happy", "norm")
    $ E("vanya", "norm", "stepforward")
    $ MV(0.40)
    vanya "Погоди, давай подумаем. Ну накажешь ты нас. И что? Тебе-то с этого какая выгода? Если бы ты ещё съел нас — оно понятно. А тут..."
    vanya "Зачем тогда вообще приходил? Пакостить? Ты же дух Йоля, а не мелкий бес."
    vanya "Я вот что предлагаю. Давай мы подарим тебе от всей души бутылочку алкоголя, а ты нас простишь на этот раз. Что скажешь?"
    $ E("krampus", "angry")
    $ FX("krampus", "shakefig")
    $ X("chain", 0.65)
    krampus "Решил откупиться от меня своим дешёвым пойлом? За кого ты меня держишь?!"
    "Все замолчали. Кто-то зажмурился, кто-то перестал дышать."
    $ AV("heartbeat", 0.40, 0.4)
    "В глазах Крампуса вспыхнула искра интереса."
    "Улыбка расползлась по его лицу медленно, как трещина по льду, и обнажила острые зубы, которых было уж слишком много."
    $ X("crack", 0.20)
    $ E("krampus", "happy")
    krampus "А знаешь что? А давай! Подари мне пропавшую полную бутылку коньяка — и можешь считать, что я пощадил вас. На этот раз."
    krampus "Всё равно вы не сможете найти того, чего нет, и застрянете во временной петле!"
    krampus "ХАХХАХАХАХА!"
    $ X("laugh", 0.75)
    $ E("vanya", "norm")
    vanya "Мы найдём!"
    $ E("vanya", "sad")
    vanya "Только, возможно, эту бутылку кто-то выпил..."
    $ E("krampus", "angry")
    krampus "Тогда я съем того, в ком мой обещанный коньяк! Ищите!"
    $ SHAKE(True)
    $ X("chain", 0.70)

    $ N()
    $ MV(0.50)
    $ AO("beast", 1.0)
    $ AO("heartbeat", 1.0)
    "Так в баре «VOLNA» началась настоящая игра на выживание."
    "Бармены перерывали полки, склад, кухню, ящики с заготовками и холодильник."
    $ A("rummage", 0.25)
    "Двигались они быстро и молча, в надежде найти то, чего вероятно уже давно не было."
    "[pname] затаился в углу, за дальним столиком, наблюдал за этой картиной и тихо попивал чай из термоса."
    $ X("swallow", 0.15)
    "Он заметил простую вещь, которую в панике не заметил никто: коньяк — не единственная тёмная жидкость в этом помещении."
    $ X("ting", 0.20)
    $ AO("rummage", 0.6)

label search_menu:
    $ N()
    $ MV(0.50)
    if searched >= 3 and not nagged:
        $ nagged = True
        $ S("krampus", "angry")
        krampus "{sc=5}ПОТОРОПИТЕСЬ!{/sc} У меня ещё четыре бара и один корпоратив."
        $ X("chain", 0.60)
        "Он посмотрел на стоящие часы и нетерпеливо начал отстукивать ритм когтем по деревянной поверхности."
        $ XN("thud", 3, 0.30, 0.25)
        $ N()
    $ X("ui", 0.45)
    menu:
        "Где ищем?"
        "Под стойкой" if not s_counter:
            $ s_counter = True
            $ searched += 1
            jump s4a
        "В холодильнике" if not s_fridge:
            $ s_fridge = True
            $ searched += 1
            jump s4b
        "В коробке с гирляндами" if not s_box:
            $ s_box = True
            $ searched += 1
            jump s4c
        "Под ёлкой":
            jump scene5
        "Сказать, что не нашли":
            jump ending_loop
        "Сдать того, кто выпил":
            jump blame_pick

label s4a:
    $ D("emil", "maxim", "sad", "happy")
    "Эмиль залез под стойку с фонариком телефона. Оттуда донеслось шуршание и тихий мат."
    $ X("ui", 0.30)
    $ X("cloth", 0.25)
    emil "Тут только чеки за март. И что-то липкое. Я не буду это трогать..."
    maxim "Оближешь за косарь?"
    $ E("emil", "angry")
    emil "Нет."
    $ E("maxim", "norm")
    maxim "Воняешь слабостью."
    jump search_menu

label s4b:
    $ D("maxim", "egor", "sad", "happy")
    "Максим открыл холодильник."
    $ X("fridge", 0.60)
    maxim "Тут только пиво."
    egor "Зачем мы вообще сюда полезли? Коньяку не место в холодосе. Это знают все, кто работает за баром. Иначе б не работали..."
    $ E("maxim", "norm")
    maxim "Ну знаешь, лучшее место, чтобы спрятать, — это место, где никто не станет искать."
    jump search_menu

label s4c:
    $ D("egor", "daniil", "norm", "angry")
    "Егор поднял коробку. Из неё высыпалась мишура и что-то круглое, стукнувшее по полу глухо."
    $ XN("cloth", 2, 0.30, 0.15)
    $ X("thud", 0.45)
    egor "Что-то упало."
    daniil "Чья-то совесть, наверное. За выпитый коньяк."
    "Это был красный ёлочный шар. Он укатился под стойку, и пока его пытались достать, кто-то из барменов заметил под ёлкой странный отблеск."
    $ X("ting", 0.45)
    $ FLASH("#ffcf5c", 0.18)
    jump search_menu

label scene5:
    $ D("vanya", "emil", "norm", "norm")
    vanya "Там."
    emil "Где там?"
    vanya "Под ёлкой. За нижней веткой."
    $ N()
    "Ваня отодвинул ветку, иглы осыпались ему на рукав."
    $ X("cloth", 0.30)
    "За мишурой стояла бутылка из-под коньяка."
    $ X("ting", 0.55)
    $ MV(0.30)
    "Пустая."
    $ PAUSE(0.8)
    "Пробка на месте, этикетка целая, ни трещины, ни скола."
    "Кто-то точно выпил её и поставил под ёлку."
    "Такой себе подарок, а?"
    "Бармены собрались в круг и зашептались."
    $ A("whisper", 0.20)

    $ G("emil", "maxim", "egor", "daniil", "vanya")
    $ E("vanya", "norm")
    vanya "Вот она."
    $ E("emil", "sad")
    emil "Пустая."
    $ E("maxim", "angry")
    maxim "Выпить втихую и спрятать под ёлку? Очень по-взрослому, ребят."
    $ E("egor", "norm")
    egor "Отстой..."
    $ E("daniil", "norm")
    daniil "И что теперь делать?"
    vanya "Без понятия... Ему нужна именно эта бутылка. Ещё и полная."

    "[pname] попытался привлечь их внимание. Видимо, у него появилась идея."
    me "Кхм."
    $ X("cough", 0.35)
    "Ноль внимания."
    me "Кхм-кхм."
    $ XN("cough", 2, 0.50, 0.18)
    "[pname] покашлил снова. Никто не повернулся. Даже Крампус."
    me "{sc=6}КХЕ-КХЕ!{/sc}"
    $ X("cough_l", 0.85)
    $ X("sub", 0.55)
    $ SHAKE(True)
    "Бармены наконец обернулись в сторону [pname] немного раздражённо."
    $ HOP("emil", "maxim", "egor", "daniil", "vanya")
    me "Эй, пс... Мужики... Есть идея..."
    "[pname] взглядом указал на термос. Потом на бутылку. Потом снова на термос."
    "Намёк был понятен: цвет чая идеально проходил под коньяк."
    $ X("ting", 0.40)
    $ AO("whisper", 0.6)

    $ X("ui", 0.45)
    menu:
        "Что делаем?"
        "Тайно налить чай в эту бутылку и подсунуть":
            jump ending_trick
        "Предложить ему чай вместо коньяка":
            jump ending_tea
        "Сказать, что коньяка нет":
            jump ending_loop
        "Сдать того, кто выпил":
            jump blame_pick

label ending_trick:
    "Все переглянулись. И на пяти лицах одновременно проступило озарение."
    $ X("ting", 0.45)
    $ HOP("emil", "maxim", "egor", "daniil", "vanya")
    $ G("maxim", "emil", "egor", "vanya")
    $ E("maxim", "happy")
    maxim "Точно! Намёк понят."
    $ E("maxim", "norm")
    maxim "Или не понят... Объясните."
    me "Наливаем чай в бутылку. Отдаём под видом коньяка."
    $ E("emil", "sad")
    emil "А если проверит? Он же... это. Древний ужас. У него нюх, наверное, как у собаки."
    $ E("vanya", "norm")
    vanya "Действуем на свой страх и риск."
    $ E("emil", "norm")
    emil "Так может, перельём сюда какой-нибудь дешёвый коньяк?"
    vanya "Ты что, самый умный?"
    vanya "Да пошёл он."
    vanya "Довыебывался."
    $ FX("vanya", "shakefig")
    $ E("egor", "happy")
    egor "Это самая тупая идея за год. И одновременно самая гениальная. Газ."
    $ N()
    $ MV(0.25)
    "[pname] незаметно передал термос под стойкой."
    $ X("cloth", 0.30)
    "Бармены прикрылись дверцей холодильника и начали свою маленькую аферу."
    $ X("fridge", 0.25)
    "Данил держал бутылку и воронку, Эмиль светил телефоном."
    $ X("ui", 0.25)
    "Чай шёл густой, тёмной струёй, и в бутылке он выглядел именно так, как должен выглядеть коньяк."
    $ X("pour", 0.55)
    $ PAUSE(1.2)
    "Цвет подходил идеально."
    "Пробку закрутили."

    $ T3("krampus", "vanya", "emil")
    $ MV(0.60)
    $ E("krampus", "sad")
    krampus "Ну?"
    $ E("vanya", "norm")
    vanya "Нашли. Вот. Целая. Под ёлкой стояла, за веткой."
    "Ваня держал бутылку за дно, чуть наклонив к себе, уже сомневаясь в своей затее."
    "Крампус взял её двумя когтями, грубо открыл пробку и поднёс к морде."
    $ X("take", 0.50)
    $ XN("sniff", 2, 0.50, 0.35)
    $ A("heartbeat", 0.45)
    $ E("krampus", "norm")
    krampus "Пахнет странно."
    $ PAUSE(1.0)
    vanya "Выдержка. Дуб. Чайная нота."
    $ E("krampus", "angry")
    $ FX("krampus", "shakefig")
    krampus "Чайная нота в коньяке?"
    $ E("emil", "happy")
    emil "Крафтовый. Стыдно не знать. Малая партия, ручной сбор, всё вот это. Как ТЫ, древний ужас, можешь такого не знать?"
    "Пристыдить Крампуса и загазлайтить его? Хороший план, Эмиль."
    $ E("krampus", "happy")
    krampus "Всё я знаю. Я такое пил уже однажды! И не смей так говорить со мной! Помни, смертный, ты в моём списке на самой первой странице."
    $ FX("krampus", "shakefig")
    $ X("chain", 0.55)
    krampus "Так и быть, на этот раз прощаю. Но в следующем году вы так легко не отвертитесь!"
    $ N()
    $ AO("heartbeat", 0.8)
    "Крампус сунул бутылку в мешок и, не прощаясь, направился к двери."
    $ X("sack", 0.55)
    $ X("steps", 0.55)
    "Дверь громко захлопнулась, а трещина на стекле разошлась ещё больше."
    $ X("door", 0.90)
    $ X("crack", 0.55)
    $ SHAKE()

    scene bar with Dissolve(1.2)
    $ M("standard", 0.45, 1.5)
    $ A("clock", 0.40)
    $ AO("drone", 1.2)
    "Часы снова пошли. 23:58."
    "Холодильник снова продолжил гудеть, гирлянда домигнула свою прерванную вспышку."
    "Максима затрясло первым. Он сел на корточки у холодильника и засмеялся тонко, не своим голосом. Адреналин начал отступать, принося осознание того, что только что случилось."
    $ X("sigh", 0.45)
    $ T3("vanya", "daniil", "maxim")
    $ E("maxim", "happy", "tremble")
    $ E("vanya", "norm")
    vanya "Никто ж не поверит... Давайте спишем бутылку, похуй, пусть вычтут из зп у каждого."
    $ E("daniil", "norm")
    daniil "Нужно будет чекнуть камеры, может, что и записало."
    $ E("vanya", "happy")
    vanya "Ну да, время встало, а камеры — нет."
    "С сарказмом кинул Ваня."
    vanya "Предлагаю не трепаться об этом, а то нас всех как шизов прикроют."
    $ E("vanya", "norm")
    vanya "Бутылку списал как разбитую. Всё."
    $ X("pen", 0.45)
    maxim "Так точно, товарищ начальник."

    $ M("good", 0.55, 2.0)
    $ G("emil", "maxim", "egor", "daniil", "vanya")
    python:
        for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
            E(_t, "happy")
    egor "Всё, мужики. С новым годом."
    daniil "С новым. Мне пора. Меня уже ждут, опаздываю."
    emil "С новым. Желаю всем дожить до февраля. И хорошо вести себя в новом году."
    maxim "С новым годом! Наконец-то этот день закончился. Ваня, вызывай развоз скорее."
    vanya "Постараюсь... Надеюсь, поймаем машину. Тариф сейчас как за перелёт."
    $ X("ui", 0.35)
    $ E("daniil", "norm")
    daniil "[pname], а ты как? Домой?"
    me "Пойду покошмарю другие бары. Крампус говорил, что собирается заглянуть ещё в несколько заведений. Посмотрю шоу. Всяко лучше, чем одному дома."
    "Никто не стал его отговаривать. Все понимали."
    "Бармены обменялись поздравлениями, обнялись, закурили и, обсуждая эти дикие события, стали ждать такси у окна."
    $ X("cloth", 0.30)
    $ X("lighter", 0.40)
    $ X("sigh", 0.35)
    "Куранты они услышали уже стоя на улице. Никто не успел домой до полуночи."
    scene street with Dissolve(1.5)
    $ N()
    $ X("chimes", 0.40)
    $ X("snow", 0.45)
    $ A("city", 0.35)
    "Но все добрались туда, где было их место. Их дом."
    $ X("phone", 0.35)

    $ S("krampus", "happy")
    "А в это время на самой высокой точке колеса обозрения сидел Крампус."
    "Кабинка под ним покачивалась, жалобно скрипя под весом чудовища."
    $ X("ferris", 0.30)
    $ A("wind", 0.30)
    "Весь город был как на ладони: сетки окон, красные точки салютов, чёрная полоса реки. Толпы людей у центральной ёлки, у подъездов и у баров, которые работали всю новогоднюю ночь."
    $ AV("city", 0.30, 0.5)
    "Ему было хорошо. Он честно отработал год. Он заслужил этот вид и эту бутылку."
    krampus "Ну. За год, за послушных людей, за меня."
    $ N()
    "Он выбил пробку когтем. Она улетела в темноту и, вероятно, до сих пор лежит где-то на набережной."
    "Крампус сделал долгий глоток."
    $ MV(0.15, 0.5)
    $ AO("city", 0.8)
    $ X("swallow", 0.70)
    $ PAUSE(1.2)
    $ S("krampus", "norm")
    krampus "..."
    "Он не двигался. Ветер шевелил шерсть на его плече. Внизу хлопнул салют, и на секунду его рога стали золотыми."
    $ X("firework", 0.55)
    $ FLASH("#ffcf5c", 0.20)
    $ E("krampus", "norm", "zoomslow")
    $ E("krampus", "sad")
    krampus "Это чай?"
    "Он посмотрел в горлышко, потом на этикетку, потом снова в горлышко."
    $ M("krampus", 0.7, 0.3)
    $ E("krampus", "angry")
    krampus "{sc=7}ЭТО ЧАЙ.{/sc}"
    $ FX("krampus", "shakefig")
    krampus "{sc=10}АХ ВЫ ЧЕРТИ!{/sc}"
    $ SHAKE(True)
    $ FLASH("#ff2a2a", 0.25)
    $ X("sub", 0.85)
    "Рёв прокатился над набережной."
    "Где-то далеко, в пяти разных точках города, пять барменов одновременно чихнули."
    $ XN("sneeze", 5, 0.45, 0.12)
    "И один раз [pname]."
    $ PAUSE(0.5)
    $ X("sneeze", 0.55)
    $ eid = "trick"
    jump finish

label ending_tea:
    $ N()
    $ MV(0.40)
    me "Подожди. У нас есть альтернатива. Чай."
    $ D("maxim", "vanya", "happy", "norm")
    maxim "Дать Крампусу чай вместо коньяка? Вы рофлите? Он нас за это в мешок утрамбует."
    vanya "Я поддержу. Я умею договариваться. Даже с нечистью."
    $ S("krampus", "norm")
    krampus "Что это?"
    me "Новогодний коньяк. Ты такой точно не пробовал. Настаивался на чайных пакетиках."
    "[pname] открутил крышку термоса. Из него пошёл горячий пар, обжигающий нос."
    $ X("cloth", 0.30)
    "Крампус наклонился. Его ноздри раздулись, а уши по-звериному дёрнулись."
    $ XN("sniff", 3, 0.50, 0.30)
    $ D("krampus", "emil", "sad", "sad")
    krampus "Это чай?"
    emil "Это чай."
    $ E("krampus", "norm")
    krampus "Пахнет вашим отчаянием."
    $ D("krampus", "maxim", "norm", "happy")
    maxim "Как и весь бар."
    $ N()
    "Крампус взял термос двумя когтями и сделал глоток."
    $ X("take", 0.45)
    $ AALL(0.3)
    $ X("swallow", 0.55)
    $ PAUSE(1.5)
    "Бар замер. Пять человек смотрели на древний ужас, который пробовал чифир. Редкое зрелище."
    "Он смаковал жидкость долго и наконец-то проглотил."
    $ X("swallow", 0.55)
    $ D("krampus", "egor", "happy", "happy")
    krampus "Горчит. Но сойдёт."
    $ X("sigh", 0.35)
    egor "Норм тема, да? Лучше всякого алкоголя. Греет тело в мороз и душу в одинокий праздник."
    $ E("krampus", "sad")
    krampus "Навеивает воспоминаний. В Альпах был пастух. Он ставил котёл на угли перед каждым новым годом и заваривал чай так же крепко. Каждый год я приходил за его детьми."
    $ MV(0.20, 1.5)
    krampus "А он всегда наливал мне чай и просил не забирать его сорванцов."
    "Он сказал это задумчиво, предаваясь своим тёплым воспоминаниям, но тут же выпрямился, вернув лицу положенную злость."
    $ MV(0.50, 1.0)
    $ FX("krampus", "shakefig")
    krampus "Считай, вы откупились в этом году."
    $ D("krampus", "vanya", "sad", "norm")
    vanya "Договорились."
    $ N()
    "Крампус забрал термос целиком, сунул его в мешок и направился к выходу."
    $ X("sack", 0.50)
    $ X("steps", 0.50)
    "У двери он остановился. Не оборачиваясь, сказал в стекло:"
    $ MV(0.15, 1.0)
    $ A("wind", 0.15)
    $ S("krampus", "sad")
    krampus "Я уже и не помню, когда мне последний раз что-то дарили."
    $ PAUSE(1.2)
    $ N()
    "Дверь закрылась тихо."
    $ X("door", 0.15)

    scene bar with Dissolve(1.5)
    $ M("standard", 0.45, 2.0)
    $ A("clock", 0.40)
    $ AO("drone", 1.2)
    $ AO("wind", 1.0)
    "Часы ожили: 23:59. Холодильник снова загудел."
    $ G("vanya", "daniil", "emil", "egor")
    python:
        for _t in ["vanya", "daniil", "emil", "egor"]:
            E(_t, "norm")
    vanya "И что это сейчас вообще было? Массовая галлюцинация?"
    daniil "Что мы имеем? Пустая бутылка, минус по инвенте и ночные кошмары."
    emil "В целом, как и всегда."
    me "Мужики... С вас новый термос."
    emil "Да-да, хорошо. Забегай в следующем году."
    $ E("egor", "happy")
    egor "Может, мы это... И в бутылку чай нальём...? Пусть щас инвента сойдётся, а потом уже разберёмся. После праздников. А, Вань?"
    "Ваня помолчал. Посмотрел на ёлку, на трещину в двери, на мокрые животные следы на полу."
    "Потом отвернулся к кассе."
    vanya "Сделаем вид, что я этого не видел."
    $ N()
    "Бармены заварили чай — крепкий, до черноты, по рецепту, который только что спас им жизнь."
    $ X("pour", 0.45)
    "Перелили в бутылку. Приклеили наклейку и подписали маркером: «Коньяк для Крампуса». Ну чтобы не перепутать."
    $ X("pen", 0.45)
    "Данил поставил её на полку. Этикеткой наружу. С ровным зазором."
    $ X("bottle", 0.45)
    $ X("ting", 0.40)
    "Инвентаризация сошлась."
    "Ваня поставил галочку, и все разом облегчённо выдохнули."
    $ X("pen", 0.40)
    $ X("sigh", 0.45)

    $ M("good", 0.55, 2.0)
    $ G("emil", "maxim", "egor", "daniil", "vanya")
    python:
        for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
            E(_t, "happy")
    egor "С новым годом, чайные бандиты."
    maxim "И пусть Крампус приходит к вам только за чаем."
    emil "И оставляет чаевые."
    daniil "И не ест персонал."
    vanya "И инвента всегда сходится."
    everyone "С новым годом!"
    $ X("ting", 0.50)
    "На полке, среди алкоголя, стояла бутылка с чаем и странной подписью."
    $ MV(0.30)
    $ FLASH("#ffcf5c", 0.18)
    "И каждый раз, когда кто-то из барменов посмотрит на неё, он вспомнит об этих безумных событиях, будто это было сном или пьяным угаром."
    $ eid = "tea"
    jump finish

label ending_loop:
    $ D("vanya", "krampus", "norm", "angry")
    $ MV(0.50)
    vanya "А давай ты выберешь какой-нибудь другой алкоголь, а..? Джин, ром...? Пиво...?"
    vanya "У нас ром хороший. Пиво вообще за тридцать секунд найду, я тебе целый ящик вынесу."
    krampus "Это не то, что я хотел услышать."
    $ FX("krampus", "shakefig")
    "Он не повысил голос, но угроза слышалась чётче некуда."
    $ X("sub", 0.80)
    $ M("standard", 0.22, 0.8)
    $ N()
    "Часы дёрнулись назад."
    $ X("rewind", 0.60)
    "{sc=5}23:47.{/sc}"
    "Гирлянда мигнула не в такт. Музыка включилась сама и заиграла чуть медленнее, чем нужно, на полтона ниже, как заводная."
    $ X("buzz", 0.25)
    "Пыль в воздухе пошла вверх."
    scene bar_bw with Dissolve(0.8)
    $ D("emil", "maxim", "happy", "happy")
    emil "Ну всё. Наконец-то."
    maxim "Я уже мысленно дома."
    "Он сказал это тем же голосом. С той же интонацией. С той же паузой перед «дома»."
    $ N()
    me "Подождите. Это уже было."
    $ D("egor", "vanya", "norm", "norm")
    egor "Ты что-то сказал?"
    vanya "Блять. Инвентаризация."
    "Ваня посмотрел в телефон. Прочитал. Выругался — теми же словами, в том же порядке."
    $ X("phone", 0.70)
    $ N()
    "Они мыли бар. Снова."
    "Снова замывка."
    $ A("barwork", 0.20)
    "Минус одна бутылка коньяка. Снова."
    $ D("krampus", "maxim", "norm", "sad")
    krampus "Вы все плохо вели себя в этом году."
    maxim "Опять? Кажется, всё это повторяется..."
    "Он потёр лоб. Задержал руку на лбу, пытаясь удержать мысль, но не получалось. Пелена забвения снова накрыла его."
    $ AV("barwork", 0.06, 0.8)
    krampus "Найдите бутылку!"
    $ N()
    $ AO("barwork", 0.8)
    "[pname] остался в углу, за дальним столиком. Единственный, кто помнил."
    "Он попытался сказать, но ни одной его реплики не было слышно. Бармены будто были в некой прострации и раз за разом повторяли один и тот же сюжет."
    "Тогда он взял монету и выцарапал насечку на нижней стороне столешницы, фиксируя очередной повтор."
    $ X("scratch", 0.35)
    "Он увидел, что насечки там уже есть."
    $ X("pulse", 0.40)
    "Ровные ряды по пять штук. Они уходили вглубь столешницы, к самому краю, и там, где дерево кончалось, их было уже не сосчитать."
    "Он сделал ещё одну, благо места хватило."
    $ X("scratch", 0.35)
    "Термос он открутил и сделал глоток. Чай всё ещё был горячий."
    $ X("swallow", 0.40)
    "Он был горячий и через час. И через сто глотков. Термос не пустел, не остывал."
    "Бар «VOLNA» превратился в вечную смену."
    "Часы над кассой показывают 23:47. Гирлянда не мигает. Холодильник молчит, но светится."
    $ A("ring", 0.12)
    "Никто не сможет разорвать этот круг."
    $ eid = "loop"
    jump finish

label blame_pick:
    $ N()
    $ MV(0.15, 1.0)
    $ AALL(0.8)
    $ A("heartbeat", 0.35)
    "Все молчали."
    "Молчание длилось ровно столько, сколько нужно, чтобы каждый успел посчитать: пятеро минус один — это четверо живых."
    $ PAUSE(1.5)
    "Потом они медленно повернулись к тому, на кого все думали."
    if suspect == "emil":
        jump blame_emil
    elif suspect == "maxim":
        jump blame_maksim
    elif suspect == "egor":
        jump blame_egor
    elif suspect == "daniil":
        jump blame_daniil
    else:
        jump blame_vanya

label blame_emil:
    $ G("emil", "maxim", "egor", "krampus")
    python:
        E("emil", "sad")
        E("maxim", "norm")
        E("egor", "sad")
        E("krampus", "happy")
    maxim "Это Эмиль выпил. Коньяк в нём."
    emil "Я не пил."
    egor "Эмиль. Все мы знаем, тебе это нужно больше всех."
    krampus "Годится."
    $ N()
    "Крампус взял Эмиля за шиворот толстовки, как берут котёнка за шкирку."
    $ X("cloth", 0.45)
    "Мешок раскрылся сам. Внутри было темно. Казалось, он был бездонным."
    $ X("sack", 0.55)
    $ A("drone", 0.25)
    $ D("emil", "maxim", "angry", "sad")
    $ E("emil", "angry", "tremble")
    emil "Да не я это! Эй, отпусти! Макс, скажи ему!"
    maxim "Эмиль, ты же эмарь. Грусть, смерть, все дела. Ты сам говорил, что тебе всё равно."
    $ E("emil", "sad", "tremble")
    emil "Да нет, я передумал!"
    "Это была последняя честная фраза, которую он произнёс в этом году."
    $ X("sack", 0.60)
    $ S("krampus", "happy")
    krampus "Приятного мне аппетита. А вы, детишки, не шалите в новом году."
    krampus "А то будете на его месте."
    "Крампус вышел, а мешок за его спиной всю дорогу до двери толкался в разные стороны и матерился."
    $ X("steps", 0.55)
    $ X("sack", 0.50)
    $ X("door", 0.90)
    $ X("crack", 0.50)
    $ N()
    $ eid = "blame_emil"
    jump blame_epilogue

label blame_maksim:
    $ G("maxim", "egor", "emil", "krampus")
    python:
        E("maxim", "angry")
        E("egor", "sad")
        E("emil", "norm")
        E("krampus", "happy")
    emil "Ладно, давай признавайся уже. Хватит строить дурочка."
    maxim "Вы рофлите? Это не я!"
    python:
        E("egor", "sad")
        E("emil", "sad")
    "Все отвели взгляд. Одновременно, как по команде, которую никто не отдавал."
    "Максим посмотрел на каждого по очереди и понял всё без слов. Его решили принести в жертву."
    $ AV("heartbeat", 0.50, 0.4)
    "Крампус облизнулся."
    krampus "Приятного мне аппетита!"
    $ N()
    "Максима засовывали в мешок долго — он брыкался, упирался кроссовками в стойку, оставил на лаке две чёрные полосы."
    $ X("sack", 0.70)
    $ XN("thud", 2, 0.40, 0.3)
    "Он кричал что-то про предательство, что это был не он и что это нечестно."
    "Но ничего сделать он не мог."
    "Крампус вышел. Время возобновило ход."
    $ X("steps", 0.55)
    $ X("door", 0.90)
    $ A("clock", 0.35)
    $ eid = "blame_maksim"
    jump blame_epilogue

label blame_egor:
    $ T3("egor", "daniil", "krampus")
    python:
        E("egor", "sad")
        E("daniil", "sad")
        E("krampus", "angry")
    daniil "Прости, Егор, но все мы знаем, кто это сделал."
    egor "Это не я! Дань, ты чего?!"
    "Все отвели глаза в сторону. Данил смотрел на полку."
    egor "Ах вы...! Бедная моя жена... Как она без меня будет..."
    egor "Она там стол накрыла... Ждёт меня..."
    krampus "В мешок!"
    $ SHAKE()
    $ X("chain", 0.60)
    egor "Передайте мои родным, что я люблю их!"
    $ N()
    "Он не сопротивлялся до конца — только вцепился в стойку, и пальцы пришлось разжимать по одному."
    $ XN("cloth", 4, 0.25, 0.3)
    "Из мешка доносились крики, негодование и невнятное бормотание."
    $ X("sack", 0.60)
    "Крампус ушёл, громко хлопнув дверью. Трещина на стекле стала длиннее."
    $ X("door", 0.95)
    $ X("crack", 0.55)
    $ eid = "blame_egor"
    jump blame_epilogue

label blame_daniil:
    $ T3("daniil", "emil", "krampus")
    python:
        E("daniil", "sad")
        E("emil", "sad")
        E("krampus", "happy")
    emil "Ну, Данька, полезай в мешок."
    daniil "Я бы не стал пить втихую! Почему я???"
    daniil "Я хороший человек, я не ворую у своих!"
    krampus "Хорошие тоже коньяк пьют."
    $ N()
    "Крампус протянул лапу, и Данил пошёл сам."
    $ X("cloth", 0.30)
    $ X("steps", 0.25)
    "Он не сопротивлялся. Он понимал, что это лишь оттянет время и добавит ему пару новых синяков."
    $ D("daniil", "maxim", "sad", "sad")
    daniil "Скажите моим родным и друзьям, что я люблю их!"
    "Бармены кивнули. Данил кивнул в ответ. Ему стало капельку легче."
    $ HOP("daniil", "maxim")
    $ X("sack", 0.50)
    $ X("steps", 0.45)
    $ X("door", 0.15)
    $ N()
    $ eid = "blame_daniil"
    jump blame_epilogue

label blame_vanya:
    $ D("krampus", "vanya", "angry", "norm")
    "Все бармены покосились на Ваню. На того, кто десять минут назад шагнул вперёд и загородил их собой."
    vanya "А что вы на меня так смотрите? Я бы не подставил так себя. Я бы скорее списал, чем воровал."
    "Эмиль изучал свои кроссовки. Максим — потолок. Данил — полку с бутылками. Егор — телефон, в котором не было новых сообщений."
    krampus "Все думают на тебя. А ну-ка быстро в мешок!"
    $ SHAKE(True)
    "Крампус схватил Ваню и засунул в мешок грубо, без церемоний. Единственный раз за ночь ему пришлось приложить усилие."
    $ X("sack", 0.80)
    $ X("thud", 0.50)
    "Ваня не кричал. Он предлагал варианты, пытался договориться. Но мешок заглушал его слова."
    $ N()
    "Крампус вышел, облизываясь, предвкушая вечернюю трапезу."
    $ X("steps", 0.55)
    "Из мешка доносились спокойные, деловые попытки воззвать к совести монстра."
    "Он торговался до самого конца."
    "Но всё тщетно."
    $ X("door", 0.90)
    $ eid = "blame_vanya"
    jump blame_epilogue

label blame_epilogue:
    scene bar with Dissolve(2.0)
    $ N()
    $ AO("heartbeat", 1.0)
    $ M("standard", 0.30, 2.0)
    $ A("clock", 0.30)
    $ A("drone", 0.12)
    "В баре всё ещё пахло мокрой шерстью и железом. Запах не уходил ещё долго. Он впитался в поверхности, постоянно напоминая о том, что случилось с одним из барменов."
    "На лаке стойки остались белые следы от когтей."
    "И что делать в такой ситуации? Куда обращаться? В полицию? «Его забрал Крампус за коньяк». Никто не поверит."
    "Бармены закончили все свои дела и подготовили бар к закрытию. Молча, по привычке, каждый своё."
    $ A("barwork", 0.15)
    "Руки делали работу сами, а головы были в другом месте — в проёме двери, в красном свете, в мешке."
    "Телефон пропавшего остался на стойке. Он звонил долго. Потом перестал. Потом загорелся снова."
    $ X("phone", 0.25)
    $ PAUSE(1.0)
    $ X("phone", 0.25)
    $ PAUSE(1.2)
    $ X("phone", 0.25)
    "Никто не осмелился поднять трубку."

    python:
        gone = eid.replace("blame_", "")
        stay = [t for t in ["emil", "maxim", "egor", "daniil", "vanya"] if t != gone]
        G(*stay)
        for _t in stay:
            E(_t, "sad")
    "Новогоднего настроения не было. Бармены обсуждали произошедшее."
    "Кто-то плакал, отвернувшись к мойке. Кто-то вспоминал вслух: как тот пришёл на смену, как шутил, как жаловался на автобус."
    $ X("sigh", 0.15)
    "Всем уже было не до праздника и не до инвентаризации. Ведомость так и лежала на кассе, с одной пустой строкой."
    python:
        _a = "vanya" if gone != "vanya" else "egor"
        _b = "emil" if gone != "emil" else "maxim"
        D(_a, _b, "sad", "sad")
        sp1 = getattr(renpy.store, _a)
        sp2 = getattr(renpy.store, _b)
    $ sp1("Такие вот у нас итоги года. Минус инвента, минус коньяк, минус бармен.")
    $ sp2("И минус вайб.")
    "Никто не засмеялся. Шутку сказали по инерции."
    $ PAUSE(1.2)
    $ N()
    "Бар был закрыт. Коньяк списан как бой. Такси вызвано одно на всех, потому что порознь было страшно."
    $ X("pen", 0.35)
    $ X("phone", 0.35)
    "Бармены разъехались по домам и пытались делать вид, что всё хорошо."
    scene street with Dissolve(1.5)
    $ X("snow", 0.40)
    $ X("door", 0.40)
    "Но получалось плохо."
    "Все напились с горя до беспамятства. В горло не лез даже кусок еды."
    "На следующий день им придётся давать показания о пропаже человека. Придётся говорить «ушёл», «не знаю», «мы закрылись и разошлись»."
    "Весь следующий год они вели себя очень хорошо. Все четверо. Идеально."
    "Не потому, что поверили в праздник."
    "Потому что помнили, чем пахнет Крампус."
    $ AALL(1.0)
    "Смертью."
    $ X("sub", 0.85)
    scene black with Fade(0.3, 0.2, 0.3)
    jump finish

label ending_vrushka:
    scene bar_red
    $ N()
    $ M("krampus", 0.7, 0.3)
    $ AALL(0.3)
    $ SHAKE(True)
    $ X("sub", 0.85)
    $ X("chain", 0.70)
    golos "{sc=8}ТЫ САМОЗВАНЕЦ! ТЫ ВРЕШЬ! ВРАТЬ ПЛОХО!{/sc}"
    golos "{sc=8}ТЫ БЫЛ ПЛОХИМ МАЛЬЧИКОМ В ЭТОМ ГОДУ.{/sc}"
    $ A("behind", 0.80)
    "Воздух за спиной стал плотным и горячим. Пахнуло мокрой шерстью и железом."
    "Ты не успел обернуться. Когтистые лапы грубо обхватили шею."
    $ X("cloth", 0.60)
    "Хруст был громким. Он ещё долго будет всплывать в воспоминаниях барменов как самый мерзкий звук в их жизни."
    $ X("neck", 0.90)
    "Темнота. И где-то очень далеко — крики барменов, которые не понимают, что произошло."
    scene black with Fade(0.2, 0.1, 0.3)
    $ eid = "vrushka"
    jump finish

label ending_stingy:
    $ G("emil", "maxim", "egor", "daniil", "vanya")
    python:
        for _t in ["emil", "maxim", "egor", "daniil", "vanya"]:
            E(_t, "angry")
    vanya "..."
    emil "..."
    maxim "..."
    egor "..."
    daniil "..."
    $ SHAKE(True)
    scene bar_red with Dissolve(0.4)
    $ M("krampus", 0.7, 0.3)
    $ FLASH("#ff2a2a", 0.2)
    $ N()
    $ A("behind", 0.70)
    $ X("chain", 0.70)
    $ X("sub", 0.80)
    golos "{sc=8}150 РУБЛЕЙ? СЕРЬЁЗНО? Я ЗНАЮ, ЧТО У ТЕБЯ ЕСТЬ БОЛЬШЕ!{/sc}"
    golos "{sc=8}ТЫ БЫЛ ПЛОХИМ МАЛЬЧИКОМ В ЭТОМ ГОДУ! ЖМОТЯР, НИКТО НЕ ЛЮБИТ.{/sc}"
    "Пол ушёл из-под ног. Тебя подняли за куртку, и мелочь посыпалась вниз."
    $ X("cloth", 0.60)
    "Послышался хруст где-то в области шеи. Стало темно и больно."
    $ X("neck", 0.90)
    scene black with Fade(0.2, 0.1, 0.3)
    "Последнее, что ты помнишь, — это крики барменов и как тебя засунули в мешок."
    $ X("sack", 0.65)
    "Пахнет кровью и шерстью. Мешок завязали. Шаги пошли к выходу."
    $ X("sack", 0.50)
    $ X("steps", 0.55)
    $ X("door", 0.90)
    "150 рублей остались на барной стойке. Никто не осмелился их взять."
    $ AALL(0.8)
    $ PAUSE(1.0)
    $ eid = "stingy"
    jump finish

label finish:
    $ unlock(eid)
    $ AALL(1.2)
    if eid in ("trick", "tea"):
        $ M("good", 0.60, 1.5)
    elif eid in ("vrushka", "stingy"):
        $ M("krampus", 0.60, 1.0)
    else:
        $ M("standard", 0.30, 1.5)
    if eid in ("trick", "tea"):
        $ X("t_good", 0.60)
    else:
        $ X("t_dull", 0.70)
    call screen ending_card(eid)
    return