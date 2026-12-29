from pathlib import Path

root = Path("stockfish-src/src")
search = root / "search.cpp"
engine = root / "engine.cpp"

s = search.read_text()
e = engine.read_text()

# Stockfish compiles copied sources from src/temp_builds/<arch>, so the
# custom header must be referenced relative to that build directory.
s = s.replace('#include "sacrifice_policy.h"', '#include "../../sacrifice_policy.h"')

if '#include "../../sacrifice_policy.h"' not in s:
    anchor = '#include "search.h"\n'
    if anchor not in s:
        raise SystemExit("search.cpp include anchor not found")
    s = s.replace(anchor, anchor + '\n#include "../../sacrifice_policy.h"\n', 1)

anchor = '    usize multiPV = usize(options["MultiPV"]);\n'
replacement = anchor + '    if (options["Sacrifice Intelligence"])\n        multiPV = std::max(multiPV, usize(4));\n'
if 'multiPV = std::max(multiPV, usize(4));' not in s:
    if anchor not in s:
        raise SystemExit("MultiPV anchor not found")
    s = s.replace(anchor, replacement, 1)

anchor = '''    if (!limits.depth && !skill.enabled())
        bestThread = threads.get_best_thread()->worker.get();

    main_manager()->iterValue.fill(bestThread->rootMoves[0].score);
'''
replacement = '''    if (!limits.depth && !skill.enabled())
        bestThread = threads.get_best_thread()->worker.get();

    // Conservative first layer: accept only a fully searched candidate whose
    // PV shows an immediate direct capture of the moved piece.
    if (options["Sacrifice Intelligence"] && !skill.enabled()
        && bestThread->rootMoves.size() > 1 && !bestThread->rootMoves[0].is_inexact())
    {
        const auto material_value = [](PieceType pt) {
            switch (pt)
            {
            case PAWN: return 100;
            case KNIGHT: return 320;
            case BISHOP: return 330;
            case ROOK: return 500;
            case QUEEN: return 900;
            default: return 0;
            }
        };

        const Value baseline = bestThread->rootMoves[0].score;
        const usize candidateCount =
          std::min(bestThread->rootMoves.size(),
                   std::max(usize(4), usize(options["MultiPV"])));

        for (usize i = 1; i < candidateCount; ++i)
        {
            const auto& candidate = bestThread->rootMoves[i];
            if (candidate.is_inexact() || candidate.score == -VALUE_INFINITE
                || candidate.pv.size() < 2)
                continue;

            const Move first = candidate.pv[0];
            const Move reply = candidate.pv[1];
            if (reply.to_sq() != first.to_sq())
                continue;

            const int given = material_value(type_of(bestThread->rootPos.moved_piece(first)));
            const chessenginex::SacrificeCandidate test{
              int(baseline), int(candidate.score), given, true, true};
            const chessenginex::SacrificePolicy policy;
            if (policy.evaluate(test) == chessenginex::SacrificeVerdict::Accept)
            {
                std::swap(bestThread->rootMoves[0], bestThread->rootMoves[i]);
                break;
            }
        }
    }

    main_manager()->iterValue.fill(bestThread->rootMoves[0].score);
'''
if 'Conservative first layer: accept only' not in s:
    if anchor not in s:
        raise SystemExit("root selection anchor not found")
    s = s.replace(anchor, replacement, 1)

search.write_text(s)

anchor = '    options.add(  //\n      "MultiPV", Option(1, 1, MAX_MOVES));\n'
replacement = anchor + '\n    options.add("Sacrifice Intelligence", Option(true));\n'
if '"Sacrifice Intelligence"' not in e:
    if anchor not in e:
        raise SystemExit("engine option anchor not found")
    e = e.replace(anchor, replacement, 1)
engine.write_text(e)

(root / "sacrifice_policy.h").write_text(
    Path("app/src/main/cpp/sacrifice_policy.h").read_text()
)
print("Applied conservative root sacrifice selection patch.")
