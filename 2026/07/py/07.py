import re
from enum import Enum
from typing import Optional
from dataclasses import dataclass

from utils import read_input, setup_logger


logger = setup_logger(__name__, __file__)


class InstructionType(Enum):
    AT = r"at (-?\d+),(-?\d+)"
    FROM = r"([+-]\d+),([+-]\d+) from (\w+)"
    BETWEEN = r"between (\w+) and (\w+)"


@dataclass
class Instruction:
    instructionString: str
    operation: InstructionType
    x: Optional[int] = None
    y: Optional[int] = None
    refs: tuple[str, ...] = ()


def parse_instruction(instructionStr):
    for operation in InstructionType:
        match = re.fullmatch(operation.value, instructionStr)

        if not match:
            continue

        groups = match.groups()

        if operation == InstructionType.BETWEEN:
            return Instruction(instructionStr, operation, refs=groups)

        return Instruction(
            instructionStr,
            operation,
            int(groups[0]),
            int(groups[1]),
            groups[2:]
        )

    raise ValueError(f"Unknown instruction: {instructionStr}")

# dict cap: list [location_instructions]
def parse_location_instructions(data):
    location_instructions = {}

    for line in data.splitlines():
        cap, instructionStr = line.split(" is ")
        instruction = parse_instruction(instructionStr)

        location_instructions.setdefault(cap, []).append(instruction)

    logger.debug(location_instructions)

    return location_instructions #, dependents


def dfs(location_instructions, known, cap, visiting=None):
    if visiting is None:
        visiting = set()

    if cap in known:
        logger.debug(f"{cap}: known {known[cap]}")
        return known[cap]

    if cap not in location_instructions:
        logger.debug(f"{cap}: undefined")
        return None

    if cap in visiting:
        logger.debug(f"{cap}: cycle")
        return None

    at_instruction = next(
        (i for i in location_instructions[cap] if i.operation == InstructionType.AT),
        None,
    )

    if at_instruction is not None:
        known[cap] = (at_instruction.x, at_instruction.y)
        logger.debug(f"{cap}: at {known[cap]}")
        return known[cap]

    visiting.add(cap)

    for instruction in location_instructions[cap]:
        logger.debug(f"{cap}: try '{instruction.instructionString}'")
        ref_coordinates = [dfs(location_instructions, known, ref, visiting) for ref in instruction.refs]

        if None in ref_coordinates:
            logger.debug(f"{cap}: failed '{instruction.instructionString}'")
            continue

        if instruction.operation == InstructionType.FROM:
            rx, ry = ref_coordinates[0]
            coordinates = (rx + instruction.x, ry + instruction.y)
        else:
            (x1, y1), (x2, y2) = ref_coordinates
            coordinates = ((x1 + x2) // 2, (y1 + y2) // 2)

        visiting.discard(cap)
        known[cap] = coordinates
        logger.debug(f"{cap}: resolved {coordinates}")
        return coordinates

    visiting.discard(cap)
    logger.debug(f"{cap}: unresolvable")
    return None


data = read_input()


locaton_instructions = parse_location_instructions(data)
known = {}
shovel = dfs(locaton_instructions, known, "SHOVEL")
logger.info(shovel)

x = dfs(locaton_instructions, known, "X")
logger.info(x)