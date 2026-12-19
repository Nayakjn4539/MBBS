---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 197
---

# Angiotensin

### Structure and Cascade of the [[Renin-Angiotensin-Aldosterone System]] (RAAS)

The Renin-Angiotensin-Aldosterone System is a critical hormone cascade essential for the regulation of [[blood pressure]], vascular volume, and sodium homeostasis.

> [!warning] Diagram Alert
> Flowchart showing the Renin-Angiotensin-Aldosterone System (RAAS) from Angiotensinogen release by the liver to the production of Angiotensin II and its physiological targets

1. **Angiotensinogen**: A 453-amino acid precursor protein continuously synthesized and secreted primarily by the liver.
2. **Renin**: An acid protease enzyme secreted by the granular cells of the [[juxtaglomerular apparatus]] in the [[kidney]]. It is released in response to decreased renal perfusion pressure, increased sympathetic nerve activity, or decreased sodium delivery to the macula densa.
3. **[[Angiotensin|Angiotensin I]]**: A 10-amino acid, physiologically inactive peptide formed when renin cleaves angiotensinogen.
4. **Angiotensin-converting enzyme (ACE)**: An enzyme located primarily on the surface of the [[Mechanisms maintining Fluidity of Blood\|endothelium]] (abundant in the [[pulmonary circulation]]) that converts inactive Angiotensin I into the highly active Angiotensin II. ACE also degrades the vasodilatory hormone [[bradykinin]].
5. **Angiotensin II**: An 8-amino acid, potent vasoconstrictive hormone that serves as the primary active effector of this cascade.

---

### Physiological Actions of Angiotensin II

Angiotensin II exerts widespread effects across multiple organ systems to restore [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] (ECFV) and elevate systemic blood pressure.

*   **Vascular Effects:**
    *   Acts as a potent vasoconstrictor on systemic arterioles, directly increasing total peripheral resistance and elevating blood pressure.
*   **Renal Effects:**
    *   Stimulates robust NaCl reabsorption throughout the [[nephron]], including the proximal tubule, thick ascending limb of Henle's loop, distal tubule, and [[collecting duct]].
    *   The most quantitatively significant effect on sodium reabsorption occurs in the proximal tubule.
    *   Causes vasoconstriction of the afferent arteriole, altering renal blood flow (RBF) and glomerular filtration rate (GFR).
*   **Adrenal Effects:**
    *   Acts as a primary secretagogue for the [[adrenal cortex]], stimulating the synthesis and release of [[aldosterone]] from the [[zona glomerulosa]].
    *   Aldosterone further promotes sodium retention and potassium excretion in the distal nephron.
*   **Central Nervous System (CNS) Effects:**
    *   Directly targets the brain to stimulate [[thirst]].
    *   Stimulates the secretion of arginine vasopressin (AVP) / [[antidiuretic hormone]] (ADH) from the posterior pituitary, maximizing water reabsorption in the kidneys.

---

### Mnemonic for Angiotensin II Functions
To remember the primary effects of **Angiotensin II**, remember that it wants to make blood pressure **SOAR**:
*   **S**odium reabsorption (directly in the proximal tubule)
*   **O**xidative stress/Sympathetic tone increase (enhances sympathetic discharge)
*   **A**ldosterone and **A**ntidiuretic hormone (ADH) release
*   **R**esistance (increases systemic vascular resistance via vasoconstriction)

---

### Pharmacology of the Renin-Angiotensin-Aldosterone System

Targeting the RAAS is a cornerstone in the management of [[Systemic hypertension|hypertension]], [[heart failure]], and [[diabetic nephropathy]]. 

| Drug Class | Examples | Mechanism of Action | Key Clinical Effects |
| :--- | :--- | :--- | :--- |
| **ACE inhibitors** | [[Captopril]], [[Enalapril]], Lisinopril | Blocks the conversion of Angiotensin I to Angiotensin II by inhibiting Angiotensin-converting enzyme. | Reduces systemic vascular resistance and lowers blood pressure; increases bradykinin levels (which causes vasodilation but can lead to a dry cough side effect). Increases renal blood flow and GFR. |
| **Angiotensin II receptor antagonists (ARBs)** | [[Losartan]] | Competitively blocks the binding of Angiotensin II to the angiotensin II receptor (AT1). | Blocks vasoconstriction at the afferent arteriole and systemic vessels, increasing RBF and lowering blood pressure. **Does not** inhibit kinin metabolism (bradykinin levels remain normal). |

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
