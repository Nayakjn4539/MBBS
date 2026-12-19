---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 425
---

# Ventilator Associated Pneumonia

### Definition
Ventilator Associated Pneumonia (VAP) is a severe type of nosocomial infection (hospital-acquired pneumonia) that develops in a patient who has been on mechanical ventilation via an endotracheal tube or [[tracheostomy]] for more than 48 hours. It is one of the key parameters monitored under Hospital Acquired Infection (HAI) surveillance by the [[Hospital Infection Control Committee]] (HICC).

### Etiological Agents
The pathogens responsible for VAP are typically multidrug-resistant organisms (MDROs) that thrive in the hospital environment and colonize respiratory therapy equipment.

| Category | Common Pathogens |
| :--- | :--- |
| **Gram-Negative Bacilli (Most Common)** | * [[Pseudomonas aeruginosa]] (most frequent; notorious for biofilm formation)<br>* [[Gram Negative Bacilli infections#Acinetobacter baumannii\|Acinetobacter baumannii]]<br>* Klebsiella pneumoniae<br>* [[Escherichia coli]]<br>* Burkholderia cepacia |
| **Gram-Positive Cocci** | * [[Staphylococcus aureus]] (especially Methicillin-resistant Staphylococcus aureus or MRSA)<br>* Streptococcus pneumoniae |
| **Fungi** | * [[Candida albicans]] (often a colonizer, but can cause opportunistic infection) |

### Pathogenesis and Risk Factors
The primary mechanism of VAP involves the endotracheal tube, which bypasses the natural anatomical host defenses of the upper airway. 

*   **Microaspiration**: Secretions from the [[oropharynx]] or gastric contents pool above the endotracheal tube cuff and slowly microaspirate into the lower respiratory tract.
*   **Biofilm Formation**: Organisms like *Pseudomonas aeruginosa* and *Acinetobacter baumannii* secrete an extracellular matrix, forming a biofilm on the interior surface of the endotracheal tube. This protects them from antibiotics and immune cells.
*   **Host Risk Factors**: 
    *   Advanced age
    *   Underlying chronic lung disease (e.g., COPD)
    *   Semiconscious state or impaired gag reflex
    *   Recent chest surgeries
    *   Prolonged duration of mechanical ventilation

> [!warning] Diagram Alert
> Pathogenesis of VAP showing an intubated patient with biofilm formation on the endotracheal tube and microaspiration of pooled secretions into the lungs

### Ventilator-Associated Events (VAE) Surveillance Criteria
The CDC and HICC use objective criteria to monitor and track worsening respiratory status in ventilated patients, progressing in a tiered approach:

1.  **Ventilator-Associated Condition (VAC)**: Characterized by **worsening oxygenation** (requiring an increase in daily minimum PEEP or FiO2 for at least 2 calendar days) after a period of stability.
2.  **Infection-related Ventilator-Associated Complication (IVAC)**: Meets the VAC criteria **plus** clinical signs of infection (abnormal temperature, abnormal leukocyte count, and the initiation of a new antimicrobial agent).
3.  **Possible Ventilator-Associated Pneumonia (PVAP)**: Meets IVAC criteria **plus** a **positive culture** from respiratory secretions (e.g., purulent sputum) demonstrating a pathogenic organism.

### Clinical Features & Diagnosis
The diagnosis of VAP requires a combination of clinical, radiological, and microbiological findings.

*   **Clinical Signs**: New onset of fever, purulent endotracheal secretions, tachypnea, and worsening oxygenation (hypoxemia).
*   **Radiology**: Chest X-ray showing new, persistent, or progressive pulmonary infiltrates or lung consolidation.
*   **Microbiology**:
    *   **Sample Collection**: Endotracheal aspirate or bronchoalveolar lavage (BAL).
    *   **Microscopy**: Gram stain showing abundant polymorphonuclear leukocytes and predominant bacteria. 
    *   **Culture**: Quantitative cultures are preferred to differentiate true infection from mere colonization.
    *   **Antibiotic Susceptibility Testing**: Crucial due to the high rate of [[Enterococcal infections#Antimicrobial Resistance|antimicrobial resistance]] (e.g., ESBL, Carbapenemase producers).

### Prevention: The VAP Bundle
Preventing VAP relies heavily on standard precautions and the implementation of a bundled care approach. 

**Mnemonic for VAP Prevention:** **ELEVATE**
*   **E** - **Elevation** of the head of the bed (30 to 45 degrees) to prevent microaspiration.
*   **L** - **Light sedation** (performing daily "sedation vacations").
*   **E** - **Extubation readiness** assessed daily.
*   **V** - **Venous thromboembolism prophylaxis** (DVT prophylaxis).
*   **A** - **Acid suppression** ([[Peptic ulcer disease]] prophylaxis, though balancing is needed to prevent altering gastric flora).
*   **T** - **Thorough oral care** using Chlorhexidine washes to reduce oropharyngeal colonization.
*   **E** - **Endotracheal tubes** with subglottic secretion drainage ports.

Additionally, strict adherence to **[[Hand hygiene]]** (the 5 moments of hand hygiene) and proper sterilization/disinfection of respiratory therapy equipment (e.g., using Glutaraldehyde or Ethylene oxide) are mandatory.

### Treatment
Treatment must be aggressive and prompt, utilizing empiric broad-spectrum antibiotics, followed by targeted therapy based on culture reports.

*   **Empiric Therapy**: Must cover Pseudomonas and [[Staphylococcal infections|MRSA]]. Commonly includes an antipseudomonal beta-lactam (e.g., Piperacillin-tazobactam, Ceftazidime, or [[Meropenem]]) plus [[Vancomycin]] or [[Linezolid]].
*   **De-escalation**: Once culture and antimicrobial susceptibility testing results are available, antibiotics should be de-escalated to narrow-spectrum agents to adhere to Antimicrobial stewardship guidelines.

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
