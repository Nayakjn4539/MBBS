---
status: pending
tags: []
subject: Physiology
topic: Cerebellum
up: 1291
---

# Interposed Nucleus

### Functional Anatomy and Composition
* The interposed nucleus (or nucleus interpositus) is one of the distinct bilateral pairs of [[deep cerebellar nuclei]] buried within the cerebellar white matter.
* It is structurally formed by the combination of two smaller sub-nuclei:
    1. Nucleus globosus (Globose nucleus)
    2. Nucleus emboliformis (Emboliform nucleus)
* It is positioned anatomically medial to the [[dentate nucleus]] and lateral to the [[fastigial nucleus]].

> [!warning] Diagram Alert
> anatomical location of the deep cerebellar nuclei showing the dentate, interposed composed of emboliform and globose, and fastigial nuclei within the white matter of the cerebellum

*Mnemonic for Deep Cerebellar Nuclei (Lateral to Medial):*
**D**on't **E**at **G**reasy **F**ood
**D**entate, **E**mboliform, **G**lobose, **F**astigial
*(Note: **E**at **G**reasy = **E**mboliform + **G**lobose = Interposed nucleus)*

### Afferent Connections (Inputs)
The interposed nucleus receives dual inputs that constantly modulate its activity:
*   **Inhibitory Inputs:** It receives GABAergic projections exclusively from the Purkinje cells located in the intermediate zone (paravermal portion) of the cerebellar hemisphere, which is a functional component of the [[spinocerebellum]].
*   **Excitatory Inputs:** It receives direct excitatory collateral branches from both incoming [[mossy fibers]] and [[climbing fibers]] before these tracts reach the cerebellar cortex.

### Efferent Connections (Outputs)
Despite the strong inhibitory signals it receives from the Purkinje cells, the final output of the interposed nucleus to the rest of the nervous system is always excitatory. The major projection pathways include:
*   **To the Red Nucleus:** Sends signals to the magnocellular portion (lower part) of the contralateral red nucleus. This projection gives rise to the [[rubrospinal tract]], which works in conjunction with the corticospinal tract to innervate the lateralmost motor neurons in the anterior horns of the spinal cord.
*   **To the [[Thalamus]] and Cerebral Cortex:** Projects upward to the ventrolateral nucleus (VL) and ventroanterior nucleus (VA) of the thalamus. These thalamic relay nuclei subsequently send excitatory signals back to the [[primary motor cortex]] and premotor cortex.
*   **To the Inferior Olivary Nucleus:** Sends a regulatory feedback loop projection to the specific part of the inferior olivary nucleus from which its overlying cortical strip receives climbing fibers. 

### Physiological Functions
*   **Distal Limb Control:** It is primarily concerned with regulating the muscle contractions of the distal portions of the upper and lower limbs, notably the hands, fingers, feet, and toes.
*   **Agonist-Antagonist Coordination:** It heavily influences the complex circuitry that coordinates the reciprocal contractions of agonist muscles and antagonist muscles in the peripheral limbs to ensure smooth, precise, and timed movements.
*   **Corrective Feedback (Motor Error Correction):** As part of the spinocerebellum, it receives a copy of the "motor plan" from the cortex and proprioceptive feedback from the body. By comparing intended movements with actual performance, the interposed nucleus fires corrective output signals to the motor cortex and the rubrospinal tract to dampen movement, correct the trajectory, and prevent overshoot.

### Clinical Significance and Lesions
Because the interposed nucleus provides critical damping and corrective functions for limb movement, structural damage (due to stroke, tumor, or degenerative disease) disrupts normal subconscious motor control, leading to classic cerebellar signs:

| Clinical Feature | Pathophysiological Basis |
| :--- | :--- |
| **[[Dysmetria]]** | Loss of corrective feedback causes movements to overshoot (past-pointing) or undershoot the intended mark due to an inability to predict how far a movement should go. |
| **Ataxia** | Inability to coordinate distal limb movements smoothly, leading to clumsy and uncoordinated voluntary activity. |
| **[[Intention Tremor]]** | The conscious brain overcompensates for dysmetria in opposing directions; without the dampening effect of the interposed nucleus, action-induced tremors occur as the limb approaches its target. |
| **Hypotonia** | Loss of the constant excitatory output to the motor cortex and brainstem motor nuclei reduces baseline [[muscle tone]]. |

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
