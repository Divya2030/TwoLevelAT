#ifndef __CPU_PRED_TWOLEVELAT_HH__
#define __CPU_PRED_TWOLEVELAT_HH__

#include <vector>
#include <string>

#include "cpu/pred/bpred_unit.hh"
#include "params/TwoLevelAT.hh"
#include "base/statistics.hh"

namespace gem5 {
namespace branch_prediction {

/**
 * TwoLevelAT: Yeh–Patt style two-level adaptive predictor.
 *
 *  - Per-address history register table (HRT): stores k-bit history per branch
 *  - Global pattern table (PT): 2^k entries of 2-bit saturating counters
 *  - Prediction: use BHR[PC] as index into PT; taken if counter >= 2
 *  - Update: train PT using *old* history, then shift in the outcome
 */
class TwoLevelAT : public BPredUnit
{
  public:
    TwoLevelAT(const TwoLevelATParams &params);

    bool lookup(ThreadID tid, Addr pc, void * &bp_history) override;

    void updateHistories(ThreadID tid, Addr pc, bool uncond,
                         bool taken, Addr target,
                         const StaticInstPtr &inst,
                         void * &bp_history) override;

    void update(ThreadID tid, Addr pc, bool taken,
                void * &bp_history, bool squashed,
                const StaticInstPtr &inst,
                Addr target) override;

    void squash(ThreadID tid, void * &bp_history) override;

  private:
    // ---------------------------
    // Parameters
    // ---------------------------
    std::string hrtType;    // kept for compatibility, but we implement IHRT-like
    int hrtEntries;         // number of per-address history registers
    int hrtAssoc;           // unused in this simplified implementation
    int historyBits;        // k: number of history bits
    std::string fsmType;    // currently only "2bit" supported

    // Mask for history bits (e.g., k=10 -> 0x3FF)
    uint32_t historyMask;

    // ---------------------------
    // Two-level tables
    // ---------------------------

    // Per-address History Register Table (HRT):
    // indexed by (pc >> 2) % hrtEntries, stores k-bit history per static branch
    std::vector<uint32_t> hrt;

    // Pattern Table (PT):
    // 2^k entries, 2-bit saturating counters (A2 automaton)
    // 0: strongly not taken, 1: weakly not taken
    // 2: weakly taken,       3: strongly taken
    std::vector<uint8_t> patternTable;

  public:
    // ---------------------------
    // Statistics
    // ---------------------------
    gem5::statistics::Scalar lookups;
    gem5::statistics::Scalar updates;
    gem5::statistics::Scalar mispreds;
    gem5::statistics::Scalar correct;
    gem5::statistics::Scalar condBranches;
    gem5::statistics::Formula accuracy;

    void regStats() override;
};

} // namespace branch_prediction
} // namespace gem5

#endif // __CPU_PRED_TWOLEVELAT_HH__

