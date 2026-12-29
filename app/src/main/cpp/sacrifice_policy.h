#pragma once

#include <algorithm>

namespace chessenginex {

// Scores are centipawns from the perspective of the player considering the move.
// candidate_score must come from a search where the opponent is allowed to choose
// their strongest reply. It must not be a cooperative or attacker-only variation.
struct SacrificeCandidate {
    int baseline_score_cp;
    int candidate_score_cp;
    int material_given_cp;
    bool opponent_best_reply_searched;
    bool search_complete;
};

enum class SacrificeVerdict { Reject, Unclear, Accept };

struct SacrificePolicy {
    // Balanced strictness: tolerate a small positional concession, but do not
    // approve a sacrifice whose best-defence evaluation falls too far behind.
    int max_score_loss_cp = 35;
    int minimum_material_given_cp = 100;

    SacrificeVerdict evaluate(const SacrificeCandidate& candidate) const {
        if (candidate.material_given_cp < minimum_material_given_cp)
            return SacrificeVerdict::Reject;

        if (!candidate.search_complete || !candidate.opponent_best_reply_searched)
            return SacrificeVerdict::Unclear;

        const int loss = candidate.baseline_score_cp - candidate.candidate_score_cp;
        return loss <= max_score_loss_cp ? SacrificeVerdict::Accept
                                         : SacrificeVerdict::Reject;
    }
};

}  // namespace chessenginex