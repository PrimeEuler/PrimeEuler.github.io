#!/usr/bin/env python3
"""Separate certification of anchor arc 4009 (Lane A left-extension handoff).

The anchor arc's actual representative is base.midpoint(cuts, 4009), which is
exactly x = 1.0, so the arc-4009 state is the anchor matrix itself.  This
script certifies that state with the independent row-streamed direct method
(prev.direct_stream) against the exact rational gate B4 < (41/10)^4, using
the anchor weight recomputed in this host environment (hash disclosed in the
output).  The anchor arc is NOT counted in the /8019 coverage by this
certificate's existence alone; the certificate is the explicit separate
certification the handoff requires.
"""
import hashlib
import json
import time
from fractions import Fraction as F
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = spec_from_file_location(
    "prev", HERE / "lane_a_v15_842_suzuki_r4_streamed_exact_support_scaling.py")
prev = module_from_spec(spec)
spec.loader.exec_module(prev)
base = prev.base

if __name__ == "__main__":
    started = time.perf_counter()
    max_state_error = base.certify_word_state_tolerance()
    labeled = prev.labeled_cuts()
    cuts = [item[0] for item in labeled]
    anchors = [i for i, (left, right) in enumerate(zip(cuts, cuts[1:]))
               if left[1] < 1 < right[0]]
    assert anchors == [4009]
    anchor = anchors[0]
    representative = base.midpoint(cuts, anchor)
    assert representative == 1.0
    b_anchor = base.assemble(prev.RADIUS, representative)
    weight, weight_seconds, _ = prev.streamed_anchor_weight(b_anchor)
    weight_sha = hashlib.sha256(weight.tobytes(order="C")).hexdigest()
    condition = F.from_float(float(weight.max())) / F.from_float(float(weight.min()))
    result = prev.direct_stream(b_anchor, weight, condition)
    upper = result["upper"]
    certificate = {
        "arc": anchor,
        "representative_x": representative,
        "representative_is_exact_anchor_point": True,
        "radius": prev.RADIUS,
        "dimension": int(b_anchor.shape[0]),
        "matrix_nnz": int(b_anchor.nnz),
        "cut_count": len(cuts),
        "weight_sha256": weight_sha,
        "weight_condition": float(condition),
        "weight_seconds": weight_seconds,
        "max_exact_word_state_error": float(max_state_error),
        "direct_outward_b4": float(upper),
        "direct_fourth_root": float(upper) ** 0.25,
        "direct_observed_b4": float(result["observed"]),
        "argmax": result["argmax"],
        "max_arithmetic_charge": float(result["max_arithmetic"]),
        "max_row_length": result["max_row_length"],
        "direct_seconds": result["seconds"],
        "target4": float(base.TARGET),
        "pass": bool(upper < base.TARGET),
        "counted_in_coverage": False,
        "method": "R4_anchor_arc_direct_stream_certification",
        "scope": "anchor_arc_4009_only_no_C4_no_C16",
    }
    text = json.dumps(certificate, sort_keys=True, indent=2) + "\n"
    out = HERE / "sandbox_suzuki_r4_anchor_arc_4009_certificate.json"
    out.write_text(text, encoding="utf-8")
    print("ANCHOR_CERT", json.dumps({
        "certificate": out.name,
        "certificate_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
        "direct_outward_b4": certificate["direct_outward_b4"],
        "direct_fourth_root": certificate["direct_fourth_root"],
        "weight_sha256": weight_sha,
        "pass": certificate["pass"],
        "wall_seconds": time.perf_counter() - started,
    }, sort_keys=True))
    print("STATUS=ANCHOR_ARC_4009_PASS" if certificate["pass"]
          else "STATUS=ANCHOR_ARC_4009_FAIL")
