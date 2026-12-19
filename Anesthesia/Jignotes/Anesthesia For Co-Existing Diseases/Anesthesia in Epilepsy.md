---
status: pending
tags: []
subject: Anesthesia
topic: Anesthesia For Co-Existing Diseases
up: 190
---

# Anesthesia in Epilepsy

## Preoperative Assessment and Optimization

### 1. History and Clinical Evaluation
The primary goal of the preoperative evaluation is to determine the etiology, frequency, and type of seizures, as well as the efficacy of current antiepileptic drug (AED) therapy. 
*   **Identify Triggers:** Seizures can be precipitated by perioperative factors such as hypoxia, hypercarbia, and metabolic acidosis.
*   **Review Co-morbidities:** Seizures in adults are most commonly due to structural brain lesions (e.g., head trauma, tumors, stroke) or metabolic abnormalities (e.g., uremia, hepatic failure, hypoglycemia). 
*   **Assess for Raised Intracranial Pressure (ICP):** Important if the seizures are secondary to a space-occupying lesion.

### 2. Antiepileptic Drugs (AEDs) Management
*   **Continue AEDs:** All antiepileptic medications must be continued throughout the perioperative period, including the morning of surgery, to maintain therapeutic blood levels. 
*   **Enzyme Induction:** Many classic AEDs (phenytoin, carbamazepine, phenobarbital) are potent hepatic microsomal enzyme inducers. This increases the metabolism of anesthetic drugs, leading to **increased dose requirements and frequency** for intravenous anesthetics and non-depolarizing muscle relaxants (NDMRs).
*   **Hepatotoxicity Risk:** Enzyme induction can also increase the risk of hepatotoxicity from halogenated volatile agents like halothane.

### 3. Required Investigations
Because AEDs have significant systemic side effects, specific baseline investigations are mandatory:
*   **Complete Blood Count (CBC):** Required to rule out AED-induced bone marrow suppression, leukopenia, and macrocytic anemia.
*   **Liver Function Tests (LFTs):** Essential to obtain a baseline, as many anticonvulsants are hepatotoxic and affect hepatic enzyme activity.
*   **Serum Electrolytes:** To rule out baseline electrolyte abnormalities caused by AED therapy.

---

## Intraoperative Management

The primary intraoperative goal is to avoid epileptogenic drugs, maintain adequate cerebral oxygenation, and prevent physiological triggers (hypoxia, hypercarbia).

### Choice of Anesthetic Agents

**Agents of Choice (Anticonvulsants)**
*   **Thiopentone Sodium:** The gold standard induction agent for epileptics. It decreases the cerebral metabolic rate and possesses strong anticonvulsant properties.
*   **Propofol:** Decreases cerebral blood flow and intracranial pressure, and acts as a potent anticonvulsant. It is safe for neurosurgery and effectively blunts airway reflexes.
*   **Benzodiazepines:** Midazolam, Diazepam, and Lorazepam are potent anticonvulsants that elevate the seizure threshold by enhancing GABAergic inhibition.

**Agents to AVOID (Proconvulsants)**
*Easy Mnemonic to remember epileptogenic drugs to avoid:* **M A K E**
*   **M - Methohexital & Meperidine:** Methohexital is highly proconvulsant (used for ECT). Meperidine (Pethidine) breaks down into *normeperidine*, a toxic metabolite that causes CNS excitation and seizures, especially in renal failure.
*   **A - Atracurium & Cisatracurium:** These muscle relaxants undergo Hofmann elimination to form *laudanosine*, a metabolite with known epileptogenic potential.
*   **K - Ketamine:** Increases cerebral blood flow and intracranial pressure. It can precipitate seizure activity in thalamic and limbic areas and causes unpleasant emergence delirium.
*   **E - Enflurane & Etomidate:** Enflurane is highly epileptogenic and alters EEG activity. Etomidate causes significant myoclonus and can activate seizure foci, making it contraindicated for patients with a history of epilepsy. *Note: High-dose Sevoflurane with hyperventilation can also produce epileptiform EEG activity and should be used with caution*.

### Regional Anesthesia
Regional anesthesia (spinal, epidural, or peripheral nerve blocks) is entirely safe and can be utilized provided there are no clinical signs or symptoms of raised Intracranial Pressure (ICP). 

---

## Common AEDs and Anesthetic Implications

| Antiepileptic Drug | Mechanism of Action | Perioperative Anesthetic Implications |
| :--- | :--- | :--- |
| **Phenytoin** | Blocks voltage-gated Na+ channels | <ul><li>Potent enzyme inducer; increases dose requirements for NDMRs and IV agents.</li><li>Side effects: Gingival hyperplasia, ataxia, hypotension (if pushed too fast IV).</li></ul> |
| **Carbamazepine** | Blocks voltage-gated Na+ channels | <ul><li>Enzyme inducer; shortens duration of NDMRs.</li><li>Side effects: Hyponatremia, bone marrow suppression, cardiac conduction abnormalities.</li></ul> |
| **Valproic Acid** | Multiple (increases GABA, blocks Na+ channels) | <ul><li>Hepatic enzyme *inhibitor* (may prolong effects of some drugs).</li><li>Side effects: Hepatotoxicity, thrombocytopenia, platelet dysfunction, pancreatitis.</li></ul> |
| **Levetiracetam** | Reduces voltage-gated Ca2+ currents | <ul><li>Devoid of significant drug interactions (no enzyme induction).</li><li>Well-tolerated, minimal systemic organ toxicity.</li></ul> |

---

## Management of Acute Perioperative Seizures

Seizures in the perioperative period are life-threatening emergencies because they dramatically increase cerebral oxygen demand and pose a massive risk for hypoxemia, hypercarbia, and pulmonary aspiration.

### Step-by-Step Resuscitation
1.  **Airway and Oxygenation:** Immediately secure the airway. Perform a jaw thrust maneuver and administer 100% Oxygen. Place the patient in the left lateral position if un-intubated to prevent aspiration.
2.  **First-Line Pharmacotherapy (Terminate the Seizure):**
    *   **Propofol:** 50 - 100 mg IV *OR*
    *   **Midazolam:** 1 - 5 mg IV *OR*
    *   **Diazepam:** 5 - 10 mg IV.
3.  **Second-Line Therapy (If Seizure Persists):**
    *   Administer **Phenytoin** (10 - 15 mg/kg IV slowly in 100 mL Normal Saline) to prevent recurrence.
    *   Newer AEDs like Levetiracetam can also be loaded intravenously.
4.  **Refractory Seizures (Status Epilepticus):**
    *   If seizures do not terminate, proceed to General Anesthesia with endotracheal intubation.
    *   *Important Clinical Pearl:* While muscle relaxants (like Succinylcholine or Rocuronium) will stop the visible motor manifestations (tonic-clonic movements) and allow for ventilation, they **do not** stop the abnormal cerebral electrical discharges. Therefore, they must always be co-administered with a potent anticonvulsant (like Propofol or Midazolam) to prevent ongoing neurological damage.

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
