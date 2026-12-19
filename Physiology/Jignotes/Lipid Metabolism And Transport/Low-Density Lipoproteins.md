---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 731
---

# Low-Density Lipoproteins

### Low-Density Lipoproteins (LDL)

**Overview and Function**
Low-Density Lipoproteins (LDL) are specialized lipid-protein complexes that function primarily to deliver [[cholesterol]] to various tissues throughout the body. The target tissues that heavily rely on this cholesterol delivery include:
*   **Proliferating cells:** Require cholesterol to synthesize and construct new [[Cell Membrane|cell membranes]].
*   **Steroidogenic cells:** Utilize cholesterol as the obligate precursor to synthesize [[steroid hormones]].
*   **Hepatocytes:** Rely on cholesterol for the continuous production of bile.

> [!warning] Diagram Alert
> Flowchart showing the conversion of VLDL to IDL to LDL via lipoprotein lipase and hepatic lipase, ending with LDL receptor-mediated cellular uptake

**Formation of LDL**
LDL does not emerge directly from the liver but is the final metabolic remnant of very-low-density lipoproteins (VLDL) processing in the bloodstream. 
1.  **VLDL:** Secreted by the liver, highly rich in [[triglycerides]] (TG). Digested by [[lipoprotein lipase]] (LPL) in peripheral tissues.
2.  **Intermediate-density lipoprotein (IDL):** A transient remnant formed after LPL removes a significant portion of TG from VLDL.
3.  **LDL Formation:** Approximately half of the circulating IDL undergoes further digestion by a hepatocyte-specific enzyme known as hepatic lipase. Hepatic lipase extracts most of the remaining triglycerides, forming the final product: the LDL particle.

**Composition and Structural Features**

| Feature | Characteristic Description |
| :--- | :--- |
| **Lipid Content** | Triglyceride-poor, highly cholesterol-rich. |
| **Physical Nature** | Small and highly dense particles. |
| **Primary Apolipoprotein** | Contains exclusively [[Apolipoproteins\|ApoB100]]. |

*Key Concept:* During the conversion from IDL to LDL, the ApoE protein completely dissociates from the particle. 

**Receptor-Mediated Uptake**
LDL particles are safely imported into their target cells via the [[High Density Lipoprotein|LDL receptor]]. 
*   **Ligand Specificity:** Because LDL loses ApoE during its formation, it can only be removed from the bloodstream by receptors that specifically recognize and bind its remaining apolipoprotein, ApoB100.
*   **Clearance Site:** While peripheral cells take up LDL, the major site of LDL uptake and clearance in the body is the liver.

**Clinical Significance**
*   **Atherogenesis:** Because they are small, dense, and packed with cholesterol, LDL particles are potentially very atherogenic, particularly in the face of endothelial damage.
*   **LDL Receptor Dysfunction:** The loss or decrease of functional LDL receptors prevents the proper clearance of LDL from the blood. This leads to significant clinical consequences, characterized by the toxic accumulation of LDL in the circulation and premature [[atherosclerosis]].

*Mnemonic for LDL Characteristics:*
**LDL** = **L**eaves **D**amage **L**ong-term OR **L**ethal **D**ense **L**ipids (Reminds you that it is the cholesterol-rich, small, dense particle that is highly atherogenic if not cleared properly by the liver).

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
