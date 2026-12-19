---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 817
---

# Fosaprepitant

**Overview and Classification**
Fosaprepitant is a highly effective antiemetic agent belonging to the class of substance P antagonists or neurokinin-1 (NK1) receptor antagonists. It is formulated as an intravenous prodrug that is rapidly converted into its active form, [[aprepitant]], within the body.

**Mechanism of Action**
*   **Target Binding:** Fosaprepitant (via its active form) selectively binds to the neurokinin (NK1) receptor located in the area postrema (the brain's vomiting center).
*   **Inhibition:** By occupying these receptors, it blocks the actions of substance P, a potent endogenous neuropeptide heavily implicated in the emetic reflex.

> [!warning] Diagram Alert
> Flowchart showing the rapid intravenous conversion of Fosaprepitant to Aprepitant, followed by crossing the blood-brain barrier and competitive blockade of Substance P at the NK1 receptors in the Area Postrema

**Pharmacokinetics & Metabolism**
*   **Route of Administration:** Intravenous (IV).
*   **Activation:** Rapidly hydrolyzed in the blood to the active agent aprepitant.
*   **Metabolism:** Extensively metabolized in the liver primarily by the cytochrome P450 system, specifically the CYP3A4 isoenzyme.
*   **Half-life:** The active drug has an elimination half-life (tÂ½) of approximately 12 hours.

**Therapeutic Indications**
*   **Chemotherapy-Induced Nausea and Vomiting (CINV):** Indicated for the prevention of CINV in patients receiving highly or moderately emetogenic chemotherapy regimens.
*   **Delayed Phase Efficacy:** Unlike many other antiemetics, it is uniquely effective for the **delayed phase of CINV**, which typically occurs 24 hours or more after the administration of [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].

**Standard Anti-Emetic Regimen (Combination Therapy)**
For maximum efficacy against highly emetogenic chemotherapy, fosaprepitant is almost never used alone. It is routinely administered as part of a three-drug regimen:
1.  **NK1 receptor antagonist** (e.g., Fosaprepitant)
2.  **5-HT3 receptor antagonist** (e.g., [[Ondansetron]] or [[Palonosetron]])
3.  **Glucocorticoid** (e.g., [[Dexamethasone]])
*Note: This multidrug regimen provides superior suppression of both acute and delayed emesis compared to individual drugs.*

**Adverse Effects**
While generally well-tolerated, the following side effects are associated with the drug class:
*   **Gastrointestinal:** [[Acute Diarrhoeal Diseases\|Diarrhea]], [[Chronic abdominal pain|abdominal pain]].
*   **Systemic/Neurological:** Fatigue, weakness, and dizziness.
*   **Other:** Hiccups (a uniquely common and distinct side effect of this class).

**Important Drug Interactions**
Due to its heavy reliance on the cytochrome P450 system, fosaprepitant is subject to numerous crucial [[drug interactions]]:
*   It acts as both a substrate and a dose-dependent inhibitor of CYP3A4.
*   It also acts as an inducer of CYP3A4 and CYP2C9.
*   **Contraindications/Cautions:** Co-administration with strong CYP3A4 inhibitors (e.g., [[clarithromycin]]) or strong CYP3A4 inducers (e.g., St. John's wort) should be strictly avoided to prevent toxicity or therapeutic failure.

### Summary Table: Fosaprepitant Profile

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Neurokinin-1 (NK1) receptor antagonist |
| **Active Metabolite** | Aprepitant |
| **Primary Indication** | Delayed phase of chemotherapy-induced nausea and vomiting |
| **Route of Administration** | Intravenous (IV) |
| **Target Enzyme for Metabolism**| CYP3A4 isoenzyme |
| **Classic Side Effect** | Hiccups, Fatigue |

> **Mnemonic for Fosaprepitant: "FOSA"**
> *   **F** - **F**or IV use (prodrug form)
> *   **O** - **O**ffsets Substance P
> *   **S** - **S**ynergistic with Steroids and 5-HT3 antagonists
> *   **A** - **A**lters CYP3A4 & **A**llays delayed CINV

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
