---
status: pending
tags: []
subject: Pharmacology
topic: Hypolipidemics
up: 738
---

# Bezafibrate

Bezafibrate is a lipid-lowering pharmacological agent belonging to the class of fibric acid derivatives, more commonly known as fibrates. It is predominantly utilized to correct specific profiles of [[Hyperlipidemia|dyslipidemia]], targeting markedly elevated [[triglycerides]].

#### Mechanism of Action
*   **Hepatic Inhibition:** Bezafibrate primarily exerts its effects by decreasing the synthesis of TG-rich VLDL (very-low-density lipoprotein) by the liver.
*   **Lipid Clearance:** Similar to other medications in the fibrates class, it stimulates the activity of [[lipoprotein lipase]], an enzyme that promotes the intravascular breakdown and clearance of [[Very low density Lipoprotein|VLDL]] and plasma triglycerides.
*   **Net Pharmacodynamic Effect:** These combined mechanisms lead to a drastic reduction in the circulating levels of triglycerides and [[chylomicrons]]. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of fibrates decreasing hepatic vldl synthesis and stimulating lipoprotein lipase to clear triglycerides from the bloodstream

#### Clinical Indications
*   **Severe Hypertriglyceridemia:** Bezafibrate is used as a primary therapy for patients presenting with severe [[hypertriglyceridemia]].
*   **Pancreatitis Prevention:** Lowering total triglycerides is an essential therapeutic step when levels are dangerously elevated to prevent the onset of acute [[Acute Pancreatitis|pancreatitis]].
*   **Adjunctive Therapy:** While high-dose statins remain the definitive first-line therapy for managing high LDL cholesterol and overall atherosclerotic cardiovascular disease risk, fibrates can be introduced if there is an inadequate response in lowering triglycerides. 

#### Adverse Effects
*   **Musculoskeletal Toxicity:** Myopathy (muscle pain and weakness) is a major and clinically significant adverse effect of this class. 
*   **Biliary System:** There is an increased risk of [[cholelithiasis]] (gallstone formation).
*   **Gastrointestinal:** Patients may frequently experience general gastrointestinal disturbance, which is a common side effect across antihyperlipidemic therapies.

*Mnemonic to remember Fibrate side effects:*
> **"Fibrates make your Muscles and Gall ache"**
> *   **M**uscles = Myopathy
> *   **G**all = Gallstones (Cholelithiasis)

#### Contraindications and Drug Interactions

| Interacting Drug / Condition | Clinical Consequence | Management / Precaution |
| :--- | :--- | :--- |
| **Statins ([[HMG-CoA reductase inhibitors]])** | Markedly increased risk of myopathy and potentially fatal [[rhabdomyolysis]]. | Co-administration should be avoided or monitored with extreme caution. |
| **Renal insufficiency** | Impaired excretion leads to drug accumulation, further increasing the incidence of statin-induced myalgias, myopathy, and rhabdomyolysis. | The use of fibrates should be avoided or strictly adjusted in patients with a known history of renal impairment. |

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
