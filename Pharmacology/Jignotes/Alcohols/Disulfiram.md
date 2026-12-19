---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 555
---

# Disulfiram

### Mechanism of Action
Disulfiram acts as a deterrent to alcohol consumption by interfering with the normal metabolic pathway of [[Alcohol - Acute and Chronic|ethanol]]. 
*   **Normal Ethanol Metabolism:** Ethanol is converted to acetaldehyde by alcohol dehydrogenase. Acetaldehyde is then oxidized to non-toxic acetic acid (acetate) by the enzyme aldehyde dehydrogenase.
*   **Disulfiram Action:** It irreversibly inhibits aldehyde dehydrogenase (ALDH). This blockage prevents the oxidation of acetaldehyde, leading to its rapid accumulation in the blood if alcohol is ingested.
*   **Enzyme Recovery:** Because the inhibition is irreversible, the synthesis of fresh enzyme is required to restore normal metabolic activity. Consequently, sensitization to alcohol develops within 2-3 hours of the first dose, peaks at around 12 hours, and can last for 7-14 days even after stopping the medication.

> [!warning] Diagram Alert
> Flowchart of ethanol metabolism highlighting the specific site of inhibition by disulfiram at the aldehyde dehydrogenase step

### Disulfiram-Ethanol Reaction (Acetaldehyde Syndrome)
The accumulation of acetaldehyde induces a conditioned avoidance response because the patient experiences severe discomfort within 5 to 10 minutes of consuming alcohol. The severity of the reaction correlates with the blood ethanol concentration (BEC).

*   **Mild Reaction (BEC 5–10 mg%):**
    *   The face feels hot and appears flushed/scarlet.
    *   Intense throbbing in the head and neck.
    *   Pulsating headache.
    *   [[Tachycardia]] and hyperventilation.
    *   Nausea.
*   **Moderate to Severe Reaction (BEC around 50 mg%):**
    *   Respiratory difficulties and [[Common Respiratory symptoms#Dyspnea|dyspnea]].
    *   Profuse [[Sweating Mechanism|sweating]] and [[thirst]].
    *   Chest pain.
    *   [[Vertigo]], blurred vision, and mental confusion.
    *   [[Vomiting]].
*   **Critical Reaction (BEC 125–150 mg%):**
    *   The facial flush is replaced by pallor.
    *   Severe [[Postural Hypotension|hypotension]] dropping to levels seen in [[shock]].
    *   Orthostatic syncope.
    *   [[Seizures|Convulsions]] and circulatory collapse.
    *   Loss of consciousness.

*Note: The reaction typically lasts for 1 to 4 hours, depending on the quantity of alcohol consumed.*

### Clinical Indications and Dosing
Disulfiram is an FDA-approved medication used as an adjunct in the management of alcohol dependence (aversion therapy).
*   **Patient Selection:** It is indicated only for highly motivated patients who sincerely desire to maintain abstinence. 
*   **Dosing Regimen:** Treatment is typically initiated in an inpatient setting or under strict supervision. 
    *   **Initial Dose:** 500 mg/day for the first week.
    *   **Maintenance Dose:** 250 mg/day (typical range 125–500 mg/day).

### Contraindications and Precautions
*   **Recent Alcohol Intake:** Disulfiram must never be administered to a patient who has consumed alcohol within the past 12 hours.
*   **Physical Dependence:** It should not be given to patients who are currently physically dependent on alcohol or actively drinking.
*   **Patient Education:** Patients must be thoroughly educated about the hidden sources of alcohol (e.g., sauces, vinegars, cough syrups, aftershave lotions) and the severe consequences of drinking.

### Drug Interactions
Disulfiram and its metabolites inhibit many enzymes that contain sulfhydryl groups, including hepatic [[cytochrome P450]] (CYP) enzymes. This can lead to increased toxicity or prolonged effects of co-administered drugs.

**Drugs whose metabolism is inhibited by Disulfiram:**
*   [[Phenytoin]]
*   Chlordiazepoxide
*   [[Barbiturates]]
*   Warfarin

#### Drugs Causing a Disulfiram-like Reaction
Certain medications independently inhibit aldehyde dehydrogenase and can precipitate a similar unpleasant reaction if alcohol is consumed concurrently. 
| Drug Class | Specific Examples Causing Disulfiram-like Reaction |
| :--- | :--- |
| **Antimicrobials** | [[Metronidazole]], Cefamandole |
| **Antifungals** | Griseofulvin |
| **Oral Hypoglycemics** | Chlorpropamide |
| **Antineoplastics** | [[Procarbazine]] |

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
