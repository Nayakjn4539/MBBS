---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 803
---

# Domperidone

### Classification
Domperidone is classified as a prokinetic agent and a centrally acting antiemetic drug. 

### Mechanism of Action
*   **Receptor Antagonism:** Domperidone acts predominantly as a D2 dopamine receptor antagonist. 
*   **Site of Action:** It blocks dopamine receptors located in the chemoreceptor trigger zone (CTZ), which triggers its potent antiemetic effects.
*   **BBB Penetration:** A defining characteristic of domperidone is that it *does not* readily cross the Blood-Brain Barrier (BBB). 
*   Because the CTZ and the regions regulating temperature and prolactin release are situated outside the BBB, domperidone exerts its effects on these specific areas without causing widespread [[central nervous system]] (CNS) blockade.
*   Unlike other agents, it does not appear to have any significant effects on lower gastrointestinal motility.

> [!warning] Diagram Alert
> Flowchart illustrating Domperidone blocking D2 receptors selectively in the CTZ (outside the BBB) while sparing the basal ganglia (inside the BBB)

### Pharmacokinetics (ADME)
*   **Absorption:** Rapidly absorbed after oral ingestion, reaching peak plasma concentrations within 30 minutes.
*   **Metabolism:** Undergoes extensive metabolism in the liver via the hepatic CYP3A4 enzyme pathway, specifically through N-dealkylation and hydroxylation.
*   **Half-Life:** Has an elimination half-life (t1/2) of approximately 7 hours.
*   **Excretion:** Its metabolites are primarily excreted in the feces (about two-thirds) and the remainder in the urine (about one-third).

### Therapeutic Uses
*   **Gastroparesis:** Used for its modest prokinetic activity to improve gastric emptying, typically prescribed at 10 mg to 20 mg three times a day.
*   **Drug-Induced Emesis in [[Parkinson's Disease]]:** It is the preferred agent to prevent and allay nausea and vomiting induced by dopamine agonists (like apomorphine) and [[Dopamine Precursor - Levodopa|levodopa]]. Because it does not cross the BBB, it relieves nausea without abolishing the therapeutic antiparkinsonian effect occurring in the [[basal ganglia]].
*   **General Nausea and Vomiting:** Employed to relieve nausea associated with various gastrointestinal dysmotility syndromes.

### Adverse Effects
Domperidone has a unique safety profile, notably lacking some of the severe side effects seen with other D2 receptor antagonists.
*   **Neurological:** Because it poorly penetrates the BBB, extrapyramidal symptoms (EPS) and neuropsychiatric side effects are extremely rare (a major clinical advantage).
*   **Endocrine:** It stimulates the [[pituitary gland]] (which is outside the BBB), elevating prolactin levels. This can lead to [[Pharmacology/Jignotes/Anterior Pituitary Hormones/Hyperprolactinemia]], presenting clinically as:
    *   Galactorrhea (inappropriate milk production).
    *   [[Gynecomastia]] (breast enlargement in males).
    *   [[Amenorrhea]] (absence of menstruation).
    *   Impotence.
*   **Cardiovascular:** There is a documented increased risk of serious [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]], including [[sudden cardiac death]]. This risk is especially prominent in older patients (>60 years) and at higher dosages (>30 mg/day).

### Contraindications & Precautions
*   **Pediatrics:** Has limited efficacy and significant safety concerns in children.
*   **Elderly & Cardiac Patients:** Must be used with extreme caution due to the risk of fatal ventricular arrhythmias. 

### Dosage and Preparations
*   **Standard Dose:** 10–40 mg given TDS (three times a day). In gastroparesis, 10 mg TDS is used, which can be increased to 20 mg TDS if needed.
*   **Formulations:** Available as 10 mg tablets (Brand names: DOMSTAL, DOMPERON) and as a 1 mg/ml oral suspension. In the U.S., it is available only through an expanded access program for investigational drugs.

### Quick Comparison: Domperidone vs. Metoclopramide

| Feature | Domperidone | [[Metoclopramide]] |
| :--- | :--- | :--- |
| **BBB Penetration** | Minimal to None | Crosses readily |
| **Extrapyramidal Symptoms (EPS)** | Rare | Common (e.g., acute dystonia) |
| **Effect on Parkinson's Disease Therapy** | Safe (does not block CNS D2 receptors) | Contraindicated (worsens Parkinsonism) |
| **Primary Safety Concern** | Ventricular arrhythmias / Sudden cardiac death | Tardive dyskinesia / Neuropsychiatric effects |

***

**Mnemonic to remember Domperidone:**
**D.O.M.P.E.R.**
*   **D**opamine D2 receptor antagonist
*   **O**utside the BBB (acts selectively on the CTZ)
*   **M**otility enhancer (Prokinetic)
*   **P**rolactin levels increase (Galactorrhea, Gynecomastia)
*   **E**xtrapyramidal symptoms are absent/rare
*   **R**hythm disturbances (Ventricular arrhythmias risk)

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
