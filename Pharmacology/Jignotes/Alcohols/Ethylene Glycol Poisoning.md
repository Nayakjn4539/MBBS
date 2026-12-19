---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 557
---

# Ethylene Glycol Poisoning

#### **Overview**
*   **Ethylene glycol** is a primary alcohol that is most commonly found in commercial products such as **radiator antifreeze**. 
*   Like other toxic alcohols (e.g., methanol), it causes initial **CNS depression**. 
*   The parent compound itself is relatively non-toxic, but its breakdown into toxic acidic metabolites leads to profound systemic toxicity, particularly acute **[[Acute renal failure|renal failure]]**.

#### **Pathophysiology and Metabolism**
The toxicity of ethylene glycol is entirely dependent on its sequential metabolism in the liver:
1.  **Ethylene glycol** is oxidized by the enzyme **alcohol dehydrogenase** to form **glycolaldehyde**.
2.  **Glycolaldehyde** is subsequently metabolized by **aldehyde dehydrogenase** into **glycolate**.
3.  Further metabolic breakdown leads to the formation of **[[oxalic acid]]**.
4.  **Oxalic acid** readily binds with systemic calcium to precipitate as **calcium oxalate crystals**.
5.  The deposition of these calcium oxalate crystals within the renal tubules results in severe acute **renal failure**.

> [!warning] Diagram Alert
> flowchart showing the metabolism of ethylene glycol into oxalic acid via alcohol dehydrogenase and aldehyde dehydrogenase, highlighting the formation of calcium oxalate crystals and the inhibitory action of fomepizole

#### **Clinical Features and Laboratory Findings**
Patients presenting with ethylene glycol poisoning typically exhibit a combination of neurological, cardiopulmonary, and renal manifestations.

*   **Clinical Symptoms**:
    *   **Neurological**: CNS depression, **ataxia**, **vomiting**, and altered mental status.
    *   **Cardiopulmonary**: **[[Tachycardia]]**, **[[Systemic hypertension|hypertension]]**, and **tachypnea**.
    *   **Renal/Systemic**: Severe **flank pain** corresponding to acute kidney injury.
*   **Laboratory Abnormalities**:
    *   **High anion gap metabolic acidosis**: Due to the accumulation of toxic organic acids (glycolate, oxalate).
    *   **[[Hypocalcemia]]**: Systemic calcium is depleted as it rapidly binds with oxalic acid.
    *   **Increased serum creatinine**: Indicative of evolving renal failure.
    *   **Oxalate crystalluria**: The presence of calcium oxalate crystals in the urine is a hallmark diagnostic finding.

#### **Management and Treatment**
The primary goals of therapy are to block the formation of toxic metabolites, remove the existing toxins, and provide supportive care.

*   **Specific Antidotes**:
    *   **Fomepizole** (also known as **4-methylpyrazole**): This is the drug of choice (**DOC**). It acts as a potent and competitive inhibitor of **alcohol dehydrogenase**, thereby halting the conversion of ethylene glycol into its toxic metabolites.
    *   **[[Effects of Alcohol|Ethanol]]**: Used as substitution therapy if fomepizole is unavailable. Ethanol has a much higher affinity for alcohol dehydrogenase than ethylene glycol (saturating the enzyme at a concentration of ~100 mg/dl). It competitively retards the metabolism of the toxic alcohol, allowing the unchanged ethylene glycol to be safely excreted by the kidneys. 
        *   *Caution*: Ethanol substitution therapy can precipitate **[[Hypoglycemia in neonate|hypoglycemia]]**, requiring close monitoring and correction with glucose.
*   **Extracorporeal Elimination**:
    *   **Hemodialysis**: Often utilized to rapidly remove both the parent alcohol and the already produced toxic acids. It is particularly indicated in cases with established renal failure or severe [[metabolic acidosis]].
*   **Adjunctive Cofactor Therapy**:
    *   **[[Vitamin B1|Thiamine]]** and **[[Vitamin B6|pyridoxine]]** are administered as vitamin cofactors to encourage the shunting of ethylene glycol metabolism away from oxalate and towards alternative, nontoxic metabolites.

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
