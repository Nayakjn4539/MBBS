---
status: pending
tags: []
subject: Biochemistry
topic: Lipoproteins
up: 409
---

# Lecithin-cholesterol acyltransferase

### Lecithin-cholesterol acyltransferase (LCAT)

Lecithin-cholesterol acyltransferase (also known as PCAT or Phosphatidylcholine-sterol acyltransferase) is a vital extracellular plasma enzyme synthesized by the liver. Once secreted into the systemic circulation, it remains physically associated with High-density lipoprotein particles ([[High Density Lipoprotein|HDL]]) and plays a mandatory role in [[reverse cholesterol transport]].

> [!warning] Diagram Alert
> Biochemical reaction catalyzed by LCAT showing the transfer of a fatty acid from the sn-2 position of phosphatidylcholine to the 3-hydroxyl group of free cholesterol to form a cholesteryl ester and lysolecithin

#### Biochemical Reaction
**LCAT** catalyzes the esterification of free [[cholesterol]] present in blood plasma and on the surface of lipoproteins. 
*   **Substrates:** Free cholesterol + Lecithin ([[Phosphatidylcholine]])
*   **Products:** Cholesteryl ester + Lysolecithin (Lysophosphatidylcholine)
*   **Mechanism:** It transfers a polyunsaturated fatty acid from the sn-2 (carbon-2) position of lecithin directly to the 3-hydroxyl group of free cholesterol.

#### Enzyme Activation
*   **Activator:** [[Apolipoproteins|Apolipoprotein A-I]] (Apo A-I)
*   **Location:** The reaction occurs exclusively in the plasma, specifically on the surface of HDL particles where Apo A-I resides. 
*   *Note on Intracellular vs. Extracellular Esterification:* While LCAT esterifies cholesterol in the *plasma*, the enzyme Acyl-CoA:cholesterol acyltransferase (ACAT) is responsible for esterifying cholesterol *inside* the cells.

#### Role in Lipoprotein Metabolism & Reverse Cholesterol Transport
1.  **Cholesterol Efflux:** Free cholesterol from peripheral tissues and [[macrophages]] is transferred to discoidal, poorly lipidated nascent HDL via the ABCA1 transporter.
2.  **Esterification:** Upon entering the HDL particle, the free cholesterol is immediately esterified by LCAT (activated by Apo A-I).
3.  **Maturation of HDL:** The newly formed cholesteryl esters are highly hydrophobic. They migrate from the hydrophilic surface into the hydrophobic core of the HDL particle. This converts the flat, discoidal nascent HDL into a mature, spherical HDL3 (and eventually HDL2) particle.
4.  **Maintaining the Concentration Gradient:** By constantly converting free cholesterol into sequestered cholesteryl esters, LCAT acts as a "cholesterol trap." This maintains a continuous concentration gradient that allows for the uninterrupted passive and active efflux of free cholesterol from peripheral cells into HDL.
5.  **Transport to Liver:** The cholesteryl esters are then either delivered directly to the liver via the SR-B1 receptor, or transferred to [[Very low density Lipoprotein\|VLDL]] and [[Low Density Lipoprotein|LDL]] particles by [[Cholesteryl ester transfer protein]] (CETP) to eventually be cleared by hepatic LDL receptors.

> **Mnemonic for LCAT Activation:** 
> "**A**po **A**-**I** **A**lways **A**ctivates **LCAT**!" 
> *(Reminds you that Apo A-I is the specific apolipoprotein required for LCAT function).*

#### Clinical Significance: LCAT Deficiency
Genetic defects in the LCAT gene lead to severe disruptions in cholesterol metabolism and lipoprotein structure.

| Feature | Classic LCAT deficiency (Norum disease) | Partial LCAT deficiency (Fish-eye disease) |
| :--- | :--- | :--- |
| **Enzyme Activity** | Complete absence of LCAT activity | Partial deficiency of LCAT activity |
| **Biochemical Profile** | Extremely low [[High Density Lipoprotein\|HDL-C]] and Apo A-I; elevated free cholesterol and lecithin; decreased cholesteryl ester and lysolecithin. | Low HDL-C; decreased esterification specifically on HDL. |
| **Lipoprotein Morphology** | Presence of abnormal discoidal HDL and Lipoprotein X (Lp-X) in plasma. | Abnormal HDL, but no systemic accumulation of Lipoprotein X. |
| **Clinical Presentation** | Progressive corneal opacities, hemolytic anemia, renal insufficiency (progressing to [[Clinical Manifestations of Renal Disease\|End-stage renal disease]]), and premature atherosclerosis. | Corneal opacities (giving the "fish-eye" appearance), but usually **no** hemolytic anemia or [[Acute renal failure\|renal failure]]. |

#### Summary of Key Properties

| Property | Description |
| :--- | :--- |
| **Site of Synthesis** | Liver |
| **Location of Action** | Blood plasma (bound to HDL) |
| **Substrates** | Cholesterol, Phosphatidylcholine |
| **Products** | Cholesteryl ester, Lysophosphatidylcholine |
| **Primary Activator** | Apolipoprotein A-I |
| **Key Physiological Function** | Reverse cholesterol transport, HDL maturation |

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
