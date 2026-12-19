---
status: pending
tags: []
subject: Physiology
topic: Urine Concentration And Dilution
up: 352
---

# Urea and Urea Transporters

### Role of Urea in Urine Concentration

Urea is a nitrogenous waste product of protein metabolism that plays a fundamental, active role in the kidney's ability to form a concentrated urine. While sodium chloride (NaCl) establishes the osmotic gradient in the outer medulla, urea is primarily responsible for the hyperosmolarity of the inner medulla. 

*   **Osmotic Contribution:** Urea contributes about 40% to 50% of the total osmolarity (approximately 500-600 mOsm/L) of the renal medullary interstitium when the kidney is forming a maximally concentrated urine.
*   **Transport Mechanism:** Unlike NaCl, which is actively pumped into the interstitium by the thick ascending limb of Henle, urea is **passively reabsorbed** from the renal tubule, driven by concentration gradients.

### Mechanism of Urea Handling in the Nephron

The handling of urea varies significantly across different segments of the [[nephron]], heavily depending on the presence of [[antidiuretic hormone]] (ADH, or vasopressin).

1.  **Proximal Tubule:** About 50% of filtered urea is passively reabsorbed alongside water.
2.  **Cortical Collecting Duct & Outer Medullary Collecting Duct:** 
    *   In the presence of high ADH, these segments become highly permeable to water but remain **impermeable to urea**.
    *   As water is rapidly reabsorbed into the interstitium, the concentration of urea remaining in the tubular fluid increases dramatically.
3.  **Inner Medullary Collecting Duct (IMCD):** 
    *   Unlike preceding segments, the IMCD is highly permeable to urea, a permeability that is significantly enhanced by ADH.
    *   The highly concentrated urea in the tubular fluid diffuses down its concentration gradient into the [[medullary interstitium]], greatly elevating local osmolarity.

> [!warning] Diagram Alert
> Flowchart showing the nephron with arrows indicating water leaving the cortical collecting duct, urea concentrating in the tubule, and then urea diffusing out of the inner medullary collecting duct into the interstitium.

### Urea Recycling (Recirculation)

Urea recycling is the mechanism by which urea is continuously trapped in the renal medulla, maintaining the hyperosmotic renal medulla necessary for water reabsorption.

1.  **Diffusion into Interstitium:** Under the influence of ADH, urea exits the inner medullary collecting duct into the medullary interstitium.
2.  **Secretion into the Loop:** From the interstitium, urea diffuses into the thin descending limb of Henle and the thin ascending limb of Henle.
3.  **Travel through Distal Segments:** The urea travels up through the thick ascending limb, the [[distal convoluted tubule]], and the cortical collecting duct. These segments are impermeable to urea, so it remains trapped in the lumen.
4.  **Re-entry to IMCD:** The urea returns to the inner medullary collecting duct, where the cycle repeats. 
5.  **Result:** This continuous recirculation traps urea in the inner medulla, multiplying its osmotic effect and acting as a major driving force for water reabsorption from the descending loop and collecting ducts.

### Urea Transporters (UTs)

Urea movement across cell membranes relies on specialized, facilitated diffusion proteins known as urea transporters. 

| Transporter | Location in the Kidney | Primary Function & Regulation |
| :--- | :--- | :--- |
| **UT-A1** | Apical membrane of the Inner Medullary Collecting Duct | Facilitates urea exit from the tubule into the interstitium; **Up-regulated by ADH**. |
| **UT-A2** | Thin descending limb of Henle | Facilitates urea entry from the interstitium back into the tubular fluid (recycling). |
| **UT-A3** | Basolateral membrane of the Inner Medullary Collecting Duct | Works with UT-A1 to transport urea into the interstitium; **Up-regulated by ADH**. |
| **UT-B** | [[Vasa recta]] (descending limbs) & [[Red Cells\|Erythrocytes]] | Prevents urea washout from the medulla; allows urea to enter RBCs to maintain medullary osmotic gradients. |

*Mnemonic to remember Urea Transporter Locations:*
*   **UT-A1 & 3**: **1**nner **3**edullary collecting duct (IMCD).
*   **UT-A2**: Goes **"To"** the Loop (thin descending limb).
*   **UT-B**: Found in the **B**lood (Vasa recta and RBCs).

### Clinical Significance

*   **Dietary Protein Intake:** A high-protein diet yields large amounts of urea as a nitrogenous waste product. Patients on high-protein diets can concentrate their urine much better than those on low-protein diets. Conversely, [[Immunization during illness#Malnutrition|malnutrition]] is associated with low urea production, leading to a depleted medullary interstitial gradient and significant impairment in urine-concentrating ability.
*   **[[Acute renal failure|Renal Failure]]:** In chronic renal disease with a reduced glomerular filtration rate (GFR), plasma urea concentration (measured as Blood Urea Nitrogen, or BUN) increases markedly. This ensures the filtered load of urea matches the body's urea production, returning the total urea excretion rate to normal despite the low GFR.
*   **[[Water diuresis and osmotic diuresis#Osmotic Diuresis|Osmotic Diuresis]]:** If an excess of urea is present in the filtrate beyond the transport capacity, it can act as an osmotically active particle, holding water in the tubule and increasing urine volume.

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
