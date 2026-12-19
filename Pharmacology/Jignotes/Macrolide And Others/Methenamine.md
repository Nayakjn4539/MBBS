---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1008
---

# Methenamine

**Methenamine** (also known as **Hexamethylenetetramine**) is a specific urinary tract antiseptic used in the management of refractory and chronic [[Treatment of Urinary Tract Infections|urinary tract infections]]. It functions as a prodrug that exerts localized antimicrobial effects specifically within the urinary tract without having systemic antibacterial activity.

#### Chemistry and Mechanism of Action
*   **Prodrug Nature:** Methenamine is pharmacologically inactive on its own. 
*   **Decomposition:** In an acidic environment (specifically when urinary pH falls below 5.5), it slowly decomposes to release **formaldehyde** and [[ammonia]]. 
*   **Antimicrobial Effect:** The released formaldehyde is a non-specific antibacterial agent that cross-links proteins, acting lethally against nearly all bacteria. It is typically bacteriostatic, but in sufficient concentrations, it becomes bactericidal.
*   **Tissue Specificity:** Because the conversion requires low pH and time, methenamine exerts no antimicrobial activity in the blood, systemic tissues, or the kidney parenchyma. 
*   **Absence of Resistance:** A major advantage of this agent is that bacteria do not develop **[[drug resistance]]** against formaldehyde.

> [!warning] Diagram Alert
> Flowchart illustrating the chemical decomposition of Methenamine into Formaldehyde and Ammonia strictly within the acidic environment of the urinary bladder

#### Pharmacokinetics and Administration
*   **Oral Absorption and Formulation:** Readily absorbed orally, but because the stomach is highly acidic, methenamine must be administered as **enteric-coated tablets** to prevent premature decomposition by gastric juice.
*   **Urinary Acidification Requirement:** Since an acidic pH is strictly required for the release of formaldehyde, the drug is co-administered with organic acids that are excreted unchanged into the urine. Examples include:
    *   **Mandelic acid** (formulated as Methenamine mandelate)
    *   **Hippuric acid** (formulated as Methenamine hippurate)
    *   **Ascorbic acid** (Vitamin C)
*   **Fluid Restriction:** Patients are advised to restrict daily fluid intake (to maintain a daily urine volume between 1.0 and 1.5 L). This prevents the dilution of the urine and ensures an adequate, concentrated level of formaldehyde in the [[urinary bladder]].

#### Therapeutic Uses
Methenamine is highly specialized and is *not* a first-line antibiotic. Its indications are strictly limited:
1.  **Chronic Urinary Tract Infections:** Used exclusively for chronic, resistant types of lower UTIs.
2.  **Prophylactic Suppression:** Useful for long-term suppression of recurrent infections. 
*   **Contraindications for Use:** 
    *   **Acute Urinary Tract Infections:** Ineffective because rapid urinary flow and inflammation prevent adequate formaldehyde accumulation.
    *   **Catheterization Prophylaxis:** Not effective due to continuous drainage preventing adequate contact time.
    *   **Upper Urinary Tract Infections:** Does not treat [[pyelonephritis]] because transit time through the kidney is too fast for formaldehyde to form.

#### Adverse Effects
Because of its unique mechanism, methenamine exhibits specific localized toxicities:

| System | Adverse Effect | Pathophysiology / Clinical Note |
| :--- | :--- | :--- |
| **Gastrointestinal** | **[[Gastritis]]** | If the enteric coating fails, premature release of formaldehyde in the stomach causes severe irritation and nausea, leading to poor patient compliance. |
| **Genitourinary** | **Chemical cystitis** & **[[Hematuria]]** | Prolonged use of high doses leads to concentrated formaldehyde irritating the bladder mucosa and urothelium. |
| **Central Nervous System** | Occasional CNS symptoms | Rarely reported, but mild neurological disturbances can occur. |

#### Contraindications
*   **Hepatic Insufficiency / [[Chronic Liver Disease|Liver Disease]]:** The ammonia generated during the decomposition of methenamine normally converts to urea in the liver. In liver disease, it can precipitate **hepatic encephalopathy** (or hepatic coma).
*   **[[Acute renal failure|Renal Failure]]:** Patients with severe renal impairment cannot excrete the drug effectively, leading to systemic accumulation and impaired conversion in the urine.
*   **Concurrent use with [[Sulfonamides]]:** Formaldehyde forms an insoluble precipitate with sulfonamides in the urine, increasing the risk of **crystalluria**.

#### Mnemonic for Methenamine
To remember the core concepts of Methenamine, use **METH**:
*   **M** - **Mandelic acid** (Requires co-administration for acidic urine)
*   **E** - **Enteric-coated** (Needed to prevent gastric upset)
*   **T** - **Tract infections** (Lower tract only; chronic prophylaxis)
*   **H** - **Hematuria** & **Hepatic coma** (Major adverse effect and contraindication)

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
