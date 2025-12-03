#include "cpu/pred/TwoLevelAT.hh"

#include "base/logging.hh"

namespace gem5 {
namespace branch_prediction {

TwoLevelAT::TwoLevelAT(const TwoLevelATParams &params)
    : BPredUnit(params),
      hrtType(params.hrt_type),
      hrtEntries(params.hrt_entries),
      hrtAssoc(params.hrt_assoc),
      historyBits(params.history_bits),
      fsmType(params.fsm_type)
{
    if (historyBits <= 0 || historyBits > 16) {
        panic("TwoLevelAT: history_bits must be in (0, 16], got %d\n",
              historyBits);
    }

    historyMask = (1u << historyBits) - 1u;

    if (hrtEntries <= 0) {
        panic("TwoLevelAT: hrt_entries must be > 0, got %d\n", hrtEntries);
    }

    // Per-address history registers, initially all zero
    hrt.assign(hrtEntries, 0u);

    // Pattern table: 2^k entries.
    const uint32_t ptSize = 1u << historyBits;
    patternTable.assign(ptSize, 2u); // weakly taken by default (A2 automaton)
}

/******************************************************
 *                Statistics registration
 *****************************************************/
void
TwoLevelAT::regStats()
{
    BPredUnit::regStats();

    using namespace gem5::statistics;

    lookups
        .name("TwoLevelAT.lookups")
        .desc("Number of BP lookups");

    updates
        .name("TwoLevelAT.updates")
        .desc("Number of BP updates");

    mispreds
        .name("TwoLevelAT.mispreds")
        .desc("Mispredictions");

    correct
        .name("TwoLevelAT.correct")
        .desc("Correct predictions");

    condBranches
        .name("TwoLevelAT.cond_branches")
        .desc("Conditional branches encountered");

    accuracy
        .name("TwoLevelAT.accuracy")
        .desc("Prediction accuracy (%) over resolved branches")
        .prereq(updates)
        = (correct / updates) * 100;
        // equivalently: (correct / (correct + mispreds)) * 100

}

/******************************************************
 *                      LOOKUP
 *
 * Lookup uses the *current* per-address history (HRT)
 * as an index into the pattern table (PT).
 *****************************************************/
bool
TwoLevelAT::lookup(ThreadID tid, Addr pc, void * &bp_history)
{
    // Index for per-address history table
    const uint32_t hrtIndex = (pc >> 2) % hrtEntries;

    // Current history for this branch
    const uint32_t hist = hrt[hrtIndex] & historyMask;

    // Pattern table index = history bits
    const uint8_t counter = patternTable[hist];

    // Count lookup (for all branches the core passes to us)
    lookups++;

    // Taken if counter in {2,3}
    return counter >= 2;
}

/******************************************************
 *                UPDATE HISTORIES
 *
 * For this simplified implementation (in-order style),
 * we only count conditional branches here. The actual
 * history shift is done in update().
 *****************************************************/
void
TwoLevelAT::updateHistories(ThreadID tid, Addr pc, bool uncond,
                            bool taken, Addr target,
                            const StaticInstPtr &inst,
                            void * &bp_history)
{
    // Count conditional branches only
    if (inst && inst->isCondCtrl()) {
        condBranches++;
    }

    // We do NOT update the history here. We update it
    // in update() after training the pattern table.
}

/******************************************************
 *                      UPDATE
 *
 * Implements the Yeh–Patt-style training:
 *
 *  - Use the *old* history to:
 *      * re-derive the predicted direction
 *      * update the pattern table (2-bit counter)
 *  - Then shift the actual outcome into the history.
 *****************************************************/
void
TwoLevelAT::update(ThreadID tid, Addr pc, bool taken,
                   void * &bp_history, bool squashed,
                   const StaticInstPtr &inst, Addr target)
{
    // If this was squashed (wrong-path), you could skip
    // updating. For now, we simply ignore 'squashed' and
    // always train on committed branches.
    updates++;

    const uint32_t hrtIndex = (pc >> 2) % hrtEntries;

    // Old history BEFORE including this outcome
    const uint32_t oldHist = hrt[hrtIndex] & historyMask;

    // Recompute prediction using old history
    uint8_t &counter = patternTable[oldHist];
    const bool pred = (counter >= 2);

    if (pred != taken)
        mispreds++;
    else
        correct++;

    // 2-bit saturating counter update (A2)
    if (taken) {
        if (counter < 3)
            counter++;
    } else {
        if (counter > 0)
            counter--;
    }

    // Finally, update the per-address history with the
    // new outcome, maintaining k bits.
    uint32_t newHist = ((oldHist << 1) | (taken ? 1u : 0u)) & historyMask;
    hrt[hrtIndex] = newHist;
}

void
TwoLevelAT::squash(ThreadID tid, void * &bp_history)
{
    // We are not keeping speculative state in this
    // simplified implementation, so nothing to do.
}

} // namespace branch_prediction
} // namespace gem5

