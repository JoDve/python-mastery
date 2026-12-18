import re

import humre
from humre import (
    between,
    either,
    exactly,
    group,
    group_either,
    optional,
    optional_group,
    zero_or_more,
)

phone_regex = group(
    optional_group(
        either(
            exactly(3, humre.DIGIT),  # Area code
            humre.OPEN_PAREN + exactly(3, humre.DIGIT) + humre.CLOSE_PAREN,
        )
    ),
    optional(group_either(humre.WHITESPACE, "-", humre.PERIOD)),  # Separator
    group(exactly(3, humre.DIGIT)),  # First Three digits
    group_either(humre.WHITESPACE, "-", humre.PERIOD),  # Separator
    group(exactly(4, humre.DIGIT)),  # Last four digits
    optional_group(  # extension
        zero_or_more(humre.WHITESPACE),
        group_either("ext", "x", r"ext\."),
        zero_or_more(humre.WHITESPACE),
        group(between(2, 5, humre.DIGIT)),
    ),
)

pattern = re.compile(phone_regex)
match_ = pattern.search("My number is 415-555-1212.")
print(match_.group())
