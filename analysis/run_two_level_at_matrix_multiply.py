import argparse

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
from m5.objects import TwoLevelAT

# Require X86 gem5 build
requires(isa_required=ISA.X86)

# -------------------------------------------------------
# Command-line arguments
# -------------------------------------------------------
parser = argparse.ArgumentParser()
parser.add_argument("--cmd", type=str, default=None,
                    help="Path to custom binary to run")
args = parser.parse_args()

# -------------------------------------------------------
# CPU with our TwoLevelAT Predictor
# -------------------------------------------------------
processor = SimpleProcessor(
    cpu_type=CPUTypes.TIMING,
    isa=ISA.X86,
    num_cores=1,
)

processor.cores[0].core.branchPred = TwoLevelAT(
    hrt_type="IHRT",
    hrt_entries=4096,   # use high entries for fewer collisions
    hrt_assoc=1,        # currently unused
    history_bits=10,    # 1024 pattern table entries
    fsm_type="2bit",
)

# -------------------------------------------------------
# Cache + Memory configuration
# -------------------------------------------------------
cache_hierarchy = PrivateL1SharedL2CacheHierarchy(
    l1d_size="32KiB",
    l1i_size="32KiB",
    l2_size="1MiB",
)

memory = DualChannelDDR4_2400(size="2GiB")

# -------------------------------------------------------
# SE-mode board
# -------------------------------------------------------
board = SimpleBoard(
    clk_freq="3GHz",
    processor=processor,
    cache_hierarchy=cache_hierarchy,
    memory=memory,
)

# -------------------------------------------------------
# Workload selection
# -------------------------------------------------------
if args.cmd:
    print(f"▶ Running custom binary: {args.cmd}")
    board.set_se_binary_workload(args.cmd)

else:
    print("▶ No custom workload given; running x86-matrix-multiply benchmark")
    board.set_se_binary_workload(
        obtain_resource("x86-matrix-multiply")
    )

# -------------------------------------------------------
# Run simulation
# -------------------------------------------------------
sim = Simulator(board=board)
sim.run()

# -------------------------------------------------------
# Print stats
# -------------------------------------------------------
stats = sim.get_stats()

print("\n==== TwoLevelAT Statistics ====")
for k, v in stats.items():
    if "TwoLevelAT" in k:
        print(f"{k}: {v}")

print("\nFull stats saved in m5out/stats.txt")

