################################################################################
## WELLS QUICKMENU
################################################################################

init python:
    config.keymap['screenshot'].append('s')


init 1999 python:
    if "quick_wells" not in config.overlay_screens:
        config.overlay_screens.append("quick_wells")

screen quick_menu():
    variant ("small", "medium", "large")
    tag quick_menu
    pass

# O Quick Menu foi desenhado como uma composição única em 1920x1080.
# Escalar o frame inteiro preserva também os PNGs internos, em vez de
# aumentar somente a área clicável/padding e deixar a imagem no tamanho nativo.
transform wells_quickmenu_adaptive_scale:
    zoom wells_ui_scale_value()

init -1 screen quick_wells():
        zorder 198
        modal False

        if quick_wells and not renpy.get_screen("quick_wells2"):
            frame at wells_quickmenu_adaptive_scale:
                xalign 0.5
                ypos 0
                background Frame("wells/gui/base_quick.png", 3, 3)
                padding (14, 8, 14, 8)

                hbox:
                    spacing wells_ui(6)
                    ypos -3
                    xalign 0.5

                    imagebutton:
                        padding (5, 3, 5, 3)
                        xysize (wells_ui(100), wells_ui(40))
                        idle "wells/gui/imgbutton/gatilho_idle.png"
                        hover "wells/gui/imgbutton/gatilho-hover.png"
                        action [Show("quick_wells2"), Hide("quick_wells")]
                        alt "Abrir Atalhos"

                    imagebutton:
                        padding (5, 3, 5, 3)
                        xysize (wells_ui(100), wells_ui(40))
                        idle "wells/gui/imgbutton/rollback_idle.png"
                        hover "wells/gui/imgbutton/rollback_hover.png"
                        action Rollback()
                        alt "Rollback"

                    imagebutton:
                        padding (5, 3, 5, 3)
                        xysize (wells_ui(100), wells_ui(40))
                        idle "wells/gui/imgbutton/skip_idle.png"
                        hover "wells/gui/imgbutton/skip_hover.png"
                        action Skip()
                        alternate Skip(fast=True, confirm=True)
                        alt "Skip"

                    imagebutton:
                        padding (5, 3, 5, 3)
                        xysize (wells_ui(100), wells_ui(40))
                        action Function(wells_toggle_auto_click)
                        alt "Auto Play"
                        if persistent.wells_auto_click_enabled: 
                            idle "wells/gui/imgbutton/stopplay-idle.png"
                            hover "wells/gui/imgbutton/stopplay-hover.png"
                        else:
                            idle "wells/gui/imgbutton/autoplay-idle.png"
                            hover "wells/gui/imgbutton/autoplay-hover.png"

init -1 screen quick_wells2():
    zorder 199
    modal False

    button:
        action Hide("quick_wells2")
        background None
        xsize 1.0
        ysize 1.0

    frame at wells_quickmenu_adaptive_scale:
        xalign 0.5
        ypos 0
        background Frame("wells/gui/base_quick.png", 3, 3)
        padding (16, 10, 16, 14)

        hbox:
            spacing wells_ui(6)
            ypos -3
            xalign 0.5

            imagebutton:
                padding (5, 3, 5, 3)
                xysize (wells_ui(120), wells_ui(40))
                idle "wells/gui/imgbutton/save_idle.png"
                hover "wells/gui/imgbutton/save_hover.png"
                action [Show("wells_custom_save"), Hide("quick_wells2")]
                alt "Save"

            imagebutton:
                padding (5, 3, 5, 3)
                xysize (wells_ui(120), wells_ui(40))
                idle "wells/gui/imgbutton/load_idle.png"
                hover "wells/gui/imgbutton/load_hover.png"
                action [Show("wells_custom_load"), Hide("quick_wells2")]
                alt "Load"

            imagebutton:
                padding (5, 3, 5, 3)
                xysize (wells_ui(120), wells_ui(40))
                idle "wells/gui/imgbutton/config_idle.png"
                hover "wells/gui/imgbutton/config_hover.png"
                action ShowMenu("preferences")
                alt "Configs"

            imagebutton:
                padding (5, 3, 5, 3)
                xysize (wells_ui(120), wells_ui(40))
                idle "wells/gui/imgbutton/wells_idle.png"
                hover "wells/gui/imgbutton/wells_hover.png"
                action [Show("wells_menu_language"), Hide("quick_wells2")]
                alt "Wells menu"