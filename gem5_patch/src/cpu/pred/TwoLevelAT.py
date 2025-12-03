from m5.params import *
from m5.SimObject import SimObject
from m5.objects.BranchPredictor import BranchPredictor


class TwoLevelAT(BranchPredictor):
    type = "TwoLevelAT"
    cxx_class = "gem5::branch_prediction::TwoLevelAT"
    cxx_header = "cpu/pred/TwoLevelAT.hh"

    # HRT type: kept for compatibility, but current C++
    # implementation behaves like a per-address (IHRT-style)
    # table indexed by PC. Values: "IHRT", "AHRT", "HHRT".
    hrt_type = Param.String("IHRT", "History Representation Table type")

    # Number of per-address history registers (HRT entries)
    hrt_entries = Param.Int(4096, "Number of HRT entries (total)")

    # Associativity for AHRT (currently unused in C++ impl, but
    # kept so that config scripts do not break)
    hrt_assoc = Param.Int(1, "Associativity for AHRT (unused)")

    # Number of history bits k (size of pattern table = 2^k)
    history_bits = Param.Int(10, "Number of history bits (k)")

    # FSM type of the pattern table entries
    fsm_type = Param.String("2bit", "FSM type (e.g., 2bit)")

