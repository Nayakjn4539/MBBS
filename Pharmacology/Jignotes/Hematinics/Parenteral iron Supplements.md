---
status: pending
tags: []
subject: Pharmacology
topic: Hematinics
up: 660
---

# Parenteral Iron Supplements

### Indications for Parenteral Therapy
Parenteral iron therapy is generally reserved for patients who cannot tolerate or absorb oral iron preparations, or those with exceptionally high iron requirements.

**Mnemonic to remember indications:** **IRON**
*   **I**ntolerance to oral iron (e.g., severe gastrointestinal side effects like vomiting or epigastric pain).
*   **R**enal disease (especially [[chronic kidney disease]] patients on hemodialysis receiving [[erythropoietin]] therapy, where iron demand outpaces oral absorption).
*   **O**ral non-compliance or ongoing rapid blood loss where oral supplementation cannot keep up.
*   **N**on-absorption states (e.g., malabsorption syndromes, [[inflammatory bowel disease]], [[gastrectomy]]).

### Dose Calculation
Prior to administering parenteral iron, the total iron deficit must be calculated to restore [[hemoglobin]] levels and replenish tissue iron stores. A commonly used empirical formula is:

> **Total iron requirement (mg) = 4.4 Ã— Body weight (kg) Ã— Hemoglobin deficit (g/dL)**

*Note: The calculated dose is usually administered over multiple sessions depending on the specific formulation's maximum single-dose limits, except for newer formulations which allow large single infusions.*

### Major Parenteral Iron Formulations

| Drug Formulation | Key Characteristics | Administration Notes |
| :--- | :--- | :--- |
| **Iron dextran** | Colloidal solution of ferric oxyhydroxide complexed with polymerized [[dextran]] (MW ~180 kDa). Requires processing by [[macrophages]] over several weeks. | High risk of [[anaphylaxis]]. **Requires a test dose** (0.5 mL / 25 mg iron) prior to full therapeutic dose. Given via deep IM (using Z-track technique) or slow IV infusion. |
| **Sodium ferric gluconate** | Delivered to [[Iron\|transferrin]] much faster than iron dextran (~80% within 24 hours). Lower risk of anaphylactic reactions. | Given IV. Primarily indicated for patients with chronic kidney disease undergoing hemodialysis. |
| **Iron sucrose** | Complex of polynuclear iron (III)-hydroxide in [[sucrose]]. Dissociates after uptake by the reticuloendothelial system. | Given via slow IV infusion. Better tolerated and causes fewer adverse events compared to iron dextran. |
| **Ferric carboxymaltose** | Iron complex with a ferric hydroxide core and a carbohydrate shell. Rapidly clears the circulation and distributes to the bone marrow, liver, and [[spleen]]. | Allows high replenishment dose (up to 1000 mg of iron) via IV in just 15 minutes. |
| **Iron isomaltoside-1000** | Iron is tightly bound in an oligosaccharide matrix. Releases very little labile free iron, minimizing toxicity. | Permits administration of a high single dose (1-2 g or up to 20 mg/kg) IV over 15-30 min. Allows correction of full deficit in a single visit. |
| **Ferumoxytol** | Semisynthetic carbohydrate-coated superparamagnetic iron oxide nanoparticle. | Administered as a 1.02-g infusion over 15 minutes. Approved for [[iron deficiency anemia]] in chronic kidney disease. |

> [!warning] Diagram Alert
> flowchart showing the intravenous administration of iron, its uptake by the reticuloendothelial system macrophages, dissociation into iron and carbohydrate, and delivery to transferrin

### Pharmacokinetics & Metabolism
1. **Uptake:** Following intravenous injection, colloidal iron complexes are engulfed by the reticuloendothelial system (primarily macrophages in the liver, spleen, and bone marrow).
2. **Dissociation:** The complex is broken down intracellularly into elemental iron and the carbohydrate carrier. 
3. **Transport & Storage:** The freed iron binds to plasma transferrin for delivery to [[Iron|erythroid precursor cells]] or is stored as [[Iron Storage|ferritin]] in tissues. 

### Adverse Effects
Administration of parenteral iron carries the risk of significant adverse reactions, necessitating administration in a setting equipped with resuscitation facilities. 

*   **Local Reactions:** 
    *   Pain and inflammation at the injection site.
    *   Sterile abscesses.
    *   Permanent brown skin discoloration or tissue staining (associated with IM injections, which is why the IV route is vastly preferred).
*   **Systemic Reactions:** 
    *   Headache, pyrexia (fever), nausea, and vomiting.
    *   Arthralgia and lymphadenopathy (sometimes delayed days to weeks after iron dextran infusion).
    *   Hypotension, chest pain, and flushing.
*   **Severe Hypersensitivity:**
    *   Anaphylaxis or anaphylactoid reactions (vascular instability, [[Respiratory distress syndrome|respiratory distress]], [[tachycardia]], [[shock]]). More frequent with older high-molecular-weight formulations.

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
