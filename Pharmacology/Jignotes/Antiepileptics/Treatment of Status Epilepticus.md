---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 431
---

# Treatment of Status Epilepticus

### [[Treatment of Epilepsies#Status Epilepticus|Status Epilepticus]]: Overview and General Management

**Status epilepticus** is a severe, life-threatening **neurological emergency** characterized by continuous, uninterrupted [[seizures]] (lasting longer than 30 minutes) or recurrent seizures without full recovery of consciousness between episodes. 
The primary goals of therapy are to rapidly terminate both the behavioral and electrical seizure activity and to prevent permanent brain damage.

#### Initial General Measures
Prompt and systematic intervention is critical:
*   **Hospitalization**: Admit the patient to the intensive care unit immediately.
*   **ABCs (Airway, Breathing, Circulation)**: Maintain a patent airway, assist ventilation if hypoventilation occurs, and monitor blood pressure.
*   **Oxygenation**: Administer oxygen.
*   **Vascular Access**: Establish a proper intravenous (IV) line.
*   **Laboratory Investigations**: Collect blood samples for estimation of [[Blood glucose homeostasis|blood glucose]], [[calcium]], [[Normal maintenance fluid and electrolyte requirements\|electrolytes]], urea, and antiepileptic drug levels.
*   **Fluid and Electrolytes**: Maintain optimal fluid and electrolyte balance.

---

### Pharmacological Treatment: Stepwise Approach

The pharmacological management of status epilepticus follows a progressive, stepwise protocol to ensure rapid seizure cessation while managing potential toxicities.

#### Pre-Hospital / Early Initial Phase
Before IV access is established or prior to hospital arrival:
*   **[[Barbiturates and Benzodiazepines|Midazolam]]**: Administered via the intramuscular (IM) or buccal route. It is as effective as IV lorazepam or IV/rectal [[Anticonvulsants#Diazepam|diazepam]] without increasing the risk of respiratory distress.
*   **Diazepam**: Can also be given via the rectal route.

#### Step 1: [[Benzodiazepines]] (First-Line Therapy)
If IV access is available, benzodiazepines are the drugs of choice.
*   **Lorazepam**: *0.1 mg/kg IV slowly*. It is often preferred over diazepam as it is equally effective but acts as a longer-acting anticonvulsant in the central nervous system.
*   **Diazepam**: *5-10 mg IV slowly* (0.2-0.3 mg/kg), which can be repeated every 10-15 minutes up to a maximum of 30 mg. *Caution:* It can cause [[thrombophlebitis]] of the injected vein, and profound [[Postural Hypotension|hypotension]] or respiratory depression can occur.

#### Step 2: [[Phenytoin]] or Fosphenytoin (Second-Line Therapy)
If seizures continue after the administration of benzodiazepines:
*   **Fosphenytoin**: *20 mg/kg IV* in normal saline or [[glucose]]. It is a water-soluble prodrug of phenytoin and is preferred because it causes significantly less venous irritation and can be infused faster (up to 150 mg of phenytoin sodium equivalents per minute).
*   **Phenytoin**: *20 mg/kg IV infusion* (rate not exceeding 50 mg/min). 
    *   *Precautions*: Must be administered in normal saline as it precipitates in glucose. Watch for hypotension and [[cardiac arrhythmias]], especially in the elderly or those with cardiac disease.

#### Step 3: Phenobarbital (Third-Line Therapy)
If seizures fail to respond to both benzodiazepines and phenytoin/fosphenytoin:
*   **[[Phenobarbitone]] (phenobarbital)**: *10-15 mg/kg IV infusion* (at a rate of 100 mg/min). Higher doses (100-200 mg, up to a total of 400-800 mg) may be given.
    *   *Precautions*: Pronounced respiratory depression is expected, so the patient may require ventilatory support.

#### Step 4: General Anesthesia (Refractory Status Epilepticus)
If seizures persist despite all the above measures, the condition is termed refractory status epilepticus, and general anaesthesia is the last resort.
*   **Agents Used**: IV **Midazolam**, **[[Propofol]]**, or **Thiopental** ([[thiopentone sodium]]).
    *   *Dosing for Propofol/Thiopentone*: 3-5 mg/kg followed by 30-100 mg/minâ€”dose adjusted to suppress seizures guided by the [[electroencephalogram]] (EEG).
*   *Precautions*: Requires strict airway maintenance, mechanical ventilation, and continuous cardiac and blood pressure monitoring to watch for hypotension and respiratory depression.

> [!warning] Diagram Alert
> Flowchart depicting the stepwise pharmacological management of status epilepticus starting from Benzodiazepines to General Anesthesia

---

### Summary of Stepwise Drug Therapy

| Step | Drug Category | Primary Agents | Dosage & Administration | Key Precautions |
| :--- | :--- | :--- | :--- | :--- |
| **Pre-Hospital** | Benzodiazepines | Midazolam | IM or buccal | May cause mild sedation |
| | | Diazepam | Rectal | |
| **Step 1** | IV Benzodiazepines | Lorazepam | 0.1 mg/kg IV slowly | Watch for respiratory depression |
| | | Diazepam | 5-10 mg IV slowly (repeat after 10 min if needed) | Risk of thrombophlebitis |
| **Step 2** | Hydantoins | Fosphenytoin | 20 mg/kg IV in normal saline/glucose | Preferred over phenytoin; less irritant |
| | | Phenytoin | 20 mg/kg IV infusion (max 50 mg/min) | Must use normal saline; monitor for cardiac arrhythmias |
| **Step 3** | [[Barbiturates]] | Phenobarbitone | 10-15 mg/kg IV infusion (100 mg/min) | Respiratory depression expected |
| **Step 4** | General anaesthetics | Propofol, Midazolam, or Thiopental | IV infusion guided by electroencephalogram | Requires airway maintenance and mechanical ventilation |

---

### Post-Seizure Management
*   Once seizures are successfully controlled, it is mandatory to initiate or adjust long-term **antiepileptic therapy** to prevent recurrence.
*   Continuous monitoring of vital signs and neurological status is essential in the post-ictal phase.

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
