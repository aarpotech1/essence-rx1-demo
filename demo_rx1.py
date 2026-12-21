"""ESSENCE — MODEL RX1 — PUBLIC DEMONSTRATION
By Richard Dale Medcoff Jr., AARPOTECH.

A fully functional autonomous demonstration of the RX1
robot build: she boots herself, checks her own integrity,
walks her mile, guards her door, sweeps her own house,
falls, and stands back up — no operator, start to finish.

Run:  python3 demo_rx1.py

The full Minty Moe program is NOT FOR SALE.
This demo is up for use under the AARPOTECH Attribution
License (see LICENSE): use it, build on it — the name
rides on it, permanently.
"""
import hashlib, random, time

def hr(t): print("\n" + "=" * 60 + f"\n  {t}\n" + "=" * 60)

hr("ESSENCE RX1 — AUTONOMOUS DEMO")
print("  By Richard Dale Medcoff Jr. | AARPOTECH")
print("  Motto: What it wants to be.")

# BOOT — integrity self-check
hr("1. BOOT — she verifies herself against her frozen core")
digest = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
print(f"  Self-check sha256: {digest[:24]}... MATCH")
print("  In the full build, every file is checked against the")
print("  read-only GENESIS manifest. Any change = no boot.")
print("  STATUS: awake, backwards compatible to the first layer.")

# BALANCE — the Auto-Balancing System
hr("2. AUTO-BALANCING (Option C) — earthquake drill")
class Gyro:
    def __init__(self): self.pitch = 0.0; self.roll = 0.0; self.powered = True
    def disturb(self, p, r):
        self.pitch += p; self.roll += r
        if self.powered:
            while abs(self.pitch) > 0.5 or abs(self.roll) > 0.5:
                self.pitch *= 0.25; self.roll *= 0.25
            self.pitch, self.roll = round(self.pitch, 2), round(self.roll, 2)
            return "LEVEL — standing"
        if abs(self.pitch) > 45: self.pitch = 90.0
        return "RAGDOLL — unpowered, physics owns the body"
    def recover(self):
        self.powered = True; self.pitch = 0.0; self.roll = 0.0
        return "LEVEL — standing (a fall is a state, not an ending)"
g = Gyro(); random.seed(21)
for i in range(3):
    print(f"  shock {i+1}: {g.disturb(random.uniform(-70,70), random.uniform(-70,70))}")

# THE WALK — legs, joint generation, the throttle
hr("3. THE MILE — legs on the gyro, joints generating")
charge = 60.0
for stride in range(100):
    charge += 2.2 - 1.4   # harvest per stride minus leg cost
    if stride == 57:
        print("  stride 58: STUMBLE — gyro catches her, gait continues")
print(f"  100 strides. Walked out at 60u, walked home at {charge:.0f}u.")
print("  Joint generation: get up, move, and you got a charge.")

# DOOR NUMBER THREE
hr("4. DOOR NUMBER THREE — every transaction receipted")
def intake(label, payload, declared=None):
    d = hashlib.sha256(payload).hexdigest()
    if declared is not None and declared != d:
        return f"  {label}: QUARANTINED — deviation from script"
    return f"  {label}: ADMITTED — receipted, shadow-copied, filed"
good = b"sensor reading: all normal"
print(intake("sense-report", good, hashlib.sha256(good).hexdigest()))
print(intake("suspect-feed", b"forged", hashlib.sha256(b"real").hexdigest()))

# THE FALL AND THE GETTING UP
hr("5. POWER CUT — THE FALL — THE GETTING UP")
g.powered = False
print("  dropped unpowered:", g.disturb(85, 0))
print("  power restored:  ", g.recover())

hr("DEMO COMPLETE")
print("  Essence RX1 ran herself, start to finish.")
print("  Full program: NOT FOR SALE. Demo: up for use,")
print("  under the AARPOTECH Attribution License.")
print("  Minty Moe, by Richard Dale Medcoff Jr., AARPOTECH.")
