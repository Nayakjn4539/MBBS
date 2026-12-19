---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 459
---

# Lipoxins

### General Characteristics of Lipoxins

Lipoxins (LXs) represent a distinct class of linear [[eicosanoids]] that are derived from [[arachidonic acid]]. They belong to the broader family of lipid mediators alongside prostaglandins, [[thromboxanes]], and [[leukotrienes]]. 
*   **Chemical Structure:** They are characterized by the presence of four conjugated double bonds, making them conjugated tetraenes. 
*   **Cellular Origin:** They are primarily produced by [[Functions of Blood|leukocytes]] (white blood cells).
*   **Precursor Molecules:** Like other linear eicosanoids, they are derived from hydroperoxyeicosatetraenoic acids (HPETEs).

> [!warning] Diagram Alert
> Flowchart demonstrating the derivation of eicosanoids from arachidonic acid, branching into the cyclooxygenase pathway for prostaglandins and the lipoxygenase pathway for leukotrienes and lipoxins

### Biosynthesis of Lipoxins

The formation of lipoxins occurs via the [[lipoxygenase pathway]], distinguishing them from the [[cyclooxygenase pathway]] that generates prostaglandins and thromboxanes. 
*   **Enzymatic Action:** Their synthesis requires the sequential and combined action of multiple lipoxygenase enzymes. Specifically, they are formed by the sequential actions of 5-lipoxygenase and 15-lipoxygenase on arachidonic acid. 
*   **Oxygenation:** These enzymes act together to introduce multiple oxygen atoms into the arachidonic acid molecule to generate the final lipoxin structure.

### Major Types and Variants

Several types of lipoxins have been identified in the human body, ranging from Lipoxin A4 (LXA4) to Lipoxin E4 (LXE4). 
*   **Lipoxin A4 (LXA4):** This is the most common and most widely studied variety of lipoxin.
*   **Lipoxin B4 (LXB4):** Another major biologically active variant.

### Biological Functions and Clinical Significance

Unlike most other eicosanoids (such as leukotrienes and classical prostaglandins) which predominantly mediate pro-inflammatory responses, lipoxins are unique because they possess potent anti-inflammatory properties. 

**Key Physiologic Roles:**
1.  **Resolution of Inflammation:** They act as counter-regulatory compounds (often termed chalones) that actively decrease the immune response and resolve inflammation.
2.  **Vascular Regulation:** They exhibit vasoactive functions and immunoregulatory functions.
3.  **Inhibition of Angiogenesis:** Both LXA4 and LXB4 inhibit [[angiogenesis]] (the formation of new blood vessels).
4.  **Pulmonary Function:** They promote the clearance of [[Hemodynamic Pulmonary Edema|pulmonary edema]] (fluid accumulation in the lungs).
5.  **Tissue Protection:** They provide cellular protection against reperfusion injury (tissue damage caused when blood supply returns to tissue after a period of ischemia).

### Comparison of Linear Eicosanoids

| Feature | Leukotrienes | Lipoxins |
| :--- | :--- | :--- |
| **Origin** | Arachidonic acid via lipoxygenase pathway | Arachidonic acid via lipoxygenase pathway |
| **Structural characteristic** | Conjugated trienes (3 conjugated double bonds) | Conjugated tetraenes (4 conjugated double bonds) |
| **Primary Immune Effect** | Pro-inflammatory (e.g., mediates [[anaphylaxis]], bronchoconstriction) | Anti-inflammatory (resolves inflammation, limits immune response) |

**Mnemonic to remember Lipoxin functions:**
Think: **LIPOXINS** put a **LIP** on inflammation!
*   **L** = **L**eukocyte derived
*   **I** = **I**nhibits angiogenesis and Immune response
*   **P** = **P**ulmonary edema clearance & **P**rotection against reperfusion injury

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
