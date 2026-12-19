---
status: pending
tags: []
subject: Physiology
topic: Diuretics
up: 390
---

# Vasopressin antagonists

### Vasopressin Antagonists (Vaptans)

Vasopressin antagonists, also known as **vaptans**, are a novel class of diuretic drugs that function as nonpeptide antagonists of the arginine vasopressin (AVP) receptors. Unlike classical diuretics that promote both sodium and water loss, vaptans selectively promote the excretion of solute-free water, a process clinically referred to as **aquaresis**.

#### Mechanism of Action
*   **Target Site:** The primary target is the V2 vasopressin receptors located on the basolateral membrane of the principal cells in the [[collecting duct]] of the kidneys.
*   **Receptor Blockade:** By competitively blocking the V2 receptors, these drugs prevent the normal cascade initiated by [[antidiuretic hormone]] (ADH/AVP). 
*   **Aquaporin Inhibition:** Inhibition of the V2 receptors prevents the intracellular generation of [[Adenylyl Cyclase-cAMP System|cAMP]], which normally stimulates the movement and insertion of aquaporin-2 (AQP2) water channels into the apical membrane.
*   **Aquaresis:** Without aquaporin-2 channels at the apical surface, the collecting duct remains impermeable to water. This prevents water reabsorption, leading to the excretion of large volumes of dilute urine while preserving plasma electrolytes like sodium and potassium.

> [!warning] Diagram Alert
> Mechanism of action of vasopressin antagonists on the V2 receptors and aquaporin-2 channels in the collecting duct principal cells

#### Major Pharmacologic Agents

| Drug Name | Receptor Selectivity | Route of Administration | Key Features |
| :--- | :--- | :--- | :--- |
| **Conivaptan** | Mixed V1A receptors and V2 receptors antagonist | Intravenous (IV) | Used in hospital settings for acute management; blocks V1A receptors which can also decrease vascular resistance. |
| **Tolvaptan** | Selective V2 receptors antagonist | Oral | Can be used in outpatient settings; preferred for long-term management of fluid overload and hyponatremia. |

*(Note: Brand names include Vaprisol for Conivaptan, and Samsca or Jinarc for Tolvaptan).*

#### Clinical Indications
Vasopressin antagonists are primarily indicated for conditions characterized by euvolemic or hypervolemic [[hyponatremia]] caused by inappropriate or excess AVP secretion.
1.  **Syndrome of Inappropriate Antidiuretic Hormone (SIADH):** Used to correct dilutional hyponatremia by excreting excess water without causing further sodium loss.
2.  **Congestive Heart Failure (CHF):** Helps to relieve fluid overload and AVP-dependent water retention that leads to severe hyponatremia in failing hearts.
3.  **Hepatic Cirrhosis:** Manages ascites and associated water retention/hyponatremia. 
4.  **[[Autosomal Dominant Polycystic Kidney Disease]] (ADPKD):** Tolvaptan specifically is used to slow kidney cyst growth and preserve renal function.

#### Adverse Effects and Contraindications
*   **Overcorrection of Sodium:** The most severe risk is the rapid overcorrection of hyponatremia, which can lead to **osmotic demyelination syndrome** (central pontine myelinolysis), causing irreversible neurological damage.
*   **Hepatotoxicity:** Prolonged use of Tolvaptan has been linked to liver injury; monitoring of [[liver function tests]] is required.
*   **Common Side Effects:** Polyuria, polydipsia (excessive thirst), dry mouth, and dehydration.
*   **Contraindications:** Hypovolemic hyponatremia, concurrent use of strong CYP3A inhibitors, and inability of the patient to sense or appropriately respond to thirst.

> **Mnemonic for Vaptans:**
> **VAPTAN**
> **V** - Vasopressin receptor block
> **A** - Aquaresis (excretes free water)
> **P** - Principal cells (site of action)
> **T** - Tolvaptan / Conivaptan
> **A** - Aquaporin-2 insertion inhibited
> **N** - Na+ levels increase (treats hyponatremia)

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
