---
status: pending
tags: []
subject: Biochemistry
topic: Plasma Proteins
up: 617
---

# Negative Acute Phase Protein

### Definition and Overview
Negative Acute Phase Proteins (also known as negative acute phase reactants) are a specific group of plasma proteins whose concentrations in the blood *decrease* significantly in response to [[inflammation]], tissue injury, surgery, or neoplastic conditions.

This response is part of the broader systemic reaction to stress, wherein the liver dynamically alters its pattern of protein synthesis under the influence of inflammatory cytokines.

### Mechanism of Decrease
During an acute phase response, immune cells (such as [[macrophages]] and [[monocytes]]) release pro-inflammatory cytokines, most notably Interleukin-1 (IL-1) and Interleukin-6 (IL-6). 
*   These cytokines act on the [[Bilirubin Metabolism|hepatocytes]] (liver cells) to massively upregulate the production of positive acute phase proteins (like [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]], haptoglobin, and [[fibrinogen]]) which are immediately needed for host defense, tissue repair, and coagulation.
*   To conserve the amino acid pool and cellular energy required for this surge in synthesis, the liver downregulates the transcription and synthesis of negative acute phase proteins. 

> [!warning] Diagram Alert
> flowchart showing macrophages releasing IL-1 and IL-6 acting on hepatocytes to decrease the synthesis of negative acute phase proteins while increasing positive acute phase proteins

### Key Examples of Negative Acute Phase Proteins
The major proteins that undergo a decrease during acute stress include:

1. **[[Albumin]]**
   * The most abundant plasma protein responsible for maintaining colloid osmotic pressure and transporting various hydrophobic substances (e.g., [[free fatty acids]], [[bilirubin]]).
   * A sharp decline in its synthesis during severe or chronic inflammation can contribute to the development of [[edema]] (due to shifting of water into the interstitial compartment).
2. **[[Iron|Transferrin]]**
   * The primary transport protein for iron in the circulation.
   * *Clinical significance:* Its down-regulation is partly an evolutionary protective mechanism to sequester iron away from invading iron-dependent bacteria, reducing microbial growth.
3. **Transthyretin** (also known as **Prealbumin**)
   * A carrier protein that transports [[thyroxine]] (T4) and forms a complex with Retinol binding protein.
   * Due to its very short half-life (about 2 days), a drop in its levels is a highly sensitive and rapid indicator of systemic inflammation and protein turnover.
4. **Retinol Binding Protein (RBP)**
   * Responsible for the transport of [[Vitamin A]] (retinol) from the liver to peripheral tissues. 

> **Mnemonic to remember Negative Acute Phase Reactants:**
> **TART**
> **T**ransthyretin
> **A**lbumin
> **R**etinol binding protein
> **T**ransferrin

### Clinical and Diagnostic Significance

*   **Assessment of Nutritional Status:** Because proteins like transthyretin and transferrin fall during acute illness, using them solely as markers for protein-calorie malnutrition during an acute inflammatory state can be misleading. Their levels reflect the inflammatory down-regulation rather than just nutritional intake.
*   **Disease Monitoring:** Evaluating the ratio or parallel changes of positive to negative acute phase reactants provides a broader picture of the severity of systemic inflammation, [[Chronic Liver Disease|liver disease]], or the patient's recovery trajectory.

### Comparison Table: Acute Phase Reactants

| Feature | Positive Acute Phase Proteins | Negative Acute Phase Proteins |
| :--- | :--- | :--- |
| **Response to Inflammation** | Concentration *increases* | Concentration *decreases* |
| **Primary Cytokine Mediators** | Interleukin-6, Interleukin-1 | Interleukin-6, Interleukin-1 |
| **Main Function** | Host defense, microbial clearance, tissue repair, coagulation | Conserve amino acids for acute defense mechanisms |
| **Classic Examples** | C-reactive protein (CRP), Haptoglobin, Fibrinogen, [[Ceruloplasmin]], [[Alpha 1 antitrypsin]] | Albumin, Transferrin, Transthyretin, Retinol binding protein |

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
