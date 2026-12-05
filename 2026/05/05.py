
import re
from enum import Enum
from typing import Optional
from dataclasses import dataclass

from utils import read_input, setup_logger


logger = setup_logger(__name__, __file__)


class InstructionType(Enum):
    DIG = r"\[(\d+)\]"
    MUL = r"\[\*(\d+)\]"
    DIV = r"\[/(\d+)\]"
    REP = r"\[(\d+)->(\d+)\]"
    BKSP = r"\[bksp\]"
    OCT = r"\[oct\]"


@dataclass
class Instruction:
    instructionString: str
    operation: InstructionType
    value_a: Optional[int] = None
    value_b: Optional[int] = None

    def display(self):
        return self.instructionString

def parse_instruction(instructionStr):
    for operation in InstructionType:
        match = re.fullmatch(operation.value, instructionStr)

        if match:
            groups = match.groups()

            return Instruction(
                instructionStr,
                operation,
                int(groups[0]) if groups else None,
                int(groups[1]) if len(groups) > 1 else None
            )

def parse_instructions(data):
    return [parse_instruction(d) for d in data.split()]

def apply_instruction(value, ins):
    if ins.operation == InstructionType.DIG:
        return int(str(value) + str(ins.value_a))

    elif ins.operation == InstructionType.MUL:
        return value * ins.value_a

    elif ins.operation == InstructionType.DIV:
        if ins.value_a == 0:
            return None #
        return value // ins.value_a

    elif ins.operation == InstructionType.REP:
        return int(
            str(value).replace(
                str(ins.value_a),
                str(ins.value_b)
            )
        )

    elif ins.operation == InstructionType.BKSP:
        return value // 10

    elif ins.operation == InstructionType.OCT:
        return int(oct(value)[2:])

def calculate_instructions_deduplicated(instructions, length=None, limit=None):
    resultValues = {
        0: []  # Initial display value, no button pressed
    }

    currentValues = {
        0: []  # Values to apply instructions to further
    }

    while currentValues:
        nextValues = {}

        for currentValue, currentInstructions in currentValues.items():
            for instruction in instructions:
                
                if length is not None and len(currentInstructions) >= length:
                    continue
                 
                resultValue = apply_instruction(currentValue, instruction)

                if (
                    resultValue is None
                    or (limit is not None and len(str(resultValue)) > limit)
                    or resultValue in resultValues
                ):
                    continue

                newCombination = currentInstructions + [instruction]

                resultValues[resultValue] = newCombination
                nextValues[resultValue] = newCombination

        currentValues = nextValues

    return resultValues

def print_results(results):
    # print("0: (no buttons pushed)")

    # for result, combination in sorted(results.items()):
    #     instructions = "".join(
    #         ins.display() for ins in combination
    #     )

    #     print(f"{result}: {instructions}")

    print(f"Sum: {sum(results.keys())}")

data = read_input()

instructions = parse_instructions(data)

result_p1 = calculate_instructions_deduplicated(
    instructions,
    length=3
)

print_results(result_p1)

result_p2 = calculate_instructions_deduplicated(
    instructions,
    limit=4
)

print_results(result_p2)