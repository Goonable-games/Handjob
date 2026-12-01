init -1:
    ## ВСЕ ВОЗМОЖНЫЕ СТИЛИ ДЛЯ ЭЛЕМЕНТОВ ЭКРАНА ВЫБОРОВ

    $ choice_yalign = .70

    ## В ЦЕНТРЕ
    # столбик
    style choice_center_vbox is vbox:
        align(.5, choice_yalign)
        spacing 15

    # кнопки
    style choice_center_button is button:
        align(.5, .5)
        background Frame("choice center button", 24, 0)
        padding(50, 25)
        xminimum 300
        yminimum 50

    # текст кнопок
    style choice_center_button_text is button_text:
        align(.5, .5)
        color gui.hover_muted_color
        hover_color gui.choice_button_text_hover_color
        selected_color gui.choice_button_text_hover_color
        insensitive_color gui.insensitive_color

    ## СЛЕВА
    # столбик
    style choice_left_vbox is choice_center_vbox:
        align(.0, choice_yalign)

    # кнопки
    style choice_left_button is choice_center_button:
        align(.0, .5)
        background Frame("choice left button", 24, 0)

    # текст кнопок
    style choice_left_button_text is choice_center_button_text:
        align(.0, .5)

    ## СПРАВА
    # столбик
    style choice_right_vbox is choice_center_vbox:
        align(1., choice_yalign)

    # кнопки
    style choice_right_button is choice_center_button:
        align(1., .5)
        background Frame("button", 24, 0)

    # текст кнопок
    style choice_right_button_text is choice_center_button_text:
        align(1., .5)

    ## ТРАНСФОРМ ДЛЯ ИЗМЕНЕНИЯ СОСТОЯНИЯ КНОПОК
    transform choice_at(t=.1):
        subpixel True

        on show:
            alpha 1 matrixcolor BrightnessMatrix(.0) * SaturationMatrix(.5)

        on idle:
            ease t zoom 1 alpha 1 matrixcolor BrightnessMatrix(.0) * SaturationMatrix(.5)

        on hover, selected:
            ease t zoom 1 alpha 1 matrixcolor BrightnessMatrix(.15) * SaturationMatrix(1.)

        on insensitive:
            ease t zoom 1 alpha .75 matrixcolor BrightnessMatrix(.5) * SaturationMatrix(.25)

    ## КОПИЯ ТРАНСФОРМА, НО МОЖНО СДЕЛАТЬ ЧТО-ТО ДРУГОЕ
    $ choice_center_at = choice_at
    $ choice_left_at   = choice_at
    $ choice_right_at  = choice_at

# переопределение экрана выборов для поддержки разных стилей
screen choice(items, prefix="choice_center"):
    style_prefix prefix

    $ ats = prefix + "_at"

    vbox:
        at show_hide

        for i in items:
            textbutton i.caption:
                # поддерживается тег #if для определения кликабельности
                sensitive tag_if(i.caption)
                action i.action

                # если есть трансформ prefix + "_at", то применяем его
                if ats in globals().keys():
                    at globals()[ats]
