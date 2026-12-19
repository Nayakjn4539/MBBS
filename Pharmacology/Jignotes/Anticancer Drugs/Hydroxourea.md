---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1292
---

# Hydroxourea

### Mechanism of Action
Hydroxyurea (also referred to as hydroxycarbamide) is a synthetic antineoplastic agent that exerts its effects through multiple distinct mechanisms depending on the disease state being treated.

**1. Anticancer Mechanism**
*   **Enzyme Inhibition:** It primarily targets and inhibits ribonucleotide reductase, the enzyme responsible for the reductive conversion of ribonucleotides into deoxyribonucleotides. This conversion is a crucial, rate-limiting step in the biosynthesis of [[DNA]].
*   **Molecular Target:** The drug binds to non-heme iron atoms, which are essential for activating a tyrosyl radical located in the catalytic subunit of ribonucleotide reductase.
*   **Cell-Cycle Specificity:** It is highly specific for the [[Cell Cycle|S phase]] of the cell cycle, during which the concentrations of ribonucleotide reductase are at their peak. 
*   **Cell Cycle Arrest:** Hydroxyurea halts the cell cycle at or near the G1-S interface utilizing both p53-dependent and p53-independent mechanisms. 

**2. Sickle Cell Disease Mechanism**
*   **Hemoglobin Modulation:** In [[sickle cell disease]], the drug strongly induces the production of [[Types of Hemoglobin|fetal hemoglobin]] and proportionately reduces the levels of hemoglobin S. 
*   **Nitric Oxide Release:** The metabolism of hydroxyurea yields [[nitric oxide]], which imparts a localized vasodilatory and anti-inflammatory effect that contributes heavily to its beneficial effects in reducing painful crises.

**3. Pharmacological Synergy**
*   **Radiation Sensitizer:** Because cancer cells are highly sensitive to irradiation at the G1-S boundary, the drug's ability to arrest cells at this specific interface makes it an excellent radiation sensitizer.
*   **Potentiation of DNA-Damaging Agents:** By heavily depleting the intracellular pool of deoxynucleotides, hydroxyurea potentiates the destructive antiproliferative effects of other agents like [[cisplatin]], [[alkylating agents]], and topoisomerase II inhibitors.
*   **Antimetabolite Synergy:** It facilitates the successful incorporation of various [[antimetabolites]] (such as [[cytarabine]], [[gemcitabine]], and [[fludarabine]]) directly into the DNA strand.

> [!warning] Diagram Alert
> flowchart showing hydroxyurea blocking ribonucleotide reductase leading to s phase arrest and induction of fetal hemoglobin

### Pharmacokinetics (ADME)

| Parameter | Characteristic Details |
| :--- | :--- |
| **Absorption** | Exhibits excellent oral bioavailability ranging from 80% to 100%. Plasma concentrations after oral and intravenous dosing are comparable. |
| **Distribution** | Distributes widely across body tissues; it readily crosses the [[Blood-Brain Barrier\|blood-brain barrier]] and appears in significant quantities in human [[Breast milk is ideal & only food for infants till 6 months of age\|breast milk]]. |
| **Metabolism** | Disappears from the plasma with an elimination half-life of 3.5 to 4.5 hours. |
| **Excretion** | Predominantly cleared by the kidneys, with 40% to 80% recovered unchanged in the urine within 12 hours of administration. |

*Note: Initial dosage adjustments are required for patients suffering from renal dysfunction due to its heavy reliance on renal clearance.*

### Clinical Indications and Therapeutic Uses

Hydroxyurea is utilized across a range of hematological, neoplastic, and dermatological conditions:

*   **[[Chronic Myeloid Leukemia]] (CML):** Used traditionally to control high cell counts.
*   **[[Polycythemia Vera]]:** Used to reduce red blood cell mass in this myeloproliferative disorder.
*   **Essential Thrombocythemia:** Effective at controlling high platelet counts.
*   **Sickle Cell Disease:** Administered to reduce the frequency of painful crises and acute chest syndrome.
*   **[[Psoriasis]]:** Utilized occasionally for severe, recalcitrant cases.
*   **Solid Tumors:** Employed as an adjuvant therapy or radiation sensitizer in solid cancers.

#### Dosing Regimens
| Condition | Dosing Strategy |
| :--- | :--- |
| **Cancer Treatment** | Can be given as intermittent therapy (a single oral dose of ~80 mg/kg every third day) or continuous therapy (20-30 mg/kg as a single daily dose). |
| **Essential Thrombocythemia & Sickle Cell Disease** | Given at a daily dose of 15 mg/kg, with dosage titrated up or down according to blood counts. A neutrophil count of at least 2500 cells/mL should be strictly maintained. Clinical effectiveness typically takes 6 weeks to determine. |

### Adverse Effects and Toxicity
The overall toxicity profile of hydroxyurea is relatively modest compared to other classical cytotoxic agents, but requires strict hematological monitoring.
*   **Myelosuppression:** This is the primary, dose-limiting adverse effect. It causes a profound reduction in white blood cells (especially neutrophils). Fortunately, the neutrophil count usually responds and recovers within 1 to 2 weeks after drug discontinuation.
*   **Gastrointestinal Disturbances:** Nausea, anorexia, and vomiting can occur. 
*   **Dermatological Reactions:** Cutaneous reactions such as distinct skin pigmentation, maculopapular rashes, and ulcerations have been reported.

### Mnemonic for Clinical Uses of Hydroxyurea

Remember the acronym **SPECS** to recall the primary indications for Hydroxyurea:
*   **S**ickle cell disease
*   **P**olycythemia vera / **P**soriasis
*   **E**ssential thrombocythemia
*   **C**hronic myeloid leukemia (CML)
*   **S**ensitizer for radiation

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
