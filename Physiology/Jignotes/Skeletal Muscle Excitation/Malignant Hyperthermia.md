---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Excitation
up: 118
---

# Malignant Hyperthermia

### Genetics and Etiology
Malignant hyperthermia is an inherited autosomal dominant trait that causes life-threatening disturbances in [[calcium homeostasis]] within skeletal muscle. 
*   **Genetic Mutations:** It is predominantly linked to mutations in the genes coding for the ryanodine receptor (RYR) or the dihydropyridine receptor (DHPR).
*   **Prevalence:** The incidence is approximately 1 per 15,000 in children and 1 per 50,000 in adults exposed to anesthesia.

### Common Triggers
A hypermetabolic crisis in susceptible individuals is rapidly precipitated by exposure to specific pharmacological agents or, in rare cases, extreme physiological stress. 

| Category | Specific Agents |
| :--- | :--- |
| **Inhalational Anesthetics** | [[Halothane]], [[isoflurane]], [[General Anaesthetics\|ether]], chloroform. |
| **Depolarizing Muscle Relaxants** | Succinylcholine. |

### Pathophysiology
The core defect lies in the inability of the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] (SR) to regulate intracellular calcium ions properly upon exposure to triggers.

1. **Receptor Activation:** The trigger agents interact with the mutated ryanodine receptor (the SR Ca++ release channel) or the altered dihydropyridine receptor (in the T tubule).
2. **Massive Calcium Release:** This interaction causes an unregulated, massive release of [[calcium]] from the sarcoplasmic reticulum into the myoplasm.
3. **Sustained Contraction:** The sudden and sustained elevation of intracellular calcium causes the muscle fibers to contract continuously, leading to extreme skeletal muscle rigidity.
4. **Hypermetabolic State:** The continuous contraction demands vast amounts of [[adenosine triphosphate]] (ATP), leading to an excessively high metabolic rate.
5. **Systemic Consequences:** The heightened metabolism generates immense amounts of heat (resulting in [[hyperthermia]]), rapidly depletes cellular energy stores, and drives severe cellular acidosis. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiology of Malignant Hyperthermia showing trigger exposure, defective Ryanodine receptor activation, massive calcium release from the Sarcoplasmic Reticulum, resulting muscle rigidity, hypermetabolism, and subsequent hyperthermia and rhabdomyolysis

### Clinical Features & Complications
The clinical presentation is acute, severe, and rapidly fatal if not immediately recognized and treated.

*   **Primary Symptoms:** 
    *   Severe muscle rigidity.
    *   Rapidly rising, excessively high [[fever]] (hyperthermia).
    *   [[Tachycardia]] (rapid heart rate) and tachypnea (hyperventilation).
*   **Complications:** 
    *   **[[Rhabdomyolysis]]:** Rapid breakdown of damaged skeletal muscle.
    *   **[[Hyperkalemia]]:** Extremely high plasma [[potassium]] levels due to the release of intracellular potassium from the destroyed muscle cells.

### Treatment and Management
Treatment must be aggressive and immediate to prevent mortality.

| Intervention | Mechanism of Action |
| :--- | :--- |
| **Dantrolene sodium** | A targeted muscle relaxant that directly antagonizes the ryanodine receptor, inhibiting further calcium ion release from the sarcoplasmic reticulum and successfully attenuating [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]]. |
| **Supportive Care** | Immediate cessation of the triggering anesthetics and initiation of rapid body cooling techniques. |

***

**💡 Mnemonic to remember Malignant Hyperthermia:**
Remember the acronym **MASH**:
*   **M**utation in Ryanodine receptor / **M**uscle rigidity
*   **A**cidosis & ATP depletion
*   **S**uccinylcholine (trigger)
*   **H**alothane (trigger) / **H**yperthermia / **H**yperkalemia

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
