---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 719
---

# Agenesis of Kidneys

*Disclaimer: The following medical notes utilize external medical knowledge, as this specific topic is absent from the provided text. You may want to independently verify this information.*

### Agenesis of Kidneys (Renal Agenesis)

#### Definition and Embryology
Renal agenesis is a congenital anomaly characterized by the complete absence of one or both kidneys. It represents a fundamental failure of development during the early embryological period. 
*   **Pathogenesis:** The condition arises due to the failure of the ureteric bud to develop or its failure to properly interact with the metanephric blastema. Without this crucial inductive interaction, nephrogenesis (the formation of the kidney) does not occur.

#### Types of Renal Agenesis

##### 1. Unilateral Renal Agenesis
*   **Prevalence:** Relatively common (approximately 1 in 1,000 births).
*   **Pathology:** One kidney is completely absent. The existing contralateral kidney typically undergoes **compensatory hypertrophy** to maintain adequate glomerular filtration rate (GFR).
*   **Clinical Features:**
    *   Generally asymptomatic and often discovered incidentally during a prenatal or postnatal ultrasound for other reasons.
    *   Patients usually have a normal life expectancy.
*   **Complications:** The single functioning kidney is at risk for hyperfiltration injury over time, which may eventually lead to [[focal segmental glomerulosclerosis]] (FSGS) and progressive [[chronic kidney disease]].
*   **Associated Anomalies:** Frequently associated with congenital abnormalities of the reproductive tract (e.g., unicornuate uterus in females or absent vas deferens in males) due to the close embryological relationship between the urinary and genital tracts.

##### 2. Bilateral Renal Agenesis
*   **Prevalence:** Rare (approximately 1 in 4,000 births) and more common in male fetuses.
*   **Pathology:** Both kidneys are absent. Because fetal urine is the primary contributor to amniotic fluid in the second and third trimesters, this leads to anhidramnios or severe [[oligohydramnios]] (markedly decreased [[amniotic fluid]]).
*   **Clinical Features & Sequelae:** The lack of amniotic fluid results in severe fetal compression and a lack of lung development. This predictable cascade of clinical and morphological events is classically termed [[Agenesis of Kidneys#Potter Sequence|Potter Sequence]] (or Potter Syndrome).

> [!warning] Diagram Alert
> Flowchart depicting the cascade of events in Potter Sequence, starting from bilateral renal agenesis leading to oligohydramnios, and resulting in fetal compression and pulmonary hypoplasia

#### Potter Sequence
The characteristic physical manifestations of severe oligohydramnios can be easily remembered for exams using a simple mnemonic.

**Mnemonic for Potter Sequence: POTTER**
*   **P** - Pulmonary hypoplasia (The most common cause of death; amniotic fluid is physically required for normal lung expansion and development)
*   **O** - Oligohydramnios (The initiating factor)
*   **T** - Twisted face (Potter facies: characterized by a flat nose, low-set ears, prominent epicanthic folds, and [[micrognathia]])
*   **T** - Twisted skin (Excess, wrinkly skin due to lack of underlying fluid)
*   **E** - Extremity deformities (e.g., clubfeet or limb contractures due to mechanical fetal compression in utero)
*   **R** - Renal agenesis (The underlying developmental cause)

#### Comparative Summary

| Feature | Unilateral Renal Agenesis | Bilateral Renal Agenesis |
| :--- | :--- | :--- |
| **Incidence** | More common (1:1,000) | Rare (1:4,000) |
| **Amniotic Fluid Volume** | Normal | Oligohydramnios |
| **Contralateral Kidney** | Exhibits compensatory hypertrophy | Absent |
| **Life Expectancy** | Normal (requires long-term monitoring) | Incompatible with life |
| **Major Complications** | Focal segmental glomerulosclerosis, [[Systemic hypertension\|hypertension]] | Pulmonary hypoplasia, Potter Sequence |
| **Genitourinary Anomalies**| Frequently present | Variable |

#### Diagnosis and Management
*   **Prenatal Diagnosis:** Typically identified via routine prenatal [[ultrasonography]] demonstrating absent renal fossae, absent bladder filling, and oligohydramnios (in bilateral cases).
*   **Management:**
    *   **Unilateral:** Managed conservatively; requires serial monitoring of [[blood pressure]], [[proteinuria]], and [[Renal Function Tests|renal function]] to detect early signs of hyperfiltration injury.
    *   **Bilateral:** Uniformly fatal shortly after birth primarily due to severe respiratory failure secondary to pulmonary hypoplasia. Care focuses on palliative measures, though experimental interventions (e.g., serial amnioinfusions) are occasionally discussed in highly specialized tertiary centers.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
