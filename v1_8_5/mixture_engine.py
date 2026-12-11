from dataclasses import dataclass
import math

R = 8.31446261815324

@dataclass(frozen=True)
class MixtureComponent:
    name: str
    mole_fraction: float
    critical_temperature_k: float
    critical_pressure_mpa: float
    acentric_factor: float
    molar_mass_kg_mol: float

def _cubic_real_roots(a, b, c):
    # Solve x^3 + a*x^2 + b*x + c = 0
    p = b - a*a/3
    q = 2*a**3/27 - a*b/3 + c
    disc = (q/2)**2 + (p/3)**3
    if disc > 1e-14:
        s = math.sqrt(disc)
        u = math.copysign(abs(-q/2+s)**(1/3), -q/2+s)
        v = math.copysign(abs(-q/2-s)**(1/3), -q/2-s)
        return [u+v-a/3]
    if abs(p) < 1e-14: return [-a/3]
    radius = 2*math.sqrt(max(0, -p/3))
    arg = max(-1, min(1, (3*q/(2*p))*math.sqrt(-3/p)))
    theta = math.acos(arg)/3
    return sorted(radius*math.cos(theta-2*math.pi*k/3)-a/3 for k in range(3))

def calculate_pr_mixture(components, pressure_mpa, temperature_k, kij=None):
    components = tuple(components)
    if not components: raise ValueError("At least one component is required")
    if pressure_mpa <= 0 or temperature_k <= 0: raise ValueError("P and T must be > 0")
    x = [c.mole_fraction for c in components]
    if any(not math.isfinite(v) or v < 0 for v in x): raise ValueError("Invalid mole fraction")
    if abs(sum(x)-1) > 1e-6: raise ValueError("Mole fractions must sum to 1.0")
    n = len(components)
    if kij is None: kij = [[0.0]*n for _ in range(n)]
    if len(kij) != n or any(len(row) != n for row in kij): raise ValueError("kij must be n x n")
    for i in range(n):
        for j in range(n):
            if not math.isfinite(kij[i][j]) or abs(kij[i][j]-kij[j][i]) > 1e-12:
                raise ValueError("kij must be finite and symmetric")
    ai, bi = [], []
    P = pressure_mpa*1e6
    for c in components:
        if not c.name or min(c.critical_temperature_k, c.critical_pressure_mpa, c.molar_mass_kg_mol) <= 0:
            raise ValueError("Invalid component critical properties or molecular weight")
        if not -1 <= c.acentric_factor <= 2: raise ValueError("Invalid acentric factor")
        tr = temperature_k/c.critical_temperature_k
        kap = 0.37464 + 1.54226*c.acentric_factor - 0.26992*c.acentric_factor**2
        alpha = (1 + kap*(1-math.sqrt(tr)))**2
        ac = 0.45724*R**2*c.critical_temperature_k**2/(c.critical_pressure_mpa*1e6)
        bc = 0.07780*R*c.critical_temperature_k/(c.critical_pressure_mpa*1e6)
        ai.append(ac*alpha); bi.append(bc)
    am = sum(x[i]*x[j]*math.sqrt(ai[i]*ai[j])*(1-kij[i][j])
             for i in range(n) for j in range(n))
    bm = sum(x[i]*bi[i] for i in range(n))
    A = am*P/(R**2*temperature_k**2); B = bm*P/(R*temperature_k)
    roots = _cubic_real_roots(B-1, A-3*B*B-2*B, -(A*B-B*B-B**3))
    valid = [z for z in roots if z > B and math.isfinite(z)]
    if not valid: raise ValueError("No admissible vapor root")
    Z = max(valid)
    mw = sum(x[i]*components[i].molar_mass_kg_mol for i in range(n))
    vm = Z*R*temperature_k/P
    return {
        "model": "Peng-Robinson 1976; classical quadratic mixing rules",
        "phase_root": "largest admissible real root (vapor-root convention)",
        "pressure_mpa_abs": pressure_mpa, "temperature_k": temperature_k,
        "compressibility_factor_z": Z, "density_kg_m3": mw/vm,
        "molar_mass_kg_mol": mw, "molar_volume_m3_mol": vm,
        "mixture_a_pa_m6_mol2": am, "mixture_b_m3_mol": bm,
        "A": A, "B": B, "real_roots": tuple(roots),
        "assumptions": ["mole fractions", "classical quadratic mixing rules",
                        "kij user supplied or assumed zero", "no phase-stability or flash calculation"]
    }
