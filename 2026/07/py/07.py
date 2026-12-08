import re
from enum import Enum
from dataclasses import dataclass, field
from typing import Optional, Tuple, Set, List
from collections import deque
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
    refs: Tuple[str, ...] = ()


@dataclass(eq=False)
class Vertex:
    cap: str
    x: Optional[int] = None
    y: Optional[int] = None
    defines: Set["Vertex"] = field(default_factory=set)
    instructions: List[Instruction] = field(default_factory=list)

    @property
    def defined(self):
        return self.x is not None and self.y is not None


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


def parse_instructions(data):
    vertices = {}

    for line in data.splitlines():
        cap, instruction_str = line.split(" is ", 1)
        instruction = parse_instruction(instruction_str)

        if cap not in vertices:
            vertices[cap] = Vertex(cap=cap)

        vertex = vertices[cap]
        vertex.instructions.append(instruction)

        if instruction.operation == InstructionType.AT:
            vertex.x = instruction.x
            vertex.y = instruction.y

        # Register reverse references
        for ref in instruction.refs:
            if ref not in vertices:
                vertices[ref] = Vertex(cap=ref)

            vertices[ref].defines.add(vertex)

    return vertices

def calculate_instruction(instruction, vertices):
    if instruction.operation == InstructionType.FROM:
        ref_vertex = vertices[instruction.refs[0]]

        return (
            ref_vertex.x + instruction.x,
            ref_vertex.y + instruction.y
        )

    elif instruction.operation == InstructionType.BETWEEN:
        ref_0 = vertices[instruction.refs[0]]
        ref_1 = vertices[instruction.refs[1]]

        return (
            (ref_0.x + ref_1.x) // 2,
            (ref_0.y + ref_1.y) // 2
        )


def bfs(vertices):
    queue = deque(
        vertex for vertex in vertices.values()
        if vertex.defined
    )

    visited = {
        vertex.cap for vertex in queue
    }

    logger.debug(queue)

    while queue:
        vertex = queue.popleft()

        logger.debug(f"BFS Vertex {vertex}")
        for dependent in vertex.defines:

            if dependent.cap in visited:
                continue

            if not all(
                ref in visited
                for instruction in dependent.instructions
                for ref in instruction.refs
            ):
                continue

            results = []

            for instruction in dependent.instructions:
                result = calculate_instruction(instruction, vertices)

                if result is None:
                    break

                results.append(result)

            else:
                # All instructions were evaluated.
                # Check that they agree on the location.
                if all(result == results[0] for result in results):
                    dependent.x, dependent.y = results[0]

                    visited.add(dependent.cap)
                    queue.append(dependent)

data = read_input()
vertices = parse_instructions(data)
bfs(vertices)

logger.info(vertices["SHOVEL"])
