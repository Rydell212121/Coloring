import data


class ColoringStr:

    def __init__(self, text: str):
        if not isinstance(text, str):
            raise TypeError("parameter must be str.")
        self.__text = text
        self.__start = "\033["
        self.__end = "\033[0m"
        self.__current = text
        self.__for_print = str(self.__current)

    def fg(self, color: str = "white", /, *, bright: bool = False):
        if not isinstance(color, str):  # firewall start
            raise TypeError("parameter color must be str.")
        if not isinstance(bright, bool):
            raise TypeError("parameter bright must be bool.")
        color = color.lower()
        if not color in data._colors_names:
            raise ValueError("parameter color not found.")  # firewall end

        if bright:
            code = data._fgbright[color]
            self.__current = ColoringStr(
                f"{self.__start}{code}m{self.__text}{self.__end}"
            )
            return self.__current

        code = data._fg[color]
        self.__current = ColoringStr(f"{self.__start}{code}m{self.__text}{self.__end}")
        return self.__current

    def bg(self, color: str = "black", *, bright: bool = False):
        if not isinstance(color, str):  # firewall start
            raise TypeError("parameter color must be str.")
        if not isinstance(bright, bool):
            raise TypeError("parameter bright must be bool.")
        color = color.lower()
        if not color in data._colors_names:
            raise ValueError("parameter color not found.")  # firewall end

        if bright:
            code = data._bgbright[color]
            self.__current = ColoringStr(
                f"{self.__start}{code}m{self.__text}{self.__end}"
            )
            return self.__current

        code = data._bg[color]
        self.__current = ColoringStr(f"{self.__start}{code}m{self.__text}{self.__end}")
        return self.__current

    def effect(self, *effects: str):
        if len(effects) == 0:
            return self

        code = ""
        for effect in effects:
            if not isinstance(effect, str):
                raise TypeError("parameter effect must be str.")
            effect = effect.lower()
            if not effect in data._effects_names:
                raise ValueError("effect not found")

            code += f"{data._effects[effect]};"
        code = code.removesuffix(";") + "m"
        self.__current = ColoringStr(f"{self.__start}{code}{self.__text}{self.__end}")
        return self.__current

    def __str__(self):
        return self.__for_print

 