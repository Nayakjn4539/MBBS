---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 355
---

# Directly Acting Muscle Relaxants

Directly Acting Muscle Relaxants are a unique class of Skeletal Muscle Relaxants that reduce muscle tone by acting directly on the contractile mechanism of the [[Physiological Anatomy of Skeletal Muscle|Skeletal Muscle]] fibers, rather than affecting the [[Central Nervous System]] or the Neuromuscular Junction. 

These drugs are particularly useful in specific life-threatening emergencies and chronic spasticity conditions. The two primary drugs in this category are Dantrolene and [[Quinine]].

## 1. Dantrolene
Dantrolene is the prototype drug in this class and is critically important in emergency medicine and neurology. 

### Mechanism of Action
*   **Target:** Binds to and inhibits the Ryanodine Receptor (RyR1) located on the Sarcoplasmic Reticulum of the Skeletal Muscle.
*   **Action:** It blocks the release of intracellular [[Calcium]] ($Ca^{2+}$) from the Sarcoplasmic Reticulum into the [[Cytoplasm]].
*   **Result:** By preventing calcium release, it uncouples the excitation-contraction process, directly preventing the muscle fiber from contracting. 
*   *Note:* It has minimal effect on cardiac and smooth muscle because they primarily utilize a different ryanodine receptor subtype (RyR2).

> [!warning] Diagram Alert
> Mechanism of action of Dantrolene showing blockade of the Ryanodine receptor and inhibition of calcium release from the sarcoplasmic reticulum

### Therapeutic Uses
*   **[[Malignant Hyperthermia]] (DOC):** It is the life-saving *Drug of Choice* (administered intravenously) for this rare, genetically linked condition triggered by Halogenated Anesthetics (like [[Halothane]]) and Succinylcholine.
*   **Neuroleptic Malignant Syndrome:** Used as a secondary or adjunctive treatment for severe muscle rigidity and hyperthermia caused by antipsychotic medications.
*   **Spasticity:** Orally administered for chronic spasticity associated with upper motor neuron disorders such as [[Cerebral Palsy]], [[Multiple Sclerosis]], Spinal Cord Injury, [[Hemiplegia]], and Paraplegia. 

### Adverse Effects
*   **Hepatotoxicity:** The most serious adverse effect (requires baseline and periodic [[Liver Function Tests]]).
*   **Generalized Muscle Weakness:** Can impair voluntary motor function and make the patient feel profoundly weak.
*   **CNS Effects:** Sedation, dizziness, and drowsiness.
*   **Gastrointestinal:** Severe diarrhea, nausea, and vomiting.

### Mnemonic for Dantrolene
Remember **DANTRO** to recall its key features:
*   **D** – **D**irectly acts on the muscle
*   **A** – **A**ntagonizes the Ryanodine Receptor
*   **N** – **N**euroleptic Malignant Syndrome (used for treatment)
*   **T** – **T**emperature extreme (DOC for Malignant Hyperthermia)
*   **R** – **R**educes intracellular Calcium release
*   **O** – **O**rthopedic/Neurologic Spasticity

---

## 2. Quinine
Though widely known as an antimalarial drug, Quinine also possesses direct skeletal muscle relaxant properties. 

### Mechanism of Action
*   Acts as a Sodium Channel Blocker on the Skeletal Muscle membrane.
*   Reduces the excitability of the Motor End Plate and increases the refractory period of the muscle, decreasing the response to repetitive nerve stimulation.

### Therapeutic Uses
*   **Myotonia Congenita:** A genetic disorder characterized by delayed relaxation of skeletal muscle after voluntary contraction.
*   **Nocturnal Muscle Cramps:** Used to relieve severe, disabling night-time leg cramps (though its use is controversial and often restricted due to toxicity risks like arrhythmias and Thrombocytopenia).

---

## Summary Comparison Table

| Feature | Dantrolene | Quinine |
| :--- | :--- | :--- |
| **Primary Indication** | Malignant Hyperthermia, Spasticity | Myotonia Congenita, Nocturnal cramps |
| **Mechanism of Action** | Inhibits Ryanodine Receptor (blocks $Ca^{2+}$ release) | Sodium Channel Blocker (decreases excitability) |
| **Site of Action** | Sarcoplasmic Reticulum | Motor End Plate / Muscle Membrane |
| **Key Toxicity** | Hepatotoxicity, generalized muscle weakness | Cinchonism, arrhythmias, Thrombocytopenia |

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
