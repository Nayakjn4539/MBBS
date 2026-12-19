---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 41
---

# Trilene

# Trichloroethylene (Trilene)

## Overview and Classification
Trichloroethylene, commonly known by its trade name *Trilene*, is a halogenated inhalational anesthetic. It is classified among the older generation of anesthetic agents. While modern anesthesia practice has largely replaced it with newer, nonflammable fluorinated hydrocarbons, a thorough understanding of its pharmacological profile and toxic interactions remains highly relevant for board examinations and historical context. 

## Clinical Properties
* **Analgesic Efficacy:** Trilene is recognized as the most potent analgesic among all inhalational anesthetic agents. 
* **Potency:** It exhibits the least Minimum Alveolar Concentration (MAC), reflecting its extremely high anesthetic potency.
* **Historical Application:** Because of its unmatched and profound analgesic properties, Trilene was extensively popular in the past for providing labor analgesia.

## Toxic Chemical Reactions and Contraindications
The most critical and frequently examined concept regarding Trilene is its severe chemical incompatibility with carbon dioxide absorbents. 

* **Reaction with Sodalime:** Trilene undergoes a dangerous and lethal chemical degradation when it comes into contact with sodalime.
* **Closed Circuit Contraindication:** Because sodalime is the primary CO2 absorbent used in closed anesthesia circuits, Trilene must *never* be administered using a closed breathing circuit system. 

## Toxic Byproducts of Sodalime Degradation
When Trilene reacts with sodalime, it produces two distinct, highly dangerous toxic byproducts that lead to devastating clinical consequences.

### 1. Dichloroacetylene (Neurotoxin)
* **Mechanism of Injury:** Dichloroacetylene is a potent neurotoxin that directly damages the cranial nerves.
* **Clinical Presentation:** Patients present with severe cranial nerve palsies following exposure in a closed circuit.
* **Nerves Involved:** The neurotoxicity most commonly and specifically targets the *Trigeminal nerve (CN V)* and the *Facial nerve (CN VII)*.

### 2. Phosgene Gas (Pulmonary Toxin)
* **Mechanism of Injury:** Phosgene is a noxious gas that causes severe alveolar and pulmonary capillary damage.
* **Clinical Presentation:** Inhalation of phosgene gas leads to the rapid development of Acute Respiratory Distress Syndrome (ARDS).

## Summary of Trilene Toxicity

| Toxic Byproduct | Target Organ System | Clinical Complications & Explanations |
|---|---|---|
| **Dichloroacetylene** | Central Nervous System | <br> • Highly neurotoxic compound formed from sodalime degradation.<br> • Directly damages cranial nerves.<br> • Most commonly results in palsies of the Trigeminal (CN V) and Facial (CN VII) nerves. |
| **Phosgene Gas** | Respiratory System | <br> • Highly toxic inhalational gas.<br> • Triggers massive inflammatory response and alveolar damage.<br> • Clinically manifests as Acute Respiratory Distress Syndrome (ARDS). |

## Easy-to-Remember Mnemonic

To easily recall the board-relevant facts about this agent, remember the word **TRILENE**:

* **T** - **T**rigeminal and Facial nerve palsies (CN V and VII)
* **R** - **R**espiratory distress (ARDS caused by Phosgene gas)
* **I** - **I**ncompatible with sodalime (strictly contraindicated in closed circuits)
* **L** - **L**abor analgesia (was highly popular for this indication historically)
* **E** - **E**xtreme analgesia (the most potent analgesic among inhalational agents)
* **N** - **N**eurotoxic (due to Dichloroacetylene formation)
* **E** - **E**xhibits the least MAC (highest potency)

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
