---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 719
---

# Tirofiban

### Overview and Mechanism of Action

Tirofiban is a potent, intravenously administered antiplatelet agent that belongs to the class of drugs known as glycoprotein IIb/IIIa inhibitors (or GPIIb/IIIa inhibitors). 

It exerts its pharmacological effect by reversibly binding to the glycoprotein IIb/IIIa receptor on the surface of [[platelets]]. By blocking this receptor, Tirofiban prevents the binding of [[fibrinogen]] and von Willebrand factor, which effectively halts the final common pathway of platelet aggregation. 

> [!warning] Diagram Alert
> flowchart showing mechanism of action of tirofiban on glycoprotein IIb/IIIa receptors preventing platelet aggregation

### Pharmacokinetics

Because it is utilized in acute cardiovascular emergencies, the pharmacokinetic profile of Tirofiban is characterized by rapid onset and clearance:
*   **Route of Administration:** Exclusively via the intravenous route (IV).
*   **Onset of Action:** Extremely rapid, typically achieving therapeutic effects in `< 10 to 30 minutes`.
*   **Half-life:** Approximately `2 hours`.
*   **Duration of Effect:** The antiplatelet effects generally last for about `12 hours` after the infusion is discontinued.

### Therapeutic Uses

Tirofiban is primarily utilized in the acute management of ischemic cardiovascular events to prevent [[thrombosis]]. Its main clinical indications include:
1.  **Non-ST elevation myocardial infarction (NSTEMI)**.
2.  **Unstable angina**.
3.  **Percutaneous coronary intervention (PCI)**, where it helps prevent acute thrombotic complications during the stenting procedure.

### Adverse Effects

The primary dangers associated with Tirofiban are extensions of its therapeutic mechanism. Patients should be closely monitored for:
*   **Hematologic:** Thrombocytopenia (a significant drop in the platelet count) and increased risk of bleeding.
*   **Cardiovascular:** Hypotension (low blood pressure).
*   **Gastrointestinal:** Nausea and vomiting.

### Drug Interactions

Coadministration of Tirofiban with other substances that impair [[hemostasis]] can significantly amplify the risk of severe hemorrhage. Key interacting agents include:
*   **[[Antiplatelet drugs]]** (e.g., [[clopidogrel]], [[prasugrel]]).
*   **[[Aspirin (Acetyl Salicylic Acid)|Salicylates]]** (e.g., [[aspirin]]).
*   **[[Selective serotonin reuptake inhibitors]] (SSRIs)** and **serotonin-norepinephrine reuptake inhibitors (SNRIs)**, which inherently increase bleeding risks.
*   **Ginkgo biloba**, an over-the-counter herbal supplement known to enhance bleeding.

### Clinical Monitoring Parameters

Due to the high risk of bleeding complications, rigorous laboratory monitoring is required while a patient is on a Tirofiban infusion:
*   Activated partial thromboplastin time (APTT).
*   Hemoglobin and hematocrit (H/H) to detect occult bleeding.
*   Platelet count to monitor for drug-induced thrombocytopenia.
*   Thrombin time.

### Summary Tables

| Pharmacological Parameter | Details |
| :--- | :--- |
| **Drug Class** | Glycoprotein IIb/IIIa inhibitor |
| **Administration Route** | Intravenous injection |
| **Onset of Action** | < 10–30 minutes |
| **Half-life** | ~ 2.5 hours |
| **Duration of Effect** | 12 hours |

| Clinical Considerations | Details |
| :--- | :--- |
| **Major Indications** | NSTEMI, PCI, unstable angina |
| **Key Adverse Effects** | Hypotension, Nausea, Vomiting, Thrombocytopenia |
| **Crucial Monitoring** | [[Activated Partial Thromboplastin Time\|APTT]], H/H, Platelet count, Thrombin time |

### Mnemonics for Easy Recall

**Mnemonic for Indications:** **"PIN"**
*   **P** - Percutaneous coronary intervention (PCI)
*   **I** - Ischemia (Unstable angina)
*   **N** - NSTEMI

**Mnemonic for Adverse Effects:** **"HINT"**
*   **H** - Hypotension
*   **I** - Increased bleeding risk
*   **N** - Nausea (and Vomiting)
*   **T** - Thrombocytopenia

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
