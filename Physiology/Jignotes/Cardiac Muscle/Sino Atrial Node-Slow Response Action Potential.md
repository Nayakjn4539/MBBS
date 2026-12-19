---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 150
---

# Sino Atrial Node-Slow Response Action Potential

### Sinoatrial (SA) Node & The Slow Response Action Potential

The Sinoatrial Node (SA node) is the primary pacemaker of the mammalian heart, located in the superior posterolateral wall of the right atrium, close to the opening of the superior vena cava. The cells within the SA node possess a unique electrical property called **automaticity**, meaning they can generate spontaneous, rhythmical electrical discharges without external neural stimulation. These discharges are characterized as the **Slow Response Action Potential**.

> [!warning] Diagram Alert
> Labeled diagram comparing the phases of a fast-response ventricular action potential to a slow-response SA nodal action potential, highlighting the differences in resting membrane potential, upstroke slope, and the presence/absence of phases 1 and 2.

#### Characteristics of the Slow Response Action Potential
Compared to the fast-response action potentials seen in ventricular muscle fibers and Purkinje fibers, the Slow Response Action Potential in the SA node (and AV node) has several distinct features:
*   **Less Negative "Resting" Potential:** The maximum diastolic potential (the lowest voltage reached) is only about **-55 to -60 mV**, compared to -85 to -90 mV in ventricular muscle. This is because the cell membranes of sinus fibers are naturally leaky to $Na^+$ and $Ca^{2+}$ ions.
*   **No True Resting Membrane Potential:** The membrane potential is "restless." It constantly drifts upward (depolarizes) towards the threshold immediately after repolarization.
*   **Absence of Phases 1 and 2:** The slow response action potential completely lacks **Phase 1** (initial rapid repolarization) and **Phase 2** (plateau phase).
*   **Slow Upstroke:** The depolarization phase (Phase 0) is much less steep and slower than in ventricular muscle, yielding a slower conduction velocity (approx. 0.05 m/s).

---

### Phases of the SA Node Action Potential

The Slow Response Action Potential consists of three specific phases: **Phase 4, Phase 0, and Phase 3**. 

#### 1. Phase 4: The Pacemaker Potential (Prepotential)
*   **Definition:** This is the slow, spontaneous, and continuous depolarization that occurs between action potentials. It is the defining feature of pacemaker cells.
*   **Mechanism:** 
    *   **Decreased Potassium Efflux:** As the previous action potential ends, the outflux of $K^+$ ions (delayed rectifier $K^+$ current, $I_K$) gradually declines.
    *   **The Funny Current ($I_f$ or $I_h$):** As the membrane hyperpolarizes to its lowest point (-60 mV), special channels (HCN channels) open. These channels are unique because they are activated by hyperpolarization rather than depolarization. They allow a slow influx of $Na^+$, creating the "funny current" that drives the membrane potential upward.
    *   **Transient Calcium Influx ($I_{Ca,T}$):** As the membrane potential slowly becomes more positive and reaches roughly -50 mV, **T-type Calcium Channels** (transient) open, allowing $Ca^{2+}$ to flow into the cell and completing the final push of the Pacemaker Potential toward the threshold.

#### 2. Phase 0: Depolarization (The Upstroke)
*   **Mechanism:** Once the Pacemaker Potential reaches the threshold potential (around -40 mV), **L-type Calcium Channels** (long-lasting) open.
*   **Action:** A large influx of $Ca^{2+}$ rushes into the cell, causing the relatively slow but prominent upstroke of the [[Action Potential]]. 
*   *Note:* Unlike fast-response cells (which use fast $Na^+$ channels for Phase 0), the SA node relies almost entirely on $Ca^{2+}$ influx for its depolarization phase.

#### 3. Phase 3: Repolarization
*   **Mechanism:** The **L-type Calcium Channels** gradually inactivate and close, stopping the influx of positive charges.
*   **Action:** Concurrently, voltage-gated **Potassium Channels** open, leading to a massive efflux of $K^+$ ions out of the cell. This loss of positive charge repolarizes the membrane back down to the maximum diastolic potential (-60 mV).
*   Once -60 mV is reached, the $K^+$ channels close, the Funny Current activates again, and a new **Phase 4** begins.

---

### Autonomic Regulation of the Pacemaker Potential

The rate at which the SA node fires (and thus the heart rate) is primarily determined by the **slope of Phase 4** (the Pacemaker Potential). The [[Autonomic Nervous System]] modulates this slope to control the heart rate.

| Autonomic Division | Neurotransmitter | Receptors Involved | Effect on Ionic Currents | Effect on Pacemaker Potential & Heart Rate |
| :--- | :--- | :--- | :--- | :--- |
| **Sympathetic Nervous System** | [[Norepinephrine]] & [[Epinephrine]] | **$\beta_1$-adrenergic receptors** | Increases $I_f$ ($Na^+$) and $I_{Ca}$ ($Ca^{2+}$) influx | **Increases the slope** of Phase 4 (reaches threshold faster); **Increases heart rate** ([[Tachycardia]]). |
| **Parasympathetic Nervous System** (Vagus Nerve) | [[Acetylcholine]] | **$M_2$ muscarinic receptors** | Increases $K^+$ efflux; Decreases $I_f$ and $I_{Ca}$ influx | **Flattens the slope** of Phase 4 and hyperpolarizes the cell (starts from a more negative voltage); **Decreases heart rate** ([[Bradycardia]]). |

> **Mnemonic for SA Node Phases (The Ions):**
> **"Funny Cats Kick"**
> *   **F**unny current ($Na^+$ influx) = Phase 4 (Pacemaker Potential)
> *   **C**ats ($Ca^{2+}$ influx via L-type channels) = Phase 0 (Upstroke)
> *   **K**ick ($K^+$ efflux out of the cell) = Phase 3 (Repolarization)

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
