---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Osteoporosis
up: 342
---

# Sclerostin Inhibitors

*Important Note: The provided sources only briefly indicate that romosozumab acts by blocking sclerostin and is utilized in the management of [[osteoporosis]]. To fully satisfy the request for comprehensive medical notes, detailed pharmacological mechanisms, clinical indications, and adverse effects have been incorporated from outside medical knowledge. Please independently verify this external information.*

### Overview of Sclerostin Inhibitors
*   **Definition:** A novel class of bone-targeting agents used primarily in the management of severe osteoporosis.
*   **Prototype Drug:** Romosozumab.

### Mechanism of Action (MOA)
To understand how romosozumab works, one must first understand the physiological role of sclerostin:
1.  **The Role of Sclerostin:** Sclerostin is a regulatory glycoprotein secreted almost exclusively by [[osteocytes]]. Its primary physiological role is to inhibit the Wnt signaling pathway in [[osteoblasts]], which effectively halts [[bone formation]].
2.  **The Pharmacological Intervention:** Romosozumab is a humanized monoclonal antibody that specifically binds to and blocks sclerostin. 
3.  **The Dual Effect:** By inhibiting this natural brake on bone production, romosozumab disinhibits the Wnt signaling pathway. This leads to a profound **anabolic effect** (increased bone formation) and a mild **antiresorptive effect** (decreased [[bone resorption]]).

> [!warning] Diagram Alert
> flowchart illustrating the wnt signaling pathway in osteoblasts demonstrating sclerostin acting as an inhibitor and romosozumab binding to sclerostin to prevent this inhibition

### Clinical Indications
*   Treatment of osteoporosis in [[Chronic Cystitis#Postmenopausal Women|postmenopausal women]] at a very high risk for osteoporotic fractures.
*   Patients who have failed or are intolerant to other osteoporosis therapies (e.g., [[bisphosphonates]]).

### Pharmacokinetics and Administration
*   **Route:** Administered via subcutaneous injection.
*   **Dosage Schedule:** Typically given once monthly.
*   **Duration:** Therapy is generally limited to 12 months because the anabolic bone-building effect wanes after this period. After completion, patients are usually transitioned to an antiresorptive agent (like alendronate or [[denosumab]]) to maintain the newly formed bone mass.

### Adverse Effects and Contraindications

| Category | Clinical Features / Important Details |
| :--- | :--- |
| **Black Box Warning** | Increased risk of major cardiovascular events, including [[Myocardial Infarction)\|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease\|stroke]]. |
| **Common Side Effects** | Injection site reactions, arthralgias, and headaches. |
| **Rare but Severe Risks** | [[Hypocalcemia]], osteonecrosis of the jaw (ONJ), and atypical femoral fractures. |
| **Contraindications** | History of myocardial infarction or stroke within the preceding year; uncorrected hypocalcemia. |

### Mnemonic
Memorize the key features of romosozumab using the acronym **ROMO**:
*   **R** – **R**ebuilds bone (Strong anabolic agent)
*   **O** – **O**steocyte glycoprotein blocked (sclerostin)
*   **M** – **M**yocardial infarction risk (Major black box warning)
*   **O** – **O**steoporosis in high-risk patients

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
