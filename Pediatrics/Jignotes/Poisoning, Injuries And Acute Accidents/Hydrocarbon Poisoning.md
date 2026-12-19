---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 550
---

# Hydrocarbon Poisoning

Hydrocarbon poisoning is a critical medical emergency representing approximately 5% of accidental poisonings and accounting for nearly 25% of ingestion-related deaths in children under 5 years of age globally. Children frequently fall victim to this poisoning due to the inappropriate storage of these products in unlabeled containers or drinking glasses, and their often attractive colors or pleasant smells (e.g., furniture polishes).

#### Classification of Hydrocarbons
Hydrocarbons are broadly categorized into three major groups based on their chemical structure and predominant systemic effects:
*   **Aliphatic hydrocarbons**: Examples include kerosene, gasoline, and naphtha. These predominantly predispose the patient to the risk of aspiration and subsequent pulmonary symptoms.
*   **Aromatic hydrocarbons**: Examples include benzene. These have a predominant toxic effect on the [[central nervous system]].
*   **Halogenated hydrocarbons**: Examples include carbon tetrachloride. These also exert profound toxic effects on the central nervous system.

#### Pathophysiology
The primary and most life-threatening manifestation of hydrocarbon toxicity is **aspiration pneumonitis**. 

*   **Risk of Aspiration**: The propensity of a hydrocarbon compound to cause lung injury is determined by its physical properties. The risk is **inversely proportional to its viscosity** and **directly proportional to its volatility**. Compounds that possess high volatility, low viscosity, and low surface tension easily slip past the glottis and diffuse quickly from the pharynx into the lungs.
*   **Mechanism of Lung Injury**: Once aspirated, hydrocarbons cause the inactivation of type II pneumocytes, leading to surfactant deficiency, alveolar collapse, and severe lung injury. 
*   **Gastrointestinal Absorption**: Hydrocarbons are generally poorly absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. However, the concurrent ingestion of milk or alcohol promotes their absorption and should be strictly avoided. 

*Mnemonic for Aspiration Risk:* **Low Viscosity** (slips easily), **High Volatility** (spreads as vapor), **Low Surface Tension** (diffuses widely).

#### Clinical Manifestations
Symptoms typically evolve rapidly, often within the first 6 hours following ingestion, aspiration, or vomiting of the compound.

*   **[[Examination of the Newborn#Respiratory System|Respiratory System]]**: 
    *   Symptoms vary from a mild cough and [[Respiratory distress syndrome|respiratory distress]] to full-blown [[acute respiratory distress syndrome]] (ARDS) and respiratory failure.
    *   Other findings include dyspnea and tachypnea.
    *   Notably, initial physical signs in the lungs upon auscultation may be minimal.
*   **Central Nervous System (CNS)**: 
    *   Effects range from restlessness and drowsiness to [[seizures]] and [[coma]].
    *   CNS depression occurs with the ingestion of large amounts (more than 1 mL/kg body weight).
    *   These symptoms primarily occur secondary to [[hypoxia]] and [[acidosis]], though aromatic and halogenated compounds directly depress the CNS.
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]**: 
    *   Cardiac dysrhythmias may occur, particularly associated with the abuse or inhalation of aromatic hydrocarbons. 
    *   [[Tachycardia]] is a frequently noted sign.
*   **Systemic Features**: 
    *   High fever and [[leukocytosis]] are commonly observed early in the course of the poisoning.
    *   **Crucial Clinical Pearl**: The presence of fever and leukocytosis is a part of the inflammatory response to chemical pneumonitis and does *not* necessarily imply a secondary bacterial superinfection.

#### Investigations
*   **Chest radiograph**: May appear entirely normal initially. Abnormal findings typically consist of ill-defined homogeneous or patchy opacities (which may resemble miliary mottling of the lungs), [[pleural effusion]], ARDS, and the late development of pneumatoceles.
*   **Complete Blood Count**: Often reveals leukocytosis.

#### Management and Treatment
Treatment is primarily supportive. A strict observational period of at least 6 hours is mandatory for all patients with a history of hydrocarbon ingestion, regardless of their initial clinical status.

**Contraindicated Interventions:**
1.  **[[Gastric lavage]] and [[Emetics]]**: Both induction of emesis (e.g., using syrup of ipecac) and gastric lavage are strictly contraindicated because they significantly increase the risk of aspiration and subsequent hydrocarbon pneumonia. 
    *   *Exception*: Cautious evacuation of gastric contents is only recommended if the hydrocarbon product is contaminated with highly toxic co-ingestants like [[pesticides]], heavy metals, or other deadly toxins.
2.  **Corticosteroids**: There is no clinical evidence to support the use of steroids in the treatment of lipid aspiration pneumonitis.
3.  **Prophylactic antibiotics**: Antibiotics should be strictly reserved for patients who develop a proven secondary bacterial infection and must not be given prophylactically.

**Supportive Care and Decontamination:**
*   Remove all contaminated clothing and wash the skin thoroughly with soap and water to prevent systemic absorption and chemical burns.
*   Administer [[oxygen therapy]] and intravenous fluids as required.
*   Use beta-agonists for the management of bronchospasm/wheezing.
*   Monitor respiratory and neurologic status continuously.
*   Uncomplicated cases generally recover within 3 to 8 days, though recovery may be prolonged if secondary pneumonia supervenes.

> [!warning] Diagram Alert
> flowchart showing the stepwise approach to a child with hydrocarbon ingestion based on symptoms and chest x-ray findings

##### Clinical Approach Algorithm
| Clinical Presentation | Action/Intervention | Disposition / Follow-up |
| :--- | :--- | :--- |
| **Asymptomatic Patient** | Remove clothes, wash skin. Obtain chest X-ray. Do *not* induce emesis or perform lavage. | If CXR is normal: Observe for 6 hours. Discharge if child remains asymptomatic. |
| **Asymptomatic Patient** | Same initial steps as above. | If CXR is abnormal: Admit and observe. Discharge once asymptomatic and follow-up is ensured. |
| **Symptomatic Patient** *(Wheezing, altered sensorium, tachypnea)* | Admit to hospital. Provide oxygen therapy, IV fluids, and beta-agonists. Monitor closely. | Treat symptomatically. Do not give steroids or prophylactic antibiotics. |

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
