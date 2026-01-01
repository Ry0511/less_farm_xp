from mods_base import build_mod

from .mod_options import *
from .hooks import hook_block_xp_gain, hook_reset_on_main_menu, hook_block_combat_xp_gain

build_mod(
    options=(
        EXP_BLOCK_SOURCE,
        EXP_BLOCK_TYPE,
        MAX_XP_SLICES,
        STATIC_XP_SCALE,
    ),
    hooks=(
        hook_block_xp_gain,
        hook_reset_on_main_menu,
        hook_block_combat_xp_gain,
    )
)
