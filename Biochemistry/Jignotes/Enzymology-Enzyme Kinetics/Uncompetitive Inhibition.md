---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology-Enzyme Kinetics
up: 121
---

# Uncompetitive Inhibition

**Definition and Mechanism**
*   In uncompetitive inhibition, the enzyme inhibitor binds **only** to the enzyme-substrate complex (ES complex). It does not have any affinity for the free [[Enzyme|enzyme]] itself.
*   The inhibitor binds to a distinct allosteric site that is structurally formed or exposed only after the substrate has already bound to the [[active site]] of the enzyme.
*   The binding of the inhibitor yields a non-productive enzyme-substrate-inhibitor complex (ESI complex), which cannot undergo further catalysis to release the product.

**Key Characteristics**
*   **Binding Affinity:** Strictly requires the prior formation of the enzyme-substrate complex.
*   **Structural Analogy:** The inhibitor does not structurally resemble the substrate since it does not compete for the active site.
*   **Reversibility:** It falls under the category of reversible enzyme inhibition.
*   **Prevalence:** This form of inhibition is rare in single-substrate reactions but is much more common in multiple substrate reactions.

**Effect on Enzyme Kinetics**
*   **Maximum Velocity ($V_{max}$):** The apparent $V_{max}$ is **decreased**. The formation of the dead-end ESI complex effectively depletes the pool of functional enzyme, lowering the overall catalytic capacity. Because the inhibitor binds only *after* the substrate has bound, adding more substrate cannot overcome this inhibition.
*   **Michaelis Constant ($K_m$):** The apparent $K_m$ is **decreased**. By binding to the ES complex and forming the ESI complex, the inhibitor shifts the reaction equilibrium toward the formation of more ES complex. This creates an apparent increase in the binding affinity of the enzyme for the substrate, thereby lowering the $K_m$ value.
*   **Overall Effect:** Both $K_m$ and $V_{max}$ are decreased proportionately, keeping the catalytic efficiency slope ($K_m/V_{max}$) constant.

**Lineweaver-Burk Plot (Double Reciprocal Plot)**
*   The Lineweaver-Burk plot for uncompetitive inhibition yields **parallel lines** for reactions performed with and without the inhibitor.
*   **Y-intercept (1/$V_{max}$):** Moves further away from zero (higher up on the y-axis), visually reflecting the decrease in $V_{max}$.
*   **X-intercept (-1/$K_m$):** Moves further away from zero (more negative, shifting to the left on the x-axis), visually reflecting the decrease in $K_m$.
*   **Slope ($K_m$/$V_{max}$):** Remains completely unchanged, which is why the graph displays parallel lines.

> [!warning] Diagram Alert
> A Lineweaver-Burk plot (double reciprocal plot) demonstrating uncompetitive inhibition. It should display parallel lines, with the line representing the presence of the inhibitor shifted upwards (higher y-intercept) and to the left (more negative x-intercept) compared to the uninhibited enzyme line.

**Clinical Example**
*   **[[Phenylalanine]]:** Acts as an uncompetitive inhibitor of the enzyme placental alkaline phosphatase (also known as the Regan isoenzyme). 

**Summary Table of Kinetic Parameters**

| Type of Inhibition | Effect on $V_{max}$ | Effect on $K_m$ | Lineweaver-Burk Plot Pattern |
| :--- | :--- | :--- | :--- |
| **Uncompetitive inhibition** | **Decreased** | **Decreased** | **Parallel lines** |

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
