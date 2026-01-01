from typing import Any
from unrealsdk import logging
from unrealsdk.unreal import UObject, WrappedStruct, BoundFunction
from unrealsdk.hooks import Type, Block, prevent_hooking_direct_calls

from mods_base import hook

from .mod_options import *
import math

xp_tick_val = 0


def calculate_xp(exp: float | int) -> int:
    global xp_tick_val

    if EXP_BLOCK_TYPE.value == str(XpBlockStrategy.Linear):
        lerp = max(min((float(xp_tick_val) / float(MAX_XP_SLICES.value)), 1.0), 0.0)
        return int(math.ceil(float(exp) * lerp))

    elif EXP_BLOCK_TYPE.value == str(XpBlockStrategy.Static):
        return int(math.ceil(float(exp) * float(STATIC_XP_SCALE.value)))

    logging.dev_warning(f"fuck face this xp source is not being handled: {EXP_BLOCK_SOURCE.value}")

    return exp


def should_block_source(exp_type: Any) -> bool:
    EGeneric = 0
    ECombat = 1
    EMission = 2

    if EXP_BLOCK_SOURCE.value == str(XpSource.All):
        return True

    if EXP_BLOCK_SOURCE.value == str(XpSource.Generic):
        return exp_type == EGeneric

    elif EXP_BLOCK_SOURCE.value == str(XpSource.Combat):
        return exp_type == ECombat

    elif EXP_BLOCK_SOURCE.value == str(XpSource.Mission):
        return exp_type in (EMission, EGeneric)

    return False


@hook("WillowGame.WillowPlayerController:ExpEarn", hook_type=Type.PRE)
def hook_block_xp_gain(
    _obj: UObject,
    args: WrappedStruct,
    _ret: Any,
    func: BoundFunction,
) -> type[Block] | None:
    logging.misc(f"XP Gain Exp={args.Exp}, Type={args.ExpType}")
    global xp_tick_val
    exp_type = args.ExpType

    if xp_tick_val > MAX_XP_SLICES.value or not should_block_source(exp_type):
        return None

    xp_tick_val += 1
    actual_xp: int = calculate_xp(float(args.Exp))

    with prevent_hooking_direct_calls():
        func(actual_xp, exp_type)

    return Block


@hook("WillowGame.WillowExperiencePipeline:AwardCombatExperienceToParty", hook_type=Type.PRE)
def hook_block_combat_xp_gain(
    _obj: UObject,
    args: WrappedStruct,
    _ret: Any,
    func: BoundFunction,
) -> type[Block] | None:
    if EXP_BLOCK_SOURCE.value not in (str(XpSource.All), str(XpSource.Combat)):
        return None

    global xp_tick_val

    if xp_tick_val > MAX_XP_SLICES.value:
        return None

    xp_tick_val += 1
    actual_xp: int = calculate_xp(float(args.ExperiencePoints))
    with prevent_hooking_direct_calls():
        func(actual_xp, args.Killer, args.KilledActor)
    return Block


@hook("WillowGame.WillowGFxMenuFrontend:Start", hook_type=Type.POST_UNCONDITIONAL)
def hook_reset_on_main_menu(
    _obj: UObject,
    _args: WrappedStruct,
    _ret: Any,
    _func: BoundFunction,
) -> None:
    global xp_tick_val
    xp_tick_val = 0
    logging.misc("Main Menu Started; Resetting XP scalars.")
