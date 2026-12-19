---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 175
---

### Electrical Events During the Cardiac Cycle

The cardiac cycle consists of a perfectly timed succession of coordinated electrical and mechanical events that take place from the beginning of one heartbeat to the next. These electrical events govern the mechanical pumping of the heart and can be analyzed at both the cellular level (action potentials) and the surface level (electrocardiography).

#### The Cardiac Conduction System
The ordered excitation of the heart ensures that blood is pumped effectively. The electrical impulse follows a specialized pathway:
1. **Sinoatrial node (SA node):** The primary pacemaker of the heart where normal rhythmical electrical impulses are generated. 
2. **Internodal pathways:** Conduct the electrical impulse from the SA node through the atrial myocardium to the AV node.
3. **Atrioventricular node (AV node):** Delays the impulse transmission from the atria to the ventricles, ensuring that atrial contraction (primer pumping) is complete before ventricular contraction begins.
4. **Bundle of His and Bundle branches:** Conduct the impulse down the interventricular septum.
5. **Purkinje system:** A network of specialized, rapidly conducting fibers that spread the electrical excitation to all parts of the ventricular myocardium almost simultaneously.

*Mnemonic for the conduction pathway:* **S**end **A** **B**ig **P**ulse 
(**S**A node $\rightarrow$ **A**V node $\rightarrow$ **B**undle of His $\rightarrow$ **P**urkinje fibers)

> [!warning] Diagram Alert
> diagram of the conducting system of the heart showing the SA node, AV node, Bundle of His, bundle branches, and Purkinje fibers

#### Cellular Electrical Events: The Cardiac Action Potential
The electrical activity of the heart relies on specific ionic currents flowing across the myocardial cell membrane.

**Fast Response Action Potentials (e.g., Ventricular muscle):**
*   **Phase 0 (Rapid Depolarization):** Driven by rapid influx of sodium ions ($Na^+$) through voltage-gated [[Ion channels and pores|sodium channels]].
*   **Phase 1 (Initial Rapid Repolarization):** Inactivation of sodium channels.
*   **Phase 2 (Plateau Phase):** Driven by the slower influx of calcium ions ($Ca^{2+}$) through voltage-gated [[Methods of Transport Across cell Membrane|calcium channels]]. This phase greatly prolongs the depolarization and distinguishes cardiac muscle from skeletal muscle.
*   **Phase 3 (Final Repolarization):** Driven by the net efflux of potassium ions ($K^+$) through potassium channels, returning the cell to its resting state.
*   **Phase 4 (Resting Membrane Potential):** Maintained at approximately -90 mV.

**Slow Response Action Potentials (e.g., SA node and AV node):**
*   Exhibit a pacemaker potential (prepotential) that naturally drifts toward threshold due to "funny" currents ($I_h$) and transient calcium influx.

#### Surface Electrical Events: The Electrocardiogram (ECG)
The electrocardiogram (ECG) is the algebraic sum of all the action potentials from individual cardiac muscle fibers, recorded from the surface of the body.

*   **[[P wave]]:** Represents atrial depolarization. The upward deflection is relatively small because of the smaller muscle mass of the atria.
*   **QRS complex:** Represents ventricular depolarization. 
    *   **[[Q wave]]:** Represents excitation of the ventricular septum, depolarizing from left to right.
    *   **[[R wave]]:** Represents depolarization of the major ventricular muscle mass. This wave is large and corresponds mechanically to isovolumetric contraction (IVC) and acoustically to the first heart sound (HS1).
    *   **[[S wave]]:** Represents the late activation of the pulmonary conus and the posterobasal area of the left ventricle.
*   **[[T wave]]:** Represents ventricular repolarization. This wave corresponds acoustically to the second heart sound (HS2).
*   **[[U wave]]:** Represents the slow repolarization of the papillary muscles. 
*   **[[QT interval]]:** Represents the total duration of both ventricular depolarization and ventricular repolarization.

> [!warning] Diagram Alert
> normal electrocardiogram tracing mapping the P wave, QRS complex, T wave, and U wave onto a time scale aligned with mechanical events of the cardiac cycle

#### Summary of ECG Waves and Cycle Correlates

| ECG Wave/Interval | Electrical Event | Mechanical & Acoustic Correlates |
| :--- | :--- | :--- |
| **P wave** | Atrial depolarization | Followed by atrial systole |
| **QRS complex** | Ventricular depolarization | Isovolumetric contraction; Corresponds to first heart sound |
| **T wave** | Ventricular repolarization | Ventricular relaxation begins; Corresponds to second heart sound |
| **U wave** | Slow repolarization of papillary muscles | Late ventricular diastole |
| **QT interval** | Total ventricular electrical activity | Total duration of ventricular systole |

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
