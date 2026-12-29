#include "sacrifice_policy.h"
#include <cassert>

using chessenginex::SacrificeCandidate;
using chessenginex::SacrificePolicy;
using chessenginex::SacrificeVerdict;

int main() {
    const SacrificePolicy policy;

    // Sound sacrifice: compensation keeps the evaluated position close to baseline.
    assert(policy.evaluate({20, 5, 300, true, true}) == SacrificeVerdict::Accept);

    // A material grab by the opponent refutes the sacrifice.
    assert(policy.evaluate({20, -180, 300, true, true}) == SacrificeVerdict::Reject);

    // Do not decide from a tempting line if the opponent's best defence was not searched.
    assert(policy.evaluate({20, 10, 300, false, true}) == SacrificeVerdict::Unclear);

    // An unfinished search must not be treated as proof of compensation.
    assert(policy.evaluate({20, 10, 300, true, false}) == SacrificeVerdict::Unclear);

    // A quiet move is not a sacrifice candidate.
    assert(policy.evaluate({20, 10, 50, true, true}) == SacrificeVerdict::Reject);

    return 0;
}