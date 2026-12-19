---
status: pending
tags: []
subject: Biochemistry
topic: Enzymology General Concepts
up: 102
---
# Fischer's template

### Fischer's Template Theory (Lock and Key Model)

**Core Principles**
Proposed by Emil Fischer in 1890, the **Lock and Key Model** (also known as the **Rigid Template Model**) was the first major theory used to explain the mechanism of enzyme-substrate complex formation. 
*   **Rigid Conformation:** The theory postulates that the [[Enzyme|enzyme]] possesses a rigid, pre-shaped [[active site]].
*   **Strict Complementarity:** The three-dimensional structure of the active site is exactly complementary to the geometric shape of its specific substrate. 
*   **Lock and Key Analogy:** The physical interaction is likened to a lock and its key. The enzyme acts as the "lock" and the substrate acts as the "key". Just as a specific lock can only be opened by its own specific key, an enzyme only accommodates a perfectly matching substrate.
*   **Pre-existing Shape:** The active site exists in its proper, functional conformation even in the complete absence of the substrate.

> [!warning] Diagram Alert
> Illustration showing a rigid, uniquely shaped enzyme active site (lock) perfectly accommodating a complementary-shaped substrate (key) to form an enzyme-substrate complex

**Strengths of the Model**
*   It successfully explains the fundamental concept of **[[enzyme specificity]]**.
*   It clearly illustrates why non-matching biological molecules cannot bind to the active site to initiate catalysis.

**Limitations and Drawbacks**
Despite its historical significance, the model is largely considered insufficient for modern biochemistry due to its inability to explain complex enzymatic behaviors:
*   **Lack of Flexibility:** It falsely assumes that enzymes have a rigid structure, completely failing to account for the dynamic, flexible nature of protein conformations during enzymatic reactions.
*   **Fails to Explain Allosteric Regulation:** The rigid template concept cannot explain how [[Mechanism of Drug Action - Receptors#Allosteric Modulators|allosteric modulators]] (activators or inhibitors) change the catalytic activity of an enzyme, which inherently requires the enzyme to change its shape.
*   **Ignores Transition State:** It does not explain how the active site stabilizes the transition state or distorts the substrate to lower the activation energy, a phenomenon that is far better explained by modern models.

**Comparison with Alternative Theories**

| Feature | Fischer's Template Theory (Lock and Key) | [[Koshland's Induced Fit Theory]] |
| :--- | :--- | :--- |
| **Active Site Nature** | Rigid, static, and pre-shaped | Flexible, dynamic, and adaptable |
| **Substrate Binding** | Exact complementary fit exists prior to interaction | Substrate binding induces a structural conformational change in the enzyme |
| **Allosteric Regulation** | Fails to explain allosteric modulation | Successfully explains allosteric effects and dynamic structural changes |

**Mnemonic**
To easily remember the characteristics of Fischer's theory, think of: **"Fischer's Fixed Fit"**
*   **Fischer** = The scientist 
*   **Fixed** = The active site is rigid and inflexible (like a lock)
*   **Fit** = The substrate has a perfect complementary shape (like a key)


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
