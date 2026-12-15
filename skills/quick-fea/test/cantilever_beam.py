"""Test part for quick-fea: straight cantilever beam (validation case).

Aluminium 6061 cantilever, 100 long x 20 wide x 10 thick.
Fixed at x=0 face, 500 N downward (-Z) at the x=100 tip face.

Hand calc (Euler-Bernoulli, references/hand_calcs.md):
  I = b*h^3/12 = 20*10^3/12 = 1666.67 mm^4, c = 5 mm
  sigma_max = F*L*c/I = 500*100*5/1666.67 = 150.0 MPa
  delta_max = F*L^3/(3*E*I) = 500*100^3/(3*69000*1666.67) = 1.449 mm
  f1 = (1.875^2/2pi)*sqrt(E*I/(rho*A*L^4)) = 816.6 Hz (rho=2.7e-9 t/mm^3)
"""
import cadquery as cq

# ============================================================
# PARAMETERS (mm)
# ============================================================
PARAMS = {
    "length": 100.0,   # X, cantilever span
    "width": 20.0,     # Y
    "thickness": 10.0, # Z
}
DENSITY_KG_M3 = 2700.0  # aluminium 6061

L = PARAMS["length"]
W = PARAMS["width"]
T = PARAMS["thickness"]

assert L > 0 and W > 0 and T > 0, "dimensions must be positive"
assert L / T >= 5, "beam too stubby for beam-theory hand check"

result = (
    cq.Workplane("XY")
    .box(L, W, T, centered=(True, True, False))
    .translate((L / 2, 0, 0))  # x in [0, L], y in [-W/2, W/2], z in [0, T]
)
