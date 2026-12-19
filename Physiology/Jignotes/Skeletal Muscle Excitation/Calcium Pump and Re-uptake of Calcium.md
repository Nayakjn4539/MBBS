---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 116
---

# Calcium Pump and Re-uptake of Calcium

### [[Excitation-Contraction Coupling]]: The Role of Calcium

When an [[action potential]] travels along the [[sarcolemma]] and penetrates deep into the muscle fiber via the [[transverse tubules]] (or T tubules), it initiates a cascade of events known as excitation-contraction coupling. 

*   The depolarization of the T tubule membrane causes a physical, conformational change in the voltage-sensing dihydropyridine receptors (DHPR).
*   This conformational change physically pulls open the adjacent ryanodine receptors (RyR)—which act as calcium release channels—located in the terminal cisternae of the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]].
*   Consequently, stored calcium ions rapidly diffuse out of the sarcoplasmic reticulum and into the sarcoplasm to bathe the myofibrils, initiating the process of [[Mechanism of Skeletal Muscle Contraction|muscle contraction]].

> [!warning] Diagram Alert
> excitation-contraction coupling in skeletal muscle showing the action potential along the T-tubule interacting with DHP receptors, the opening of Ryanodine receptors on the sarcoplasmic reticulum, and the SERCA pump returning calcium

### The Calcium Pulse

The sharp influx of [[calcium]] creates a highly transient but massive spike in intracellular calcium levels.

1.  **Resting State:** Under normal resting conditions, the concentration of free calcium ions in the [[cytosol]] is extremely low (<10^-7 molar). At this concentration, the troponin-tropomyosin complex covers the active sites on actin filaments, keeping the muscle relaxed.
2.  **Excited State:** Full excitation of the T tubule and sarcoplasmic reticulum raises the local calcium concentration to approximately 2 × 10^-4 molar. This is a 500-fold increase and roughly 10 times the level required to cause maximum muscle contraction.
3.  **Duration:** This calcium pulse lasts for about 1/20 of a second in an average skeletal muscle fiber, allowing for a brief but powerful twitch.

### The Calcium Pump and [[Excitation-Contraction Coupling#Muscle Relaxation|Muscle Relaxation]]

Muscle contraction will continue as long as calcium ions remain in high concentration in the sarcoplasm. For muscle relaxation to occur, the calcium must be rapidly removed.

*   **The SERCA Pump:** The re-uptake of calcium is completely dependent on a specialized calcium pump known as SERCA (sarcoplasmic endoplasmic reticulum calcium ATPase).
*   **Active Transport:** SERCA is the most abundant protein in the sarcoplasmic reticulum of skeletal muscle. It utilizes energy derived from the hydrolysis of [[Adenosine Triphosphate|ATP]] to actively transport calcium ions from the sarcoplasm back into the sarcoplasmic reticulum, against their concentration gradient.
*   **Detachment:** As the SERCA pump lowers the cytosolic calcium concentration, calcium ions detach from [[Cardiac troponins|Troponin C]]. 
*   **Inhibition Restored:** The loss of calcium causes [[tropomyosin]] to return to its original position, blocking the myosin-binding sites on the actin filaments. Cross-bridge cycling ceases, and muscle relaxation ensues.

### Intracellular Storage: The Role of Calsequestrin

Once calcium is pumped back into the sarcoplasmic reticulum, it must be stored efficiently so that the SERCA pump does not have to work against an insurmountable concentration gradient.

*   **Calsequestrin** is a low-affinity, high-capacity calcium-binding protein found abundantly within the lumen of the terminal cisternae.
*   Because it binds so much calcium, it allows the sarcoplasmic reticulum to "store" calcium at exceptionally high concentrations (up to 10,000 times that of the resting cytosol) without increasing the free calcium gradient to a level that would stall the SERCA pump.
*   This high-density storage establishes a highly favorable concentration gradient that ensures a massive, rapid efflux of calcium the next time the ryanodine receptors open.

### Summary of Calcium Handling in Skeletal Muscle

| Phase | Principal Structure / Receptor | Action | Energy Requirement |
| :--- | :--- | :--- | :--- |
| **Release** | Dihydropyridine receptor (DHPR) & Ryanodine receptor (RyR) | Opens channels in the sarcoplasmic reticulum to allow passive diffusion of calcium into the sarcoplasm. | None (moves down concentration gradient) |
| **Re-uptake** | SERCA Pump | Actively transports calcium out of the sarcoplasm and back into the sarcoplasmic reticulum. | High (ATP hydrolysis required) |
| **Storage** | Calsequestrin | Binds and stores high volumes of calcium within the terminal cisternae. | None |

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
