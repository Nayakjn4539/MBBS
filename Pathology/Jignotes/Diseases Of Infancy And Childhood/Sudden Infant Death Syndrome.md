---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 347
---

# Sudden Infant Death Syndrome

### Sudden Infant Death Syndrome (SIDS)

**Definition**
Sudden Infant Death Syndrome (SIDS) is officially defined as the sudden death of an infant under 1 year of age which remains unexplained even after a thorough case investigation. This investigation must include the performance of a complete autopsy, the examination of the death scene, and a comprehensive review of the clinical history. It is a diagnosis of exclusion. Clinically, it is often referred to as crib death or cot death since the affected infants typically expire while asleep without any obvious cause. 

#### Pathogenesis: The "Triple-Risk" Model
The exact etiology of SIDS remains multifactorial. The widely accepted pathophysiological framework is the **Triple-Risk Model**, which postulates that SIDS occurs at the intersection of three overlapping factors:

1.  **A Vulnerable Infant:**
    *   Infants have a delayed development of "arousal" and cardiorespiratory control.
    *   These defects are localized to the brainstem, specifically the medulla oblongata, which regulates the body's arousal response to noxious stimuli (e.g., episodic hypercarbia, [[hypoxia]], and thermal stress).
    *   Abnormalities within the serotonergic (5-HT) system of the medulla, alongside genetic polymorphisms affecting serotonergic signaling and autonomic innervation, are heavily implicated.
2.  **A Critical Developmental Period:**
    *   The highest risk window is the first 6 months of life. Most cases peak between 2 to 6 months of age.
3.  **An Exogenous Stressor:**
    *   External environmental factors act upon the vulnerable infant during sleep.
    *   Common stressors include sleeping in the prone position, thermal stress, and exposure to a mild respiratory tract infection. 
    *   *Pathological Mechanism:* The combination of a respiratory infection and prone sleeping can increase airway secretions and impair swallowing. This acts as a potent stimulus to the laryngeal chemoreceptors, eliciting an inhibitory cardiorespiratory reflex that proves fatal in an infant with an already impaired arousal mechanism.

> [!warning] Diagram Alert
> triple risk model of sudden infant death syndrome showing the intersection of a vulnerable infant critical developmental period and exogenous stressors

#### Risk Factors
The vulnerability to SIDS is shaped by a mixture of maternal, infant, and environmental factors:

*   **Maternal Factors:** History of smoking during pregnancy, and maternal drug abuse.
*   **Infant Factors:** Prematurity, low birth weight, and male sex. Having a prior sibling who died of SIDS increases the relative risk fivefold (though traumatic child abuse must be carefully ruled out in such scenarios).
*   **Environmental Factors:** Sleeping on the stomach (prone position) or side, and postnatal exposure to cigarette smoke.

> **Mnemonic:** Risk factors for SIDS can be remembered using **SIDS**:
> *   **S**moking (maternal or secondhand)
> *   **I**nfections (recent mild respiratory illness)
> *   **D**evelopmental delay (prematurity, low birth weight, brainstem abnormalities)
> *   **S**leeping prone (stomach sleeping)

#### Morphological and Autopsy Findings
Because SIDS is a diagnosis of exclusion, the autopsy findings are generally subtle, non-specific, and of uncertain significance. They represent agonal events or chronic physiological stress rather than a definitive cause of death.

*   **Gross Pathology:**
    *   **Petechiae:** The most common finding, present in ~80% of cases. Typically observed on the [[thymus]], visceral pleura, parietal pleura, and epicardium.
    *   **Lungs:** Usually appear congested with macroscopic vascular engorgement and sometimes [[Hemodynamic Pulmonary Edema|pulmonary edema]].
*   **Microscopic Pathology:**
    *   **Central Nervous System (CNS):** Brain examination may show astrogliosis in the brainstem and [[cerebellum]]. Morphometric studies often reveal quantitative brainstem abnormalities, such as hypoplasia of the arcuate nucleus or a quantifiable decrease in brainstem neuronal populations.
    *   **Respiratory Tract:** The [[larynx]] and [[trachea]] may show mild histological evidence of a recent, mild infection, but not severe enough to directly cause death.
    *   **Non-specific Findings of Chronic Stress:** Frequent persistence of hepatic extramedullary hematopoiesis and the presence of periadrenal brown fat, which suggest prior chronic hypoxemia and retardation of normal development.

#### Differential Diagnosis: SIDS vs. SUID
SIDS must be carefully differentiated from Sudden Unexpected Infant Death (SUID). SUID involves infant deaths that *do* have an anatomic or biochemical basis identified post-mortem. SIDS accounts for roughly half of all SUID cases. 

| Feature | Sudden Infant Death Syndrome (SIDS) | Sudden Unexpected Infant Death (SUID) |
| :--- | :--- | :--- |
| **Definition** | Unexplained infant death after thorough autopsy and scene investigation. | Unexpected infant death with a demonstrable anatomic or biochemical cause found post-mortem. |
| **Common Etiologies** | Brainstem abnormalities, arousal defect, serotonergic system impairment. | Unsuspected infections (e.g., viral myocarditis, bronchopneumonia), unsuspected congenital anomalies, or trauma. |
| **Genetic/Metabolic Causes** | Polymorphisms in autonomic innervation. | Fatty acid oxidation disorders (defects in mitochondrial fatty acid oxidative enzymes, accounting for ~5% of SUIDs). |
| **Medicolegal Consideration**| Diagnosis of exclusion. | Must thoroughly investigate to rule out traumatic child abuse or intentional suffocation. |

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
