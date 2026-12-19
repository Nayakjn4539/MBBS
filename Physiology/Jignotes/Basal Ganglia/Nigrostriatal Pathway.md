---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1273
---

# Nigrostriatal Pathway

### Anatomy and Course of the Nigrostriatal Pathway

The nigrostriatal pathway is a critical neural circuit within the basal ganglia that is primarily responsible for planning, programming, and executing motor functions. 

*   **Origin:** The cell bodies of these neurons are located in the pars compacta of the [[substantia nigra]] (SNpc), situated in the midbrain.
*   **Destination:** The nerve fibers project to the neostriatum, which consists of the [[caudate nucleus]] and the [[putamen]].
*   **Neurotransmitter:** This is a dopaminergic pathway. The neurons synthesize and secrete [[Dopamine Precursor - Levodopa|dopamine]] at their presynaptic terminals within the striatum.

### Mechanism of Action: Dual Receptor Modulation

The nigrostriatal system is essential for maintaining normal [[muscle tone]], posture, and voluntary movements. Dopamine released into the striatum exerts its modulatory effects by acting on two distinct populations of medium spiny neurons via different dopamine receptors:

1.  **D1 receptors (Excitatory):** These are located on striatal neurons that form the direct pathway (which projects directly to the globus pallidus internus or GPi). The binding of dopamine to D1 receptors *excites* these neurons, which in turn facilitates motor activity by inhibiting the GPi (thereby disinhibiting the [[thalamus]]).
2.  **D2 receptors (Inhibitory):** These are found on striatal neurons that participate in the indirect pathway (which projects to the globus pallidus externus or GPe). The binding of dopamine to D2 receptors *inhibits* these neurons. Because the indirect pathway normally acts to suppress movement, inhibiting this pathway removes the suppression. 

**Net Effect:** 
The combined excitatory effect on the direct pathway and inhibitory effect on the indirect pathway ensures an overall **facilitation of motor activity** in the cerebral cortex.

### Comparison of Dopamine Receptors in the Striatum

| Feature | Direct Pathway | Indirect Pathway |
| :--- | :--- | :--- |
| **Receptor Type** | D1 receptors | D2 receptors |
| **Dopamine Effect** | Excitatory | Inhibitory |
| **Striatal Projection Target** | Globus pallidus internus (GPi) | Globus pallidus externus (GPe) |
| **Ultimate Motor Consequence** | Facilitates movement | Dopamine inhibits this pathway, *preventing* the suppression of movement |

> [!warning] Diagram Alert
> Flowchart demonstrating the nigrostriatal pathway connecting the substantia nigra pars compacta to the striatum, highlighting dopamine's dual action on D1 (direct) and D2 (indirect) receptors

### Clinical Physiology: Parkinson's Disease

The nigrostriatal pathway is the primary site of pathology in **[[Parkinson's disease]]**, a severe neurodegenerative disorder.

*   **Pathophysiology:** The disease is characterized by the progressive degeneration of dopaminergic neurons in the substantia nigra pars compacta. 
*   **Circuit Imbalance:** The loss of dopamine removes the excitatory drive on the direct pathway and the inhibitory drive on the indirect pathway. This causes the basal ganglia to send excessive inhibitory signals to the thalamus and cerebral cortex, shifting the balance toward profound motor suppression.
*   **Classic Clinical Features:**
    *   **Akinesia / Bradykinesia:** Severe difficulty in initiating voluntary movements and generalized slowness.
    *   **Rigidity:** Increased resistance to passive movement.
    *   **Resting Tremor:** Involuntary flicking movements (typically 3 to 6 Hz) that occur even when the patient is at rest.
    *   **Postural Instability:** Impaired postural reflexes leading to poor balance and frequent falls.

**Mnemonic:**
To easily remember which dopamine receptor corresponds to which striatal pathway, remember: **"D1rect is D1, inD2rect is D2"**.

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
