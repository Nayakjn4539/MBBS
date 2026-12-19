---
status: pending
tags: []
subject: Pharmacology
topic: Antipsychotics
up: 453
---

# Triflupromazine

Triflupromazine is a typical antipsychotic drug belonging to the phenothiazine class. It acts as a conventional neuroleptic agent primarily used in the management of psychosis, [[schizophrenia]], and as a potent antiemetic. 

#### Mechanism of Action
Like other first-generation antipsychotic drugs, triflupromazine produces its therapeutic and adverse effects by antagonizing multiple receptor systems in the [[central nervous system]] and periphery:
*   **Dopamine D2 receptors:** Blockade in the [[limbic system]] and mesocortical areas alleviates psychotic symptoms. Blockade in the chemoreceptor trigger zone (CTZ) provides strong antiemetic effects. Blockade in the [[nigrostriatal pathway]] is responsible for extrapyramidal symptoms.
*   **Alpha-1 adrenergic receptors:** Blockade leads to vasodilation and orthostatic hypotension.
*   **Histamine H1 receptors:** Blockade results in profound [[sedation]].
*   **[[Muscarinic receptors]]:** Blockade causes anticholinergic side effects (e.g., dry mouth, [[urinary retention]]).

> [!warning] Diagram Alert
> flowchart showing dopamine d2 receptor blockade by typical antipsychotics in the mesolimbic, nigrostriatal, and tuberoinfundibular pathways and their corresponding clinical effects

#### Pharmacological Profile & Relative Activity
Compared to other neuroleptic drugs (like [[chlorpromazine]] or haloperidol), triflupromazine possesses a distinct activity profile regarding its clinical effects and side effects:

| Pharmacological Action | Relative Activity Level | Clinical Implication |
| :--- | :--- | :--- |
| **Sedative activity** | **+++** (High) | Highly effective for agitated patients; causes significant drowsiness. |
| **Antiemetic activity** | **+++** (High) | Excellent at controlling drug and disease-induced vomiting. |
| **Extrapyramidal activity**| **++±** (Moderate to High) | Significant risk of motor disturbances like parkinsonism and [[dystonia]]. |
| **Hypotensive activity** | **++** (Moderate) | Can cause clinically significant [[blood pressure]] drops, especially upon standing. |

#### Clinical Indications and Dosage
**1. Psychosis and Schizophrenia**
*   Used to control positive symptoms (agitation, hallucinations, delusions).
*   *Standard Antipsychotic Dose:* 50–200 mg/day.

**2. Preanaesthetic Medication**
*   Occasionally used intraoperatively or preoperatively as an anesthetic adjunct to calm the patient, provide sedation, and prevent postoperative nausea.
*   *Preanaesthetic Dose:* 10 mg given via intramuscular injection (i.m.).

**3. Emesis**
*   Highly effective against vomiting mediated by the chemoreceptor trigger zone. 

#### Adverse Effects
Due to its broad receptor-blocking profile, triflupromazine is associated with several adverse effects:

*   **Extrapyramidal Symptoms (EPS):** 
    *   *Acute muscular dystonias* (bizarre muscle spasms, facial grimacing, torticollis).
    *   *Akathisia* (restlessness and a compelling desire to move).
    *   *Drug-induced parkinsonism* (rigidity, tremor, bradykinesia).
    *   *Tardive dyskinesia* (late-onset, often irreversible involuntary movements of the face and tongue).
*   **Central Nervous System:** Pronounced sedation, psychomotor slowing, and [[seizures]] (lowers the seizure threshold).
*   **Cardiovascular:** [[Postural hypotension]] and reflex tachycardia.
*   **Autonomic/Anticholinergic:** Dry mouth, blurred vision, [[constipation]], and urinary retention.
*   **Rare but Fatal:** Neuroleptic malignant syndrome (characterized by severe muscle rigidity, [[hyperthermia]], and autonomic instability).

#### Mnemonic for Triflupromazine Effects
**"SEAH"** (Think of the broad *sea* of receptors it blocks):
*   **S**edation (+++)
*   **E**xtrapyramidal symptoms (++±)
*   **A**ntiemetic (+++)
*   **H**ypotension (++)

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
