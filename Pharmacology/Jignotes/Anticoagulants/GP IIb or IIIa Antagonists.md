---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 716
---

# GP IIb or IIIa Antagonists

### Glycoprotein IIb/IIIa Antagonists

#### Overview
Glycoprotein IIb/IIIa antagonists (or GP IIb/IIIa inhibitors) are a class of injectable [[antiplatelet drugs]] commonly utilized in the management of thrombotic disorders and acute coronary syndromes. Though grouped broadly under treatments for hemostasis disorders alongside anticoagulants, their specific action is to potently inhibit [[Platelets|platelet aggregation]]. 

#### Mechanism of Action
These drugs act as antagonists at the glycoprotein IIb/IIIa receptor located on the surface of platelets. 
*   The glycoprotein IIb/IIIa receptor represents the final common pathway for platelet aggregation.
*   By blocking this receptor, the drugs prevent the binding of [[fibrinogen]] and von Willebrand factor, thereby preventing the cross-linking of platelets and the formation of a platelet plug.

#### Drugs in the Class
The clinically important intravenous agents in this class include:
1.  **Abciximab**
2.  **[[Eptifibatide]]**
3.  **[[Tirofiban]]**

#### Pharmacokinetics and Administration
*   **Route of Administration:** All agents in this class are administered exclusively via the **intravenous route (IV)**.
*   **Onset of Action:** Very rapid, typically taking effect within `<10 to 30 minutes`.
*   **Half-life:** Ranges from approximately `2 hours` to `~2.5 hours`.
*   **Duration of effect:** Can last up to `12 hours`.

#### Therapeutic Uses
GP IIb/IIIa inhibitors are primarily indicated in high-risk cardiovascular scenarios, including:
*   **Non-ST elevation myocardial infarction (NSTEMI)**.
*   **Unstable angina**.
*   Adjunctive therapy during **percutaneous coronary intervention (PCI)** to prevent [[thrombosis]].

#### Adverse Effects
The use of GP IIb/IIIa antagonists carries the risk of several adverse effects, most notably related to their potent antiplatelet action:
*   **Hypotension**
*   **Nausea** and **vomiting**
*   **Thrombocytopenia** (a significant drop in platelet count)

#### Drug Interactions
Concomitant use of the following agents significantly increases the risk of **bleeding**:
*   Other **antiplatelets**
*   **[[Aspirin (Acetyl Salicylic Acid)|Salicylates]]** (e.g., [[aspirin]])
*   **[[Selective serotonin reuptake inhibitors]] (SSRIs)**
*   **Serotonin-norepinephrine reuptake inhibitors (SNRIs)**
*   **Ginkgo biloba** (an herbal supplement known to possess antiplatelet properties)

#### Monitoring Parameters
Due to their potent effects and the risk of bleeding and thrombocytopenia, patients receiving these drugs require strict clinical and laboratory monitoring. Key monitoring parameters include:
*   **Platelet count**
*   **Hemoglobin and hematocrit (H/H)** to check for occult bleeding
*   **Activated partial thromboplastin time (APTT)**
*   **Thrombin time**

> [!warning] Diagram Alert
> Flowchart showing the mechanism of GP IIb/IIIa inhibitors blocking fibrinogen binding to the GP IIb/IIIa receptor on platelets, preventing platelet aggregation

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
