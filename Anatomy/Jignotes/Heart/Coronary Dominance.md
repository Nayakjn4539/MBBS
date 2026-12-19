---
status: pending
tags: []
subject: Anatomy
topic: Heart
up: 528
---
# Coronary Dominance

**Definition**
Coronary dominance (or cardiac dominance) is anatomically determined by the specific coronary artery that gives origin to the posterior interventricular artery (also known as the posterior descending artery). The dominant artery is responsible for supplying the diaphragmatic (inferior) surface of the heart, the posterior one-third of the interventricular septum, and the AV node. 

> [!warning] Diagram Alert
> schematic representation of right, left, and balanced coronary dominance showing the origin of the posterior interventricular artery

### Types of Coronary Dominance
There are three main patterns of blood supply to the posterior aspect of the heart:

**1. Right Dominance (Most Common)**
*   The posterior interventricular artery arises from the [[right coronary artery]] (RCA).
*   The RCA travels in the atrioventricular groove to reach the crux of the heart, where it gives off the posterior interventricular branch to descend in the posterior interventricular groove. 
*   This is the normal and most frequent anatomical pattern.

**2. Left Dominance**
*   This pattern is observed in approximately 10% of hearts.
*   The right coronary artery is unusually small and is unable to provide the posterior interventricular branch.
*   Instead, the circumflex artery (a terminal branch of the [[left coronary artery]]) reaches the crux of the heart and provides the posterior interventricular branch.
*   In left dominant hearts, the left coronary artery is also responsible for supplying blood to the AV node.

**3. Balanced Type (Codominance)**
*   The blood supply to the posterior diaphragmatic surface of the heart is shared.
*   The posterior interventricular artery arises from *both* the right coronary artery and the circumflex branch of the left coronary artery.

### Anatomical Summary of Dominance

| Type of Dominance | Origin of Posterior Interventricular Artery | Artery Supplying the AV Node | Prevalence |
| :--- | :--- | :--- | :--- |
| **Right Dominant** | Right Coronary Artery (RCA) | RCA | Majority of individuals |
| **Left Dominant** | Circumflex Artery (from LCA) | Circumflex Artery | ~10% of individuals |
| **Balanced (Codominant)** | Both RCA and Circumflex Artery | Shared / Variable | Less common |

### Clinical Anatomy and Significance
*   **Vulnerability in Left Dominance:** In a left-dominant heart, a blockage or thrombosis in the main stem of the left coronary artery is exceptionally dangerous. Because the left coronary artery in these individuals supplies the entire left ventricle, the anterior part of the right ventricle, the entire interventricular septum, and the vital conducting tissues (AV node), an infarction here has a very poor prognosis and often leads to sudden death.
*   **AV Nodal Blocks:** The dominant artery generally gives off the AV nodal artery. Therefore, an inferior wall myocardial infarction (which typically involves the dominant RCA) is frequently associated with atrioventricular conduction blocks.

**Mnemonic for Coronary Dominance:**
Remember **PDA**:
**P**osterior **D**escending **A**rtery **P**oints to the **D**ominant **A**rtery! 

---
---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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
