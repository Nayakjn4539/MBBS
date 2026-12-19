---
status: pending
tags: []
subject: Physiology
topic: Membrane Potentials And Action Potentials
up: 64
---

# Action Potential

The `action potential is a rapid, all-or-none change in the [[membrane potential]], followed by a return to the [[resting membrane potential]]. It is the primary mechanism by which an `excitable cell (such as a neuron or muscle fiber) transmits electrical signals across long distances. Once initiated, the `action potential` propagates along the cell membrane with a constant amplitude and shape, regardless of the stimulus magnitude, adhering strictly to the `all-or-none law.

> [!warning] Diagram Alert
> phases of action potential showing depolarization repolarization and after hyperpolarization with corresponding sodium and potassium conductances

#### Phases of the Action Potential and Ionic Basis

The generation of an `action potential` relies heavily on the sequential opening and closing of specific `ion channels, primarily `voltage-gated sodium channels and `voltage-gated potassium channels.

- **Resting State:** The `resting membrane potential` is typically around -70 mV for a standard [[neuron]]. The membrane has a high `potassium conductance relative to sodium, meaning it is highly permeable to `potassium ions.
- **Depolarization Phase:** Upon reaching the threshold potential (approximately -55 mV), `voltage-gated sodium channels`open rapidly. The massive`sodium influx into the cell neutralizes the negative intracellular charge, causing the potential to spike upwards.
- **Overshoot:** In large nerve fibers, the influx of positive charges is so tremendous that the `membrane potential` transiently crosses the zero level, becoming positive (peaking around +35 mV).
- **Repolarization Phase:** Within a fraction of a millisecond, the `voltage-gated sodium channels` close due to voltage inactivation, and `voltage-gated potassium channels`fully open. The rapid`potassium efflux out of the cell removes positive charges from the interior, restoring the negative `membrane potential`.
- **After-Hyperpolarization (Undershoot):** The `voltage-gated potassium channels` are slow to close, allowing excess `potassium ions` to exit the cell. This briefly drives the `membrane potential` to a value more negative than the resting state, bringing it closer to the Nernst potential for potassium.

_Mnemonic for Ionic Movements:_
**DNI & RKE**
**D**epolarization = **N**a+ **I**nflux (Sodium goes IN)
**R**epolarization = **K**+ **E**fflux (Potassium goes OUT)

#### Restoration of Ionic Gradients

While repolarization restores the _electrical_ gradient, a single `action potential` slightly alters the intracellular and extracellular concentration of `sodium ions and `potassium ions`. Over time, these chemical gradients are fully re-established by the `Na+-K+ ATPase pump, an active metabolic process utilizing [[adenosine triphosphate]] (ATP) to pump sodium back out of the cell and potassium back in.

#### Generation of the Action Potential

The `membrane potential` must be depolarized to a critical threshold level to generate a spike.

1.  **Local Response (Electrotonic Potential):** A subthreshold stimulus causes a localized, non-propagated depolarizing potential that decays exponentially over time and distance.
2.  **Positive-Feedback Cycle (Hodgkin Cycle):** Once a suprathreshold stimulus pushes the membrane to the `firing level (-55 mV), the initial `depolarization opens `voltage-gated sodium channels`. The resulting `sodium influx` causes further depolarization, which opens even more sodium channels in an explosive positive-feedback loop until all available channels are open.

#### Refractory Periods

During and immediately following an `action potential`, the excitability of the [[cell membrane]] is altered, dictating the maximum firing rate of the neuron.

| Refractory Period                                           | Definition & Mechanism                                                                                                                                                                                                                                                      | Significance                                                                   |
| :---------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------- |
| **[[Refractory Period\|Absolute Refractory Period]] (ARP)** | The period from the `firing level` until repolarization is about one-third complete. No stimulus, regardless of strength, can elicit a new action potential. It is caused by the voltage inactivation of `voltage-gated sodium channels`.                                | Prevents overlapping action potentials and ensures unidirectional propagation. |
| **Relative Refractory Period (RRP)** | Lasts from the end of the ARP until the onset of `after-depolarization. A second action potential *can* be generated, but only by a stronger-than-normal `suprathreshold stimulus`. Caused by delayed closure of K+ channels and gradual de-inactivation of Na+ channels. | Allows for variable firing frequencies based on stimulus intensity.            |

#### Propagation (Conduction) of the Action Potential

An `action potential` elicited at one point on an excitable membrane excites adjacent portions of the membrane, traveling down the entire length of the `axon without losing amplitude.

**Conduction in Unmyelinated Axons:**

- Uses **`continuous conduction**.
- The inward current of sodium at the active site creates `local circuit currents.
- Positive electrical charges flow to adjacent resting membrane areas, depolarizing them to the threshold voltage.
- The new areas generate an action potential, repeating the process sequentially.

**Conduction in Myelinated Axons:**

- Uses **[[saltatory conduction]]**.
- The `myelin sheath, formed by [[Leprosy|Schwann cells]] in the peripheral nervous system and `oligodendrocytes in the central nervous system, acts as an electrical insulator.
- `Voltage-gated sodium channels` are highly concentrated exclusively at the bare gaps known as the nodes of Ranvier.
- Local currents flow through the surrounding [[extracellular fluid]] and the `axoplasm, jumping from one node to the next.

| Feature                      | `Unmyelinated Axons                                                      | `Myelinated Axons                                                                 |
| :--------------------------- | :----------------------------------------------------------------------- | :-------------------------------------------------------------------------------- |
| **Mode of Propagation**      | `Continuous conduction`                                                  | `Saltatory conduction`,                                                           |
| **Speed/Velocity**           | Slow conduction velocity                                                 | Rapid conduction velocity (up to 50 times faster)                                 |
| **Energy Expenditure**       | High energy consumption (requires massive `Na+-K+ ATPase pump` activity) | Low energy consumption (ion fluxes are restricted only to the `nodes of Ranvier`) |
| **Ion Channel Distribution** | Uniformly distributed along the `axolemma                                | Clustered almost entirely at the `nodes of Ranvier`,                              |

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
