# Remote voice assistant for Tessera

This is a separate adaptation of Max Gramser's `voice_assist` plugin at commit
`b3189993f778c89d62280851ed10f8a3e5864b36` (MIT license). It accepts audio from an
INMP441 on a Guition ESP32-S3-4848S040, displays the original assistant tile, popup, wake
phrases, transcripts and timers, and asks Home Assistant to play spoken responses as
announcements on a remote media player. No local speaker or media player is configured.

## Before installing

1. Confirm that GPIO1, GPIO2 and GPIO40 are exposed and free on **your exact board revision**.
   Some variants connect these pins to a relay or audio amplifier. Check the PCB markings,
   schematic and continuity before wiring. Do not rely on the model name alone.
2. Wire INMP441 VDD to 3.3 V, GND to GND, SCK/BCLK to GPIO1, WS/LRCLK to GPIO2,
   SD/DOUT to GPIO40, and L/R to GND (`channel: left`). Never power the microphone from 5 V.
3. Use a Tessera build with the plugin API accepted by this manifest and ESPHome 2026.9.0
   or newer, plus PSRAM. Enable an Assist pipeline with STT and TTS in Home Assistant.

## Set up

1. Paste `guition-inmp441.override.yaml` into this screen's **Override YAML** editor and
   save/check it. It defines `ts_microphone`, which this plugin consumes. Remove earlier
   standalone `voice_assistant` and `micro_wake_word` override blocks first; this plugin
   provides both.
2. Put this folder at the root of a GitHub repository you control, or inside a repository
   folder. In Tessera's **Plugins → Add with a link**, enter that repository URL (with a
   `/tree/<branch>/<folder>` suffix if needed). Tessera's linked-plugin installer requires
   a GitHub URL; a local folder is the complete source package for that step.
3. Install **Remote voice assistant** on the screen. Build and flash once the override and
   plugin pass Tessera's checks. Add the Assistant tile or top bar item if desired.
4. In Home Assistant's ESPHome integration for the screen, enable **Allow the device to
   perform Home Assistant actions**. Set its Assist pipeline. The entity **Assistant speaker**
   defaults to `media_player.boombox_music`; change it to any media player that supports
   `media_player.play_media` with `announce: true`.

## Playback behavior

`on_tts_end` supplies the TTS URL. The plugin sends it to Home Assistant's
`media_player.play_media` action with `announce: true`, then keeps the popup in its answering
state and the wake word quiet for an estimated 3–30 seconds based on response length, plus
a 1.5-second start allowance. It
handles action acceptance/error and eventually returns to listening even if the player
does not report completion. Home Assistant's action success means the announcement was
accepted, **not** that it finished. A remote media player provides no reliable generic
completion event to this ESPHome device, so the visual word timing and microphone rearm
are estimates. Music ducking/resume depends on the selected player's announcement support.

The original local wake and thinking sounds are omitted because this screen has no speaker.
Timer countdowns, the ringing popup, stop wake word and Timer ringing switch remain. For an
audible timer alert, copy `timer.flac` into Home Assistant's `/config/www/tessera/timer.flac`,
then set **Assistant timer sound URL** to a URL the remote player can fetch, such as
`http://<home-assistant-address>:8123/local/tessera/timer.flac`. The plugin sends that sound
once as an announcement when the timer ends. The timer popup continues until stopped or
15 minutes elapse; it does not loop the remote chime.

## Validation and limits

The source package can be checked with Tessera's `tools/check.py`. The override must also
pass **Save & check** against the actual Guition profile: the local build cannot verify
board wiring, pin conflicts or remote player support. If the INMP441 L/R pin is tied to
3.3 V, change the override to `channel: right`.

Source: <https://github.com/MaxGramser/tessera-plugins/tree/b3189993f778c89d62280851ed10f8a3e5864b36/plugins/voice_assist>

