---
status: pending
tags: []
subject: Physiology
topic: Cardiac Muscle
up: 146
---
# Electrical Properties of Cardiac Muscle

The cardiac muscle possesses unique electrical properties that allow the heart to function continuously and synchronously as a pump. These physiological properties are primarily categorized into **excitability** (bathmotropic effect), **conductivity** (dromotropic effect), and **auto-rhythmicity** or **automaticity** (chronotropic effect).

---

#### 1. Excitability (Bathmotropy)
Excitability is the ability of the cardiac tissue to respond to a stimulus by generating an [[action potential]]. 

**Types of Cardiac Action Potentials**
Depending on the tissue, cardiac action potentials are classified into two main types:

*   **Fast Response Action Potentials:** 
    *   **Location:** Ventricular muscle, atrial muscle, and Purkinje fibers.
    *   **Phases:** Contains 5 distinct phases (0, 1, 2, 3, 4).
    *   **Ionic Basis:** The rapid upstroke (Phase 0) is driven by a massive influx of sodium through fast voltage-gated sodium channels. A distinct plateau (Phase 2) is maintained by slow calcium influx through L-type calcium channels, which significantly prolongs the duration of the action potential (up to 0.2-0.3 seconds).
*   **Slow Response Action Potentials:**
    *   **Location:** Sinoatrial node (SA node) and atrioventricular node (AV node).
    *   **Phases:** Lacks the early repolarization (Phase 1) and true plateau (Phase 2). 
    *   **Ionic Basis:** The upstroke (Phase 0) is less steep and is primarily mediated by calcium influx via [[Methods of Transport Across cell Membrane|calcium channels]] rather than sodium. 

> [!warning] Diagram Alert
> graph comparing fast response ventricular action potential phases with slow response sinoatrial node action potential

**Refractory Periods and the All-or-None Law**
*   **Refractory Period (ARP):** Extends from the firing level (Phase 0) to roughly 1/3 of repolarization (mid-Phase 3). During this time (approx. 200–250 ms), the strongest stimulus cannot elicit a new action potential. **Clinical Significance:** This exceptionally long ARP prevents the [[tetanization]] (sustained contraction) of the heart muscle, which would be lethal as it would stop the heart's pumping action.
*   **Refractory Period (RRP):** Extends from 1/3 of repolarization to the start of the next depolarization. A stronger-than-normal stimulus can trigger an action potential during this phase.
*   **All-or-None Law:** The cardiac muscle cells are electrically connected via [[gap junctions]] in the [[intercalated discs]], forming a functional syncytium. Thus, a threshold stimulus will cause the entire atrial syncytium or ventricular syncytium to contract maximally, while a subthreshold stimulus produces no contraction at all.

---

#### 2. Conductivity (Dromotropy)
Conductivity is the ability of the cardiac muscle fibers to conduct electrical impulses from the pacemaker through the rest of the myocardium. The impulses spread rapidly from cell to cell via low-resistance gap junctions.

**The Conduction Pathway and Velocities**
The spread of the cardiac impulse is highly organized to ensure efficient pumping:

| Tissue / Structure | Conduction Velocity | Significance |
| :--- | :--- | :--- |
| **Sinoatrial node** | 0.05 m/s | Initiates the impulse. |
| **Internodal pathways** | 1.0 m/s | Transmits impulse across the atria. |
| **Atrioventricular node** | 0.05 m/s | Extremely slow conduction creates the [[AV nodal delay]]. This allows the atria to finish emptying blood into the ventricles before ventricular contraction begins. |
| **Bundle of His** | 1.0 m/s | Conducts impulse from AV node to the ventricles. |
| **Purkinje fibers** | 4.0 m/s | Exceptionally fast conduction ensures that the entire ventricular muscle contracts almost simultaneously for maximum pumping efficiency. |
| **Ventricular muscle** | 1.0 m/s | Impulse spreads through the contracting muscle. |

> **Mnemonic for Conduction Velocities:**
> Think of the **Nodes** as **"Snails"** (Slowest at 0.05 m/s) to ensure proper filling delays. 
> Think of the **Purkinje** system as a **"Porsche"** (Fastest at 4.0 m/s) for a rapid, synchronized squeeze!

> [!warning] Diagram Alert
> flowchart showing the cardiac conduction pathway from the sinoatrial node through to the purkinje fibers and indicating conduction velocities

---

#### 3. Auto-rhythmicity / Automaticity (Chronotropy)
Automaticity is the inherent capacity of the heart to spontaneously generate its own electrical impulses without external nerve innervation. 

**Mechanism of the Pacemaker Potential**
Unlike standard muscle cells, pacemaker cells have an unstable [[resting membrane potential]] (RMP). Instead of staying flat, their Phase 4 slowly drifts upwards (depolarizes) until it hits the threshold. This prepotential is driven by:
1.  A progressive decrease in $K^+$ efflux.
2.  The influx of $Na^+$ through specialized channels activated by hyperpolarization, known as **"funny" channels** ($I_f$ current).
3.  As the membrane potential becomes less negative, transient (T-type) and long-lasting (L-type) calcium channels open, generating the $Ca^{2+}$ influx that initiates the action potential upstroke.

**Hierarchy of Cardiac Pacemakers**
Several tissues in the heart possess automaticity, but they discharge at different intrinsic rates:
1.  **Sinoatrial node (SA node):** 60–100 impulses/minute. It serves as the primary pacemaker of the heart because it has the fastest rate of spontaneous discharge. 
2.  **Atrioventricular node (AV node):** 40–60 impulses/minute. Can take over if the SA node fails (forming a junctional rhythm).
3.  **Purkinje fibers / Ventricles:** 15–40 impulses/minute. Serves as a last-resort backup pacemaker.

Because the SA node depolarizes faster than any other tissue, it suppresses the slower pacemakers, a concept known as **overdrive suppression**. The intrinsic rate of the SA node is then constantly modulated by the [[autonomic nervous system]] (sympathetic and vagal tone) to meet the body's physiological demands.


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
