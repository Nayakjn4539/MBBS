---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 699
---

# Alteplase

### Alteplase (rt-PA)

**Overview**
Alteplase is a recombinant form of naturally occurring tissue plasminogen activator (t-PA). It is a highly effective member of the fibrinolytic drugs (also known as thrombolytic drugs), which are used therapeutically to rapidly lyse an unwanted thrombus to recanalize occluded [[blood vessels]], especially the coronary arteries and cerebral arteries.

**Mechanism of Action**
*   Alteplase is a serine protease that leverages the body's natural fibrinolytic system.
*   It exhibits clot selectivity, meaning it preferentially acts on fibrin-bound plasminogen deposited within a thrombus rather than circulating free plasminogen.
*   It cleaves plasminogen to generate the active enzyme Fibrinolytics.
*   Plasmin digests the [[Coagulation Cascade)|fibrin]] strands reinforcing the haemostatic plug, leading to clot dissolution and restoration of blood flow.
*   *Inactivation:* In the circulating blood, it is naturally inactivated by plasminogen activator inhibitor-1 (PAI-1) and plasminogen activator inhibitor-2 (PAI-2).

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Alteplase binding to a fibrin clot, converting local plasminogen into active plasmin, and the subsequent degradation of the fibrin mesh into soluble products

**Clinical Indications and Dosage Protocols**
For maximum efficacy and tissue salvage, Alteplase must be administered as early as possible after symptom onset (e.g., within 1–2 hours for a [[Myocardial Infarction)|myocardial infarction]]).

| Clinical Indication | Dosage & Administration Protocol |
| :--- | :--- |
| **ST segment elevation myocardial infarction (STEMI)** | **Accelerated Regimen (100 mg total over 90 mins):**<br>• 15 mg intravenous bolus injection<br>• 50 mg intravenous infusion over 30 mins<br>• 35 mg intravenous infusion over the next 1 hour |
| **[[Pulmonary Embolism   (Concept chapter Lung)\|Pulmonary embolism]] (PE)** | 100 mg intravenous infusion administered continuously over 2 hours. |
| **Acute Ischaemic stroke** | 0.9 mg/kg via intravenous infusion over 60 minutes (with 10% of the total calculated dose injected as an initial bolus in the first minute). |

**Adverse Effects & Advantages**
*   **Bleeding / [[Haemorrhage]]:** The most critical and potentially life-threatening complication of any thrombolytic therapy.
*   **Nonantigenic Profile:** Unlike streptokinase, Alteplase is a recombinant human protein and is nonantigenic, meaning it does not carry a high risk of severe allergic reactions or require prior sensitivity checks.
*   **Minor Side Effects:** Can cause nausea, mild [[Postural Hypotension|hypotension]], and [[fever]].
*   **Drawbacks:** It is highly expensive compared to older generation fibrinolytic agents. 

**Management of Toxicity/Overdose**
In the event of life-threatening bleeding following Alteplase administration, the specific antidote to be used is an antifibrinolytic drug such as [[Tranexamic acid]], which competitively inhibits plasminogen activation and halts [[fibrinolysis]]. 

**Mnemonic to Remember Alteplase**
Remember the acronym **ALTE**plase:
*   **A** – **A**ctivates plasminogen 
*   **L** – **L**ocalized to the clot (fibrin-specific)
*   **T** – **T**ime-critical emergency use (ST segment elevation myocardial infarction, ischaemic stroke, pulmonary embolism)
*   **E** – **E**xpensive (but highly effective and nonantigenic)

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
