---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 706
---

# Antiplatelet Drugs

Antiplatelet Drugs are pharmacological agents that prevent platelet activation or [[Platelets\|platelet aggregation]]. They are the cornerstone in the prevention and management of arterial thrombosis, which is primarily composed of [[platelets]]. These agents are heavily utilized in the management of [[ischemic heart disease]], [[Myocardial Infarction)\|myocardial infarction]], acute coronary syndrome, and [[Focal Cerebral Ischemia|ischemic stroke]].

> [!warning] Diagram Alert
> Flowchart demonstrating the pathways of platelet activation (TxA2, ADP) and aggregation (GP IIb/IIIa receptors binding to fibrinogen), highlighting the specific sites of action for Cyclooxygenase inhibitors, P2Y12 antagonists, and GP IIb/IIIa inhibitors.

### Classification of Antiplatelet Drugs

| Class | Mechanism of Action | Key Drugs |
| :--- | :--- | :--- |
| **Cyclooxygenase Inhibitors** | Irreversible inhibition of [[COX - 1\|Cyclooxygenase-1]] (COX-1) enzyme, preventing the synthesis of Thromboxane A2. | [[Aspirin#Aspirin\|Aspirin]] |
| **P2Y12 Receptor Antagonists** (Irreversible) | Irreversible blockade of the purinergic P2Y12 receptors (ADP receptors) on the platelet surface. | [[Clopidogrel]], [[Prasugrel]], [[Ticlopidine]] |
| **P2Y12 Receptor Antagonists** (Reversible) | Reversible antagonism / negative allosteric modulation of P2Y12 receptors. | [[Ticagrelor]], Cangrelor |
| **Glycoprotein IIb/IIIa Inhibitors** | Blockade of the GP IIb/IIIa receptors, preventing [[fibrinogen]] from cross-linking platelets. | Abciximab, [[Eptifibatide]], [[Tirofiban]] |
| **Phosphodiesterase Inhibitors** | Inhibition of phosphodiesterase, increasing intracellular [[Adenylyl Cyclase-cAMP System\|cAMP]], which prevents platelet activation. | [[Dipyridamole]] |

---

### Detailed Pharmacology of Key Classes

#### 1. Cyclooxygenase Inhibitors
*   **Agent:** Aspirin (Acetylsalicylic acid).
*   **Mechanism:** Aspirin covalently acetylates and irreversibly inhibits the COX-1 enzyme inside platelets. This blocks the conversion of [[arachidonic acid]] into Prostaglandin H2 and subsequently prevents the formation of Thromboxane A2 (TxA2), a potent platelet aggregator and vasoconstrictor.
*   **Clinical Utility:** Primary and secondary prevention of myocardial infarction and [[Stroke and Rheumatic Heart Disease|stroke]]. 
*   **Key Note:** Because platelets lack a nucleus, they cannot synthesize new COX enzymes; therefore, the antiplatelet effect of Aspirin lasts for the entire lifespan of the platelet (7–10 days).

#### 2. P2Y12 Receptor Antagonists (ADP Receptor Blockers)
These drugs inhibit the adenosine diphosphate (ADP) pathway of platelet aggregation.
*   **Irreversible Inhibitors:** Clopidogrel, Prasugrel, and Ticlopidine. These are prodrugs that require hepatic activation. 
    *   *Caution with Ticlopidine:* Rarely used today due to the high risk of serious [[neutropenia]] (presenting as fever and mouth ulcers) and [[agranulocytosis]]. Requires strict monitoring of the complete blood count (CBC).
*   **Reversible Inhibitors:** Ticagrelor and Cangrelor. They act as negative allosteric modulators blocking ADP from binding to the receptor. Cangrelor is unique as it is administered intravenously.
*   **Clinical Utility:** Acute coronary syndrome (ACS), post-percutaneous coronary intervention (PCI), and placement of coronary stents (often used alongside Aspirin as Dual Antiplatelet Therapy or DAPT).

#### 3. Glycoprotein IIb/IIIa Receptor Antagonists
*   **Agents:** Abciximab, Eptifibatide, Tirofiban.
*   **Mechanism:** They bind to the GP IIb/IIIa receptors on the platelet surface, representing the final common pathway of platelet aggregation, preventing the binding of fibrinogen and von Willebrand factor.
*   **Clinical Utility:** Given exclusively via the IV route. Used primarily in the acute management of Non-ST elevation myocardial infarction (NSTEMI), unstable angina, and during percutaneous coronary intervention (PCI).
*   **Adverse Effects:** High risk of bleeding, [[Postural Hypotension|hypotension]], nausea, vomiting, and [[Drug Induced Thrombocytopenia\|thrombocytopenia]].

**Mnemonic to remember GP IIb/IIIa Inhibitors:**
* **A**pes **E**at **T**yres *
*   **A**pes = Abciximab
*   **E**at = Eptifibatide
*   **T**yres = Tirofiban

#### 4. Phosphodiesterase Inhibitors
*   **Agent:** Dipyridamole.
*   **Mechanism:** Increases intracellular cAMP by inhibiting phosphodiesterase, leading to reduced platelet aggregation and concurrent vasodilation.
*   **Clinical Utility:** Typically combined with Aspirin for secondary prevention of stroke or with Warfarin for prophylaxis in patients with [[Types of Porsthetic valves for heart#Prosthetic Heart Valves|prosthetic heart valves]].

---

### Adverse Effects & Monitoring

1.  **Bleeding Risk:** The most significant and ubiquitous side effect across all antiplatelet agents.
2.  **Drug-Drug Interactions:** 
    *   Risk of bleeding significantly increases if antiplatelets are used concurrently with Ginkgo biloba, [[Aspirin (Acetyl Salicylic Acid)|salicylates]], [[Selective Serotonin Reuptake Inhibitors]] (SSRIs), or Serotonin-Norepinephrine Reuptake Inhibitors (SNRIs).
3.  **Monitoring Parameters:** While drugs like Aspirin or Clopidogrel do not require routine coagulation monitoring, patients on aggressive IV antiplatelet therapies (like GP IIb/IIIa inhibitors) require monitoring of:
    *   Platelet count
    *   Hemoglobin and Hematocrit (H/H)
    *   Activated Partial Thromboplastin Time (APTT)
    *   Thrombin time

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
