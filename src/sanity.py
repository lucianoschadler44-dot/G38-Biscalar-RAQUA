#!/usr/bin/env python3
"""
SANITY GUARD — sciencIA
Biblioteca universal anti-artefato.
Todo script de calculo DEVE importar e usar SanityGuard.

Uso:
    from sanity import SanityGuard
    sg = SanityGuard("nome_do_teste")
    sg.trivial_case("LCDM_boost_1", computed=1.0, expected=1.0, tol=1e-6)
    sg.check_physical("g_obs > 0", g_obs > 0)
    sg.check_physical("monotonia", all(diff(v) >= 0))
    sg.check_range("chi2_per_pt", chi2/N, 0.1, 100.0)
    sg.cross_verify("metodo_alt", val_principal, val_alternativo, max_divergence=0.05)
    sg.back_of_envelope("ordem_magnitude", resultado, 1e-10, 1e-8)
    sg.finalize()  # ABORTA se qualquer check falhou

Schadler Tech | Schadler.Tech.IA@gmail.com | (45) 99113-3461
O diamante brilha onde o vacuo domina.
"""

import sys
import json
import os
from datetime import datetime, timezone


class SanityGuard:
    """Guardiao anti-artefato para calculos cientificos."""

    def __init__(self, test_name, output_dir=None):
        self.test_name = test_name
        self.checks = []
        self.passed = 0
        self.failed = 0
        self.warnings = 0
        self.started_at = datetime.now(timezone.utc)
        self.output_dir = output_dir or os.getcwd()
        self.finalized = False
        self._log(f"SanityGuard inicializado para: {test_name}")

    def _log(self, msg):
        ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        print(f"[SANITY] {ts} {msg}")

    def _record(self, check_type, name, passed, detail=""):
        status = "PASS" if passed else "FAIL"
        self.checks.append({
            "type": check_type,
            "name": name,
            "status": status,
            "detail": str(detail)[:200],
            "timestamp": datetime.now(timezone.utc).isoformat()
        })
        if passed:
            self.passed += 1
            self._log(f"  [{check_type}] {name}: PASS")
        else:
            self.failed += 1
            self._log(f"  [{check_type}] {name}: *** FAIL *** {detail}")

    # ══════════════════════════════════════════════════════════
    # CHECK 1: CASO TRIVIAL
    # ══════════════════════════════════════════════════════════

    def trivial_case(self, name, computed, expected, tol=1e-6):
        """Verifica caso trivial com resposta analitica conhecida.
        Ex: boost=1 no limite LCDM, chi2=0 para dados perfeitos, etc.
        """
        if expected == 0:
            diff = abs(computed)
        else:
            diff = abs(computed - expected) / max(abs(expected), 1e-30)

        passed = diff <= tol
        detail = f"computed={computed}, expected={expected}, rel_diff={diff:.2e}, tol={tol}"
        self._record("TRIVIAL", name, passed, detail)
        return passed

    # ══════════════════════════════════════════════════════════
    # CHECK 2: ASSERCOES FISICAS
    # ══════════════════════════════════════════════════════════

    def check_physical(self, name, condition, detail=""):
        """Verifica assertiva fisica booleana.
        Ex: g_obs > 0, velocidade < c, energia > 0, etc.
        """
        passed = bool(condition)
        self._record("PHYSICAL", name, passed, detail)
        return passed

    def check_range(self, name, value, vmin, vmax):
        """Verifica se valor esta dentro de range fisicamente plausivel."""
        passed = vmin <= value <= vmax
        detail = f"value={value}, range=[{vmin}, {vmax}]"
        self._record("RANGE", name, passed, detail)
        return passed

    def check_monotonic(self, name, values, increasing=True):
        """Verifica monotonia de uma sequencia."""
        if len(values) < 2:
            self._record("MONOTONIC", name, True, "sequence too short, trivially passed")
            return True
        if increasing:
            passed = all(values[i] <= values[i + 1] for i in range(len(values) - 1))
        else:
            passed = all(values[i] >= values[i + 1] for i in range(len(values) - 1))
        direction = "increasing" if increasing else "decreasing"
        detail = f"direction={direction}, len={len(values)}"
        self._record("MONOTONIC", name, passed, detail)
        return passed

    def check_finite(self, name, values):
        """Verifica se todos os valores sao finitos (sem NaN, Inf)."""
        import math
        if isinstance(values, (int, float)):
            values = [values]
        passed = all(math.isfinite(v) for v in values)
        n_bad = sum(1 for v in values if not math.isfinite(v))
        detail = f"total={len(values)}, non_finite={n_bad}"
        self._record("FINITE", name, passed, detail)
        return passed

    def check_positive(self, name, values):
        """Verifica se todos os valores sao positivos."""
        if isinstance(values, (int, float)):
            values = [values]
        passed = all(v > 0 for v in values)
        n_bad = sum(1 for v in values if v <= 0)
        detail = f"total={len(values)}, non_positive={n_bad}"
        self._record("POSITIVE", name, passed, detail)
        return passed

    # ══════════════════════════════════════════════════════════
    # CHECK 3: VERIFICACAO CRUZADA
    # ══════════════════════════════════════════════════════════

    def cross_verify(self, name, value_primary, value_alternative, max_divergence=0.05):
        """Compara resultado principal com metodo alternativo.
        Divergencia > max_divergence = FAIL.
        """
        if value_primary == 0 and value_alternative == 0:
            self._record("CROSS", name, True, "both zero")
            return True

        denom = max(abs(value_primary), abs(value_alternative), 1e-30)
        divergence = abs(value_primary - value_alternative) / denom

        passed = divergence <= max_divergence
        detail = (
            f"primary={value_primary}, alt={value_alternative}, "
            f"divergence={divergence:.4f}, max={max_divergence}"
        )
        self._record("CROSS", name, passed, detail)
        return passed

    # ══════════════════════════════════════════════════════════
    # CHECK 4: BACK OF ENVELOPE
    # ══════════════════════════════════════════════════════════

    def back_of_envelope(self, name, value, order_min, order_max):
        """Verifica se resultado esta na ordem de magnitude esperada.
        Ex: a0 deve estar entre 1e-11 e 1e-9.
        """
        passed = order_min <= abs(value) <= order_max
        detail = f"value={value:.4e}, expected_range=[{order_min:.1e}, {order_max:.1e}]"
        self._record("ENVELOPE", name, passed, detail)
        return passed

    # ══════════════════════════════════════════════════════════
    # CHECK 5: DIMENSIONAL / UNIDADES
    # ══════════════════════════════════════════════════════════

    def check_dimensions(self, name, value, unit_desc, expected_order):
        """Verifica consistencia dimensional (ordem de magnitude)."""
        import math
        if value == 0:
            self._record("DIMENSION", name, False, "value is zero")
            return False
        log_val = math.log10(abs(value))
        log_exp = math.log10(abs(expected_order))
        passed = abs(log_val - log_exp) < 3  # dentro de 3 ordens de magnitude
        detail = f"value={value:.2e} [{unit_desc}], expected_order={expected_order:.1e}, log_diff={abs(log_val - log_exp):.1f}"
        self._record("DIMENSION", name, passed, detail)
        return passed

    # ══════════════════════════════════════════════════════════
    # FINALIZE — OBRIGATORIO NO FIM DE CADA SCRIPT
    # ══════════════════════════════════════════════════════════

    def finalize(self):
        """Finaliza verificacao. ABORTA se qualquer check falhou.
        Deve ser chamado ANTES de salvar resultados.
        """
        self.finalized = True
        total = self.passed + self.failed
        elapsed = (datetime.now(timezone.utc) - self.started_at).total_seconds()

        self._log(f"{'=' * 50}")

        if self.failed == 0:
            self._log(f"[SANITY] TODOS CHECKS PASSARAM: {self.passed}/{total}")
            self._log(f"Tempo: {elapsed:.1f}s")
            tag = "PASSED"
        else:
            self._log(f"[SANITY] ARTEFATO DETECTADO: {self.failed} FALHAS em {total} checks")
            self._log(f"Tempo: {elapsed:.1f}s")
            tag = "FAILED"

        # Salvar relatorio JSON
        report = {
            "test_name": self.test_name,
            "tag": tag,
            "passed": self.passed,
            "failed": self.failed,
            "total": total,
            "elapsed_seconds": round(elapsed, 1),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "checks": self.checks
        }

        report_path = os.path.join(
            self.output_dir,
            f"SANITY_{self.test_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        )
        try:
            with open(report_path, "w") as f:
                json.dump(report, f, indent=2, ensure_ascii=False)
            self._log(f"Relatorio salvo: {report_path}")
        except Exception as e:
            self._log(f"WARN: nao salvou relatorio: {e}")

        if self.failed > 0:
            self._log(f"ABORTANDO — resultados NAO devem ser salvos!")
            sys.exit(1)

        return report

    def __del__(self):
        """Safety net: se finalize() nao foi chamado, alerta."""
        if not self.finalized and (self.passed + self.failed) > 0:
            print(
                f"\n[SANITY] AVISO: SanityGuard '{self.test_name}' tem "
                f"{self.passed + self.failed} checks mas finalize() NAO foi chamado!\n"
                f"Resultados NAO foram validados!\n",
                file=sys.stderr
            )


# ══════════════════════════════════════════════════════════════
# EXEMPLO DE USO
# ══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print("SanityGuard — teste de demonstracao\n")

    sg = SanityGuard("demo_test")

    # 1. Caso trivial: boost=1 no limite Newtoniano
    sg.trivial_case("LCDM_limit", computed=1.0000001, expected=1.0, tol=1e-5)

    # 2. Assercoes fisicas
    sg.check_physical("g_obs_positive", 9.81 > 0)
    sg.check_physical("v_subluminal", 1000 < 3e8, "v=1000 m/s")
    sg.check_range("chi2_per_pt", 4.96, 0.1, 50.0)
    sg.check_finite("velocities", [1.0, 2.5, 3.7, 100.2])
    sg.check_positive("masses", [1.0, 0.5, 1e10])

    # 3. Verificacao cruzada
    sg.cross_verify("metodo_A_vs_B", 4.96, 5.10, max_divergence=0.05)

    # 4. Back of envelope
    sg.back_of_envelope("a0_value", 3.785e-12, 1e-13, 1e-10)

    # 5. Dimensional
    sg.check_dimensions("L0_kpc", 2.75, "kpc", 1.0)

    # Finalizar (ABORTA se falhou)
    sg.finalize()
    print("\nTodos os checks passaram — seguro salvar resultados.")
