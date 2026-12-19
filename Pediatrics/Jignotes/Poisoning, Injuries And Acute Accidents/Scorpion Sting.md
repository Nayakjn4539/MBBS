---
status: pending
tags: []
subject: Pediatrics
topic: Poisoning, Injuries And Acute Accidents
up: 557
---

# Scorpion Sting

### Scorpion Sting Envenomation

Scorpion envenomation is a common medical emergency in tropical and subtropical regions. In India, cardiac manifestations dominate the clinical picture, whereas neurologic symptoms are more frequently observed in South Africa and the USA. 

#### Epidemiology and Etiology
*   **Common Species in India**:
    *   Mesobuthus tamulus (Red scorpion) – highly poisonous, responsible for the majority of severe cases.
    *   Palamnaeus swammerdami (Black scorpion) – less poisonous.
*   **Incidence**: Stings are more common during summer months and predominantly occur at night. Scorpions typically sting when accidentally trodden upon or handled roughly.
*   **Mortality**: The case fatality rate has drastically reduced from 25–30% to <1% with the advent of [[prazosin]] therapy.

#### Clinical Features
Symptoms typically evolve over 30 minutes to 6 hours and usually subside within 1 to 2 days. The presentation is distinctly divided into local and systemic manifestations.

**1. Local Features**
*   Severe pain at the sting site.
*   Paresthesias along the affected limb.
*   Local [[edema]] and sweating.

**2. Systemic Manifestations (Biphasic Response)**
*   **Phase 1: Cholinergic storm**: 
    *   Occurs early in the course of envenomation.
    *   **Features**: [[Fever]], shivering, profuse sweating, salivation, vomiting, [[priapism]], [[bradycardia]], and [[Postural Hypotension|hypotension]].
    *   *Mnemonic for Cholinergic Excess*: **DUMBBELS** ([[Acute Diarrhoeal Diseases|Diarrhea]], Urination, Miosis, Bradycardia/Bronchorrhea, Emesis, Lacrimation, Salivation).
*   **Phase 2: Adrenergic stimulation**: 
    *   Starts at approximately 4 hours and lasts up to 48 hours.
    *   **Features**: [[Tachycardia]], [[Systemic hypertension|hypertension]], myocardial dysfunction, [[cardiac arrhythmias]], [[Hemodynamic Pulmonary Edema\|pulmonary edema]], and ultimately [[cardiogenic shock]] or hypotension.

**3. Severe Complications**
*   Encephalopathy
*   [[Seizures|Convulsions]]
*   [[Aphasia]] and [[hemiplegia]]
*   Cerebral hemorrhage
*   Disseminated intravascular coagulation (DIC)
*   Respiratory failure

#### Grading and Clinical Management

> [!warning] Diagram Alert
> Algorithm showing grading and management protocol for scorpion envenomation from Grade I to Grade IV based on vital parameters and systemic signs

| Grade | Clinical Presentation | Management |
| :--- | :--- | :--- |
| **Grade I** | Isolated local pain, local edema, and sweating at the sting site; **no systemic symptoms**. | **Mild pain:** Ice packs.<br>**Severe pain:** Lignocaine ring block with or without oral [[Anticonvulsants#Diazepam\|diazepam]] and oral [[paracetamol]]. |
| **Grade II** | **Parasympathetic features:** Vomiting, profuse sweating, salivation, bradycardia, hypotension, priapism.<br>**Sympathetic features:** Cold extremities, hypertension, tachycardia. | Encourage oral fluids. Intravenous fluids if oral intake is poor. Monitor symptom progression.<br>**Drug of Choice:** Prazosin (30 µg/kg/dose); repeat when necessary.<br>Administer [[atropine]] if symptomatic bradycardia is present. |
| **Grade III** | Cold extremities, tachycardia, hypotension or hypertension, **pulmonary edema**. | [[Oxygen therapy]], CVP-guided fluid therapy, [[positive pressure ventilation]]. Monitor closely.<br>**Drugs:** Dobutamine, nitroglycerine, or sodium nitroprusside.<br>Add prazosin (30 µg/kg/dose); repeat when necessary. |
| **Grade IV** | Tachycardia, **hypotension** with or without pulmonary edema. | Oxygen therapy, CVP-guided fluid therapy, positive pressure ventilation. Monitor closely.<br>**Drugs:** Dobutamine + Prazosin (30 µg/kg/dose); repeat when necessary. |

#### Investigations
*   **Blood Biochemistry**: [[Hyperkalemia]], elevated serum amylase, elevated [[lactate dehydrogenase]] (LDH), and raised hepatic transaminases.
*   **Lipid Profile**: Low serum cholesterol and [[triglycerides]] with a rise in [[free fatty acids]].
*   **Cardiovascular Evaluation**: Chest X-ray (to detect pulmonary edema), Electrocardiography (ECG), and Echocardiography (to evaluate myocardial dysfunction).
*   **Neurological Evaluation**: Nuclear scintigraphy (for myocardial perfusion) and [[Computed Tomographyscan|CT scan]] of the brain (if neurological deficits like hemiplegia/aphasia arise).
*   **Hematology**: DIC profile, [[Etiology and management of respiratory acidosis|arterial blood gas]] (ABG) for pH.

#### Treatment Principles
Management is primarily directed towards providing symptomatic relief, neutralizing the autonomic storms, and supporting vital organs. 

*   **Specific Therapy**: Scorpion antivenom is not available or recommended for routine use in India, as the primary manifestations are cardiovascular rather than purely neurotoxic. 
*   **Pharmacotherapy**: 
    *   **Prazosin** (an alpha-1 blocker) is the first-line agent in India due to the predominant cardiovascular and adrenergic manifestations. 
    *   **Dobutamine** is utilized for inotropic support in failing hearts (Grade III/IV).
*   **Local Measures**: Clean the sting site. Apply local ice packs. Use NSAIDs or a lignocaine infiltration for severe pain to avoid myocardial stress from anxiety and pain.
*   **Sedation**: Use short-acting agents like diazepam. Long-acting sedatives should be stringently avoided.
*   **Discharge Criteria**: Patients should only be discharged when hemodynamically stable, with normal sensorium, no respiratory distress, and completely free of systemic complications.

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
