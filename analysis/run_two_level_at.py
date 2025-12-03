from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.components.processors.cpu_types import CPUTypes
from gem5.components.memory import DualChannelDDR4_2400
from gem5.components.cachehierarchies.classic.private_l1_shared_l2_cache_hierarchy import (
    PrivateL1SharedL2CacheHierarchy,
)
from gem5.resources.resource import obtain_resource
from gem5.simulate.simulator import Simulator
from gem5.isas import ISA
from gem5.utils.requires import requires

# Require X86 (matches your build/gem5.opt)
requires(isa_required=ISA.X86)

from m5.objects import TwoLevelAT  # Our custom predictor

# -----------------------------
# Processor with custom BP
# -----------------------------
processor = SimpleProcessor(
    cpu_type=CPUTypes.TIMING,
    isa=ISA.X86,
    num_cores=1,
)

# Attach TwoLevelAT to core 0
processor.cores[0].core.branchPred = TwoLevelAT(
    hrt_type="IHRT",
    hrt_entries=4096,  # plenty for small to medium programs
    hrt_assoc=1,       # unused in current C++ impl
    history_bits=10,   # 2^10 = 1024-entry pattern table
    fsm_type="2bit",
)

# -----------------------------
# Cache + Memory
# -----------------------------
cache_hierarchy = PrivateL1SharedL2CacheHierarchy(
    l1d_size="32KiB",
    l1i_size="32KiB",
    l2_size="1MiB",
)

memory = DualChannelDDR4_2400(size="2GiB")

# -----------------------------
# Board (SE mode)
# -----------------------------
board = SimpleBoard(
    clk_freq="3GHz",
    processor=processor,
    cache_hierarchy=cache_hierarchy,
    memory=memory,
)

# Workload — you can change this to something more branchy later
board.set_se_binary_workload(
    obtain_resource("x86-hello64-static")
)

# -----------------------------
# Simulator
# -----------------------------
sim = Simulator(board=board)
sim.run()

# Print TwoLevelAT stats
stats = sim.get_stats()

print("\n==== TwoLevelAT Statistics ====")
for k, v in stats.items():
    if "TwoLevelAT" in k:
        print(f"{k}: {v}")

print("\nFull stats in m5out/stats.txt")

