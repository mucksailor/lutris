import os.path
from gettext import gettext as _

from lutris.exceptions import MissingGameExecutableError
from lutris.runners.runner import Runner
from lutris.util import system


# TODO: add PC Engine, SMS/Game Gear, and WonderSwan (Color)
class mesen(Runner):
    human_name = _("Mesen")
    description = _("Multi-system emulator")
    platforms = [
        _("Nintendo NES"),
        _("Nintendo SNES"),
        _("Nintendo Game Boy (Color)"),
        _("Nintendo Game Boy Advance")
    ]
#    machine_choices = (
#        (_("NES"), "nes"),
#        (_("SNES"), "snes"),
#        (_("Game Boy (Color)"), "gb"),
#        (_("Game Boy Advance"), "gba"),
#    )
    runnable_alone = True
    runner_executable = "mesen/Mesen"
    config_dir = os.path.expanduser("~/.config/Mesen2/")
    config_file = os.path.join(config_dir, "settings.json")
    download_url = "https://github.com/SourMesen/Mesen2/releases/download/2.1.1/Mesen_2.1.1_Linux_x64.zip"
    game_options = [
        {
            "option": "main_file",
            "type": "file",
            "label": _("ROM file"),
            "default_path": "game_path",
            # TODO: add help
        },
#        {
#            "option": "machine",
#            "type": "choice",
#            "label": _("Machine type"),
#            "choices": machine_choices,
#            "help": _("The emulated machine."),
#        },
    ]

    def play(self):
        arguments = self.get_command()

        rom = self.game_config.get("main_file") or ""
#        machine = self.game_config.get("machine") or ""
        if not system.path_exists(rom):
            raise MissingGameExecutableError(filename=rom)
        arguments.append(rom)

        return {"command": arguments}
