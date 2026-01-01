from enum import Enum
from mods_base import SliderOption, SpinnerOption

__all__ = (
    "XpSource",
    "XpBlockStrategy",
    "EXP_BLOCK_SOURCE",
    "EXP_BLOCK_TYPE",
    "MAX_XP_SLICES",
    "STATIC_XP_SCALE",
)


class XpSource(Enum):
    All = "All"
    Generic = "Generic"
    Combat = "Combat"
    Mission = "Mission"

    def __str__(self) -> str:
        return self.value


class XpBlockStrategy(Enum):
    Static = "Static"
    Linear = "Linear"

    def __str__(self) -> str:
        return self.value


# noinspection PyArgumentList
EXP_BLOCK_SOURCE = SpinnerOption(
    identifier="Block XP Source",
    description="The source of XP we will block, linearly",
    value=str(XpSource.Combat),
    choices=[str(i) for i in XpSource],
)

# noinspection PyArgumentList
EXP_BLOCK_TYPE = SpinnerOption(
    identifier="Xp Block Strategy",
    description="The strategy we will employ to block or reduce Xp gain",
    value=str(XpBlockStrategy.Static),
    choices=[str(i) for i in XpBlockStrategy],
)

# noinspection PyArgumentList
MAX_XP_SLICES = SliderOption(
    identifier="Max Xp Blocks",
    description="The maximum number of times we will block or reduce XP; For linear Xp this is the normalisation factor.",
    value=10,
    min_value=1,
    max_value=25,
    step=1,
    is_integer=True,
)

# noinspection PyArgumentList
STATIC_XP_SCALE = SliderOption(
    identifier="Static Xp Scale",
    description="If block strategy is static, this is the scalar applied to XP gains",
    value=0.05,
    min_value=0.0,
    max_value=1.0,
    step=0.05,
    is_integer=False,
)
