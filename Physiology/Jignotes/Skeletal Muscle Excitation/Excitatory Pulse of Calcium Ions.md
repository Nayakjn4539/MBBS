---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 117
---

# Excitatory Pulse of Calcium Ions

### Excitatory Pulse of Calcium Ions in Skeletal Muscle

The **excitatory pulse of calcium ions** refers to the rapid, transient rise and subsequent fall in the intracellular concentration of `calcium ions (Ca2+) within the `sarcoplasm following a muscle [[action potential]]. This pulse is the fundamental trigger for [[excitation-contraction coupling]] in `skeletal muscle.

#### Mechanism of Calcium Release (The Upstroke)

The generation of the calcium pulse involves a specialized interaction between the plasma membrane and the intracellular storage organelle.

- **Propagation of Action Potential:** A muscle `action potential` travels along the [[sarcolemma]] and plunges deep into the interior of the muscle fiber via the [[transverse tubules]] (T tubules).
- **Voltage Sensing:** The depolarization of the T tubule membrane induces a conformational change in voltage-sensing `dihydropyridine receptors (DHPRs) embedded in the T tubule membrane.
- **Mechanical Coupling:** In `skeletal muscle`, DHPRs act strictly as voltage sensors and are physically coupled to `ryanodine receptors (RyR) located on the `terminal cisternae of the adjacent [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR).
- **Calcium Efflux:** The physical unblocking of the RyR channels allows a massive, rapid diffusion of stored `calcium ions` out of the SR and into the `sarcoplasm` surrounding the `myofibrils.
- _Note on Extracellular Calcium:_ Unlike in [[cardiac muscle]], the influx of `calcium ions`from the[[extracellular fluid]] is _not_ required to trigger this release in skeletal muscle.

> [!warning] Diagram Alert
> flowchart showing the sequence of events from T-tubule depolarization to the opening of ryanodine receptors and subsequent calcium release

#### Mechanism of Calcium Re-uptake (The Downstroke)

For the muscle to relax, the excitatory calcium pulse must be rapidly terminated. This is an active, energy-dependent process.

- **The SERCA Pump:** Cytosolic calcium is cleared by a continuously active calcium pump located in the walls of the SR, known as the `SERCA pump (Sarcoplasmic Endoplasmic Reticulum Calcium ATPase).
- **Active Transport:** The `SERCA pump` utilizes [[adenosine triphosphate]] (ATP) to actively transport `calcium ions`from the`sarcoplasm` back into the SR lumen, working against a steep concentration gradient.
- **Intracellular Storage:** Once inside the SR, calcium binds to a high-capacity calcium-binding protein called `calsequestrin. This keeps the free Ca2+ concentration inside the SR relatively low, facilitating the continuous pumping action of SERCA.

#### Duration and Characteristics of the Calcium Pulse

The resting concentration of Ca2+ in the cytosol is incredibly low (too little to elicit contraction). The release of calcium from the SR raises this concentration high enough to saturate `troponin C and initiate `cross-bridge cycling.

- **Duration in Skeletal Muscle:** The total duration of a single excitatory calcium pulse in a typical skeletal muscle fiber lasts about **1/20 of a second** (approximately 50 milliseconds).
- **Summation and Tetanus:** During this brief pulse, a single muscle twitch occurs. If a continuous, uninterrupted contraction ([[tetanus]]) is required, a rapid sequence of action potentials must be fired to initiate a continuous series of calcium pulses, keeping the sarcoplasmic calcium levels persistently elevated.

#### Comparison Table: Skeletal vs. Cardiac Calcium Pulse

| Feature                                | `Skeletal Muscle`                                         | `Cardiac Muscle`                                                                     |
| :------------------------------------- | :-------------------------------------------------------- | :----------------------------------------------------------------------------------- |
| **Duration of Calcium Pulse**          | Extremely brief; ~1/20 of a second (50 ms).               | Considerably longer; ~1/3 of a second (333 ms).                                      |
| **Primary Trigger for SR Release**     | Direct mechanical/physical coupling between DHPR and RyR. | Calcium-induced calcium release (Extracellular Ca2+ enters via DHPR to trigger RyR). |
| **Requirement for Extracellular Ca2+** | Not required for the immediate contractile pulse.         | Absolutely required to initiate SR calcium release.                                  |

> **Mnemonic to Remember Receptor Locations:**
> **D**eep **T**ubules have **D**HPRs (Voltage sensors).
> **R**eticulum has **R**y**R**s (Release channels).

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
