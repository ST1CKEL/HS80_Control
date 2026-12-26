from __future__ import annotations

import subprocess
import unittest
from unittest.mock import patch

from hs80_control.alsa import AlsaMixer, MixerError, parse_amixer_value


class AlsaTests(unittest.TestCase):
    def test_parse_sidetone(self) -> None:
        output = """Simple mixer control 'Sidetone',0
  Capabilities: pvolume pvolume-joined pswitch pswitch-joined
  Playback channels: Mono
  Limits: Playback 0 - 23
  Mono: Playback 3 [13%] [-36.00dB] [off]
"""
        value = parse_amixer_value(output)
        self.assertEqual(3, value.raw)
        self.assertEqual(13, value.percent)
        self.assertEqual(-36.0, value.db)
        self.assertFalse(value.enabled)

    def test_parse_microphone(self) -> None:
        output = "  Mono: Capture 36 [100%] [0.00dB] [on]\n"
        value = parse_amixer_value(output)
        self.assertTrue(value.enabled)
        self.assertEqual(0.0, value.db)

    def test_reject_unknown_output(self) -> None:
        with self.assertRaises(MixerError):
            parse_amixer_value("no mixer data")

    def test_negative_levels_are_passed_after_amixer_options(self) -> None:
        for name, direction in (("Sidetone", "Playback"), ("Mic", "Capture")):
            mixer = AlsaMixer()
            output = f"'Sidetone'\n  Mono: {direction} 3 [13%] [-30.00dB] [on]\n"
            with (
                self.subTest(control=name),
                patch.object(mixer, "find_card", return_value=0),
                patch(
                    "hs80_control.alsa.subprocess.run",
                    return_value=subprocess.CompletedProcess([], 0, output, ""),
                ) as run,
            ):
                if name == "Sidetone":
                    mixer.set_sidetone(True, -30)
                else:
                    mixer.set_microphone_gain(-30)

                self.assertIn(
                    ["amixer", "-c", "0", "--", "sset", name, "-30.00dB"],
                    [call.args[0] for call in run.call_args_list],
                )

    def test_execution_oserror_is_reported_as_mixer_error(self) -> None:
        mixer = AlsaMixer()
        with (
            patch.object(mixer, "find_card", return_value=0),
            patch(
                "hs80_control.alsa.subprocess.run",
                side_effect=PermissionError("sandbox denied execution"),
            ),
        ):
            with self.assertRaisesRegex(MixerError, "sandbox denied execution"):
                mixer.get_control("Mic")


if __name__ == "__main__":
    unittest.main()
