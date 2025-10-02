import os.path
from gettext import gettext as _

from lutris.exceptions import MissingGameExecutableError
from lutris.runners.runner import Runner
from lutris.util import system


class flycast(Runner):
    human_name = _("Flycast")
    description = _("Sega Dreamcast emulator")
    platforms = [_("Sega Dreamcast")]
    runnable_alone = True
    runner_executable = "flycast/flycast"
    flatpak_id = "org.flycast.Flycast"
    joypads = None
    game_options = [
        {
            "option": "iso",
            "type": "file",
            "label": _("Disc image file"),
            "help": _("The game data.\nSupported formats: ISO, CDI"),
        }
    ]

    def play(self):
        iso = self.game_config.get("iso") or ""
        if not system.path_exists(iso):
            raise MissingGameExecutableError(filename=iso)
        return {"command": self.get_command() + ["-config", f"config:image={iso}"]}
