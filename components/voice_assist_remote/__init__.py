"""Tessera voice UI for a microphone on the screen and announcement playback in Home Assistant."""
import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import micro_wake_word, select, smart_display, switch, voice_assistant
from esphome.const import CONF_ID

DEPENDENCIES = ["smart_display", "voice_assistant", "micro_wake_word"]

CONF_ASSISTANT = "assistant"
CONF_WAKE_WORD = "wake_word"
CONF_WAKE_WORD_ON = "wake_word_on"
CONF_WAKE_PHRASE = "wake_phrase"
CONF_PHRASES = "phrases"
CONF_SHOW_POPUP_ON = "show_popup_on"
CONF_STOP_WORD = "stop_word"
CONF_RINGING = "ringing"

voice_assist_ns = cg.esphome_ns.namespace("voice_assist_remote")
VoiceAssist = voice_assist_ns.class_("VoiceAssist", cg.Component)

CONFIG_SCHEMA = cv.All(cv.Schema(
    {
        cv.GenerateID(): cv.declare_id(VoiceAssist),
        cv.Required(CONF_ASSISTANT): cv.use_id(voice_assistant.VoiceAssistant),
        cv.Required(CONF_WAKE_WORD): cv.use_id(micro_wake_word.MicroWakeWord),
        cv.Required(CONF_WAKE_WORD_ON): cv.use_id(switch.Switch),
        cv.Required(CONF_WAKE_PHRASE): cv.use_id(select.Select),
        # The wake word models in the order of Wake phrase's options.
        cv.Required(CONF_PHRASES): cv.All(cv.ensure_list(cv.use_id(micro_wake_word.WakeWordModel)), cv.Length(min=1)),
        # Whether a question shows its popup (on unless someone turns it off).
        cv.Optional(CONF_SHOW_POPUP_ON): cv.use_id(switch.Switch),
        # The wake word model that hears "stop" while a timer rings (it listens only then), and the switch Timer
        # ringing that says it rings and stops it from Home Assistant.
        cv.Optional(CONF_STOP_WORD): cv.use_id(micro_wake_word.WakeWordModel),
        cv.Optional(CONF_RINGING): cv.use_id(switch.Switch),
    }
).extend(cv.COMPONENT_SCHEMA))


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await smart_display.register_plugin(var, __file__)
    cg.add(var.set_assistant(await cg.get_variable(config[CONF_ASSISTANT])))
    cg.add(var.set_wake_word(await cg.get_variable(config[CONF_WAKE_WORD])))
    cg.add(var.set_wake_word_on(await cg.get_variable(config[CONF_WAKE_WORD_ON])))
    cg.add(var.set_wake_phrase(await cg.get_variable(config[CONF_WAKE_PHRASE])))
    for phrase in config[CONF_PHRASES]:
        cg.add(var.add_phrase(await cg.get_variable(phrase)))
    if CONF_SHOW_POPUP_ON in config:
        cg.add(var.set_show_popup_on(await cg.get_variable(config[CONF_SHOW_POPUP_ON])))
    if CONF_STOP_WORD in config:
        cg.add(var.set_stop_word(await cg.get_variable(config[CONF_STOP_WORD])))
    if CONF_RINGING in config:
        cg.add(var.set_ringing_switch(await cg.get_variable(config[CONF_RINGING])))
