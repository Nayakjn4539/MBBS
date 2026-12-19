---
status: pending
tags: []
subject: Pharmacology
topic: Antimalarial Drugs
up: 1186
---
# Treatment of Severe Complicated Falciparum Malaria

### Clinical Features of Severe/Complicated Malaria
Severe malaria is a life-threatening medical emergency primarily caused by [[Malaria|Plasmodium falciparum]] (and occasionally by Plasmodium vivax). It is characterized by the presence of one or more of the following complications:
*   Cerebral malaria (impaired consciousness, delirium, or coma)
*   Repeated generalized convulsions
*   [[Acute renal failure]] ([[Kidney function tests|Serum Creatinine]] > 3 mg/dl)
*   Severe [[jaundice]] (Serum Bilirubin > 3 mg/dl)
*   Severe anaemia (Hb < 5 g/dl)
*   Pulmonary oedema or [[acute respiratory distress syndrome]] (ARDS)
*   Hypoglycaemia (Plasma Glucose < 40 mg/dl)
*   [[Metabolic acidosis]]
*   Circulatory collapse or [[shock]] (Systolic BP < 80 mm Hg)
*   Abnormal bleeding and disseminated intravascular coagulation (DIC)
*   Haemoglobinuria (also known as Black water fever)
*   [[Hyperthermia]] (Temperature > 104°F)
*   Hyperparasitaemia (>5% parasitized RBCs in low endemic areas; >10% in hyperendemic areas)

**Mnemonic for Features of Severe Malaria:**
**C**omplicated **M**alaria **H**as **R**eally **B**ad **P**rognosis
*   **C**erebral malaria / Coma
*   **M**etabolic acidosis
*   **H**ypoglycaemia / Hyperthermia / Haemoglobinuria
*   **R**enal failure
*   **B**leeding (DIC)
*   **P**ulmonary oedema / Profound anaemia

---

### Principles of Management
Patients require immediate hospitalization, preferably in an intensive care setting. **Parenteral antimalarials** must be initiated without delay, irrespective of [[chloroquine]] sensitivity. Intravenous administration is preferred over intramuscular administration. 

#### 1. Specific Parenteral Antimalarial Therapy
**A. Intravenous Artesunate (Drug of Choice)**
*   **Status**: First-line agent globally due to faster parasite clearance, superior safety, and significant reduction in mortality compared to quinine.
*   **Dosage**: 2.4 mg/kg i.v. or i.m. given on admission (time = 0), then at 12 hours, and 24 hours, followed by once daily.
*   **Preparation**: [[Artesunate]] powder must be diluted in 5% [[Sodium bicarbonate]] (provided in the pack) before injection.

**B. Intravenous Quinine**
*   **Status**: Highly effective alternative if artesunate is unavailable, though limited by a narrow therapeutic index and higher toxicity.
*   **Loading Dose**: 20 mg/kg of quinine salt on admission via i.v. infusion in 5% dextrose or dextrose saline over 4 hours. 
*   **Maintenance Dose**: 10 mg/kg 8-hourly. The infusion rate **MUST NOT** exceed 5 mg/kg per hour.
*   *Contraindication*: **NEVER GIVE BOLUS INJECTION OF QUININE** (can cause fatal [[Postural Hypotension|hypotension]], cardiovascular collapse, and [[cardiac arrhythmias]]).
*   *Note*: If parenteral therapy extends beyond 48 hours, the dose should be reduced to 7 mg/kg 8-hourly.

**C. Intramuscular Artemether**
*   **Dosage**: 3.2 mg/kg i.m. given on admission, followed by 1.6 mg/kg per day.

**D. Intramuscular Arteether (alpha-beta)**
*   **Dosage**: 150 mg daily i.m. for 3 days.
*   *Note*: Recommended for **adults only**. Not approved for children.

**Mnemonic for Parenteral Antimalarials:**
**A**lways **A**dminister **Q**uick **A**ntimalarials
*   **A**rtesunate (IV/IM - 1st choice)
*   **A**rtemether (IM)
*   **Q**uinine (IV infusion)
*   **A**rteether (IM - adults only)

---

#### 2. Step-Down Oral Therapy (Follow-up)
Once the patient regains consciousness and can tolerate oral fluids, parenteral therapy must be switched to a full course of oral antimalarials to achieve complete eradication and prevent recrudescence.

*   **Following Parenteral Artemisinin Derivatives**:
    *   Administer a full 3-day course of an oral Artemisinin-based Combination Therapy (ACT).
    *   *Caution*: Avoid [[mefloquine]]-containing ACTs in patients recovering from cerebral malaria due to the high risk of neuropsychiatric complications and convulsions.
*   **Following Parenteral Quinine**:
    *   Administer oral [[quinine]] (10 mg/kg TDS) to complete a total of 7 days of quinine therapy.
    *   **PLUS** [[doxycycline]] (3 mg/kg/day for 7 days).
    *   *Alternative*: Use [[clindamycin]] (10 mg/kg 12-hourly for 7 days) in place of doxycycline for pregnant women and children under 8 years of age.

---

### Treatment in Special Populations
**Pregnancy**
Foetal and maternal complications are exceptionally high in severe malaria.
*   **First Trimester**: Parenteral quinine is the absolute drug of choice. If unavailable, life-saving artemisinin derivatives may be administered.
*   **Second and Third Trimesters**: Parenteral artemisinin derivatives (e.g., artesunate) are the preferred agents.
*   *Precaution*: Quinine stimulates insulin release and frequently induces severe hypoglycaemia in pregnant women. Strict blood glucose monitoring is mandatory.

---

### Supportive and Symptomatic Care
*   **Fever/Hyperpyrexia**: Tepid sponging and antipyretics (e.g., [[paracetamol]]).
*   **Convulsions**: Intravenous [[Anticonvulsants#Diazepam|diazepam]] or [[Barbiturates and Benzodiazepines|midazolam]].
*   **Hypoglycaemia**: Prompt administration of 10% or 25% intravenous dextrose.
*   **Severe Anaemia**: [[Cross Matching and Principles of Blood Transfusion|Blood transfusion]] or packed red blood cells.
*   **Metabolic Acidosis**: Sodium bicarbonate infusion.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step management algorithm for severe falciparum malaria, highlighting the initial parenteral loading doses, intensive supportive care monitoring, and the transition criteria for oral step-down therapy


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
