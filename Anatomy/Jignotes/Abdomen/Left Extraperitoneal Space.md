---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 596
---

# Left Extraperitoneal Space

The **left extraperitoneal space** is a clinically significant potential space located in the upper abdomen, strictly outside (posterior to) the parietal [[peritoneum]]. It is part of the extraperitoneal subphrenic spaces and acts as a common anatomical site for localized fluid or pus accumulation.

#### Location and Anatomical Relations
Unlike the true intraperitoneal subphrenic spaces, the extraperitoneal spaces are not enclosed by peritoneal folds in the same manner. The left extraperitoneal space is highly localized and maintains the following key anatomical relations:
*   **Anterior Relation:** It lies immediately posterior to the parietal peritoneum of the posterior abdominal wall.
*   **Posterior Relations:** It lies directly anterior to the left suprarenal gland (adrenal gland) and the superior pole of the left kidney. 

> [!warning] Diagram Alert
> Sagittal or cross-sectional view of the left upper abdomen showing the left extraperitoneal space in relation to the left kidney, left suprarenal gland, and parietal peritoneum

#### Clinical Anatomy
*   **Fluid Accumulation:** Because it is a defined potential space outside the peritoneal cavity, it serves as a natural reservoir where fluids (such as blood or inflammatory exudate) can accumulate without entering the greater sac.
*   **Perinephric Abscess:** The most common clinical presentation involving this space is the formation of a perinephric abscess. Infections originating from the left kidney (such as severe pyelonephritis) or the left suprarenal gland can easily spread into this space, leading to localized abscess formation.

#### Comparison of Extraperitoneal Subphrenic Spaces
To understand its context within the upper abdomen, it is helpful to compare the left extraperitoneal space with its right-sided counterpart:

| Feature | Left Extraperitoneal Space | Right Extraperitoneal Space |
| :--- | :--- | :--- |
| **Location** | Left upper posterior abdomen | Right upper posterior abdomen (Bare area of the liver) |
| **Key Relations** | Anterior to the left suprarenal gland and upper pole of the left kidney | Between the bare area of the liver and the diaphragm; bounded by superior and inferior layers of the coronary ligament |
| **Clinical Significance** | Site for left perinephric abscess | Site for hepatic/liver abscess spreading into the extraperitoneal plane |

#### Mnemonic
To easily remember the structures related to the left extraperitoneal space, use the mnemonic **"Extra Space Left for Super Kids"**:
*   **Extra Space Left** = **Left Extra**peritoneal **Space**
*   **Super** = **Super**ior pole of the left kidney and **Supra**renal gland
*   **Kids** = **Kid**ney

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
