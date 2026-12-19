---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 80
Date: 2026-06-15
Time: 12:11
video link:
---
# Fate of Thrombus

Once a thrombus (blood clot) forms within an intact blood vessel, it can undergo one of several evolutionary pathways. The ultimate outcome depends on the balance between coagulation pathways, the fibrinolytic system, and the hemodynamic forces of the surrounding blood flow.

> [!warning] Diagram Alert
> flowchart showing the sequence of events in the evolution and fate of a thrombus

The four major pathways for the evolution of a thrombus are:

#### 1. Propagation

- **Definition:** The `thrombus` enlarges through the progressive and continuous accumulation of [[platelets]] and [[Coagulation Cascade)|fibrin]].
- **Direction of Growth:**
  - **Arterial thrombi:** Tend to grow in a retrograde direction (against the flow of blood).
  - **Venous thrombi:** Extend in the direction of blood flow.
  - _Note:_ Both effectively propagate toward the [[heart]].
- **Clinical Consequence:** The propagating portion (or "tail") of the `thrombus` is often poorly attached to the underlying [[Mechanisms maintining Fluidity of Blood|endothelium]], making it highly unstable and prone to fragmentation. This increases the risk of complete vascular occlusion or detachment.

#### 2. Embolization

- **Definition:** Part or all of the thrombus dislodges from the vessel wall and is transported by the bloodstream to distant sites in the vasculature.
- **Venous Thrombi:** Typically embolize to the [[Anantomical development of lungs|lungs]], resulting in a [[Pulmonary Embolism   (Concept chapter Lung)\|pulmonary embolism]].
- **Arterial Thrombi:** Most originate from intracardiac mural thrombi and travel through the systemic circulation, commonly lodging in the lower extremities (75%), the brain (10%), or other visceral organs like the [[spleen]] and kidneys.
- **Clinical Consequence:** Embolization often leads to acute tissue [[Acute Limb ischemia|ischemia]] and [[infarction]] at the site of eventual lodging.

#### 3. Resolution (Dissolution)

- **Definition:** The rapid shrinkage and complete clearance of a recent thrombus by the body's natural fibrinolytic system.
- **Mechanism:** Tissue plasminogen activator (tPA) converts plasminogen into active Fibrinolytics. Plasmin then cleavesfibrinand [[fibrinogen]], effectively dissolving the clot.
- **Time Sensitivity:** This process is highly effective for newly formed thrombi. However, older thrombi undergo extensive restructuring and develop cross-linked fibrin, making them highly resistant to [[fibrinolysis]].

#### 4. Organization and Recanalization

- **Definition:** A healing response in which older, unresolved thrombi are transformed into vascularized connective tissue.
- **Mechanism of Organization:** The `thrombus` is invaded by endothelial cells, smooth muscle cells, and [[Scleroderma|fibroblasts]]. [[Macrophages]] digest the older fibrin and cellular debris.
- **Mechanism of Recanalization:** Over time, the ingrowing endothelial cells form new capillary channels coursing through the organized `thrombus`. These channels may eventually fuse to re-establish the continuity of the original vessel lumen, allowing limited `blood flow` to resume.
- **Long-term Result:** The thrombus becomes incorporated into the vessel wall, occasionally leaving behind a small fibrous lump or web.

---

### Summary of Thrombus Fates

| Fate Pathway                      | Key Mechanism                                 | Typical Clinical Outcome                                              |
| :-------------------------------- | :-------------------------------------------- | :-------------------------------------------------------------------- |
| **Propagation**                   | Accretion of platelets and fibrin             | Vessel occlusion; increased risk of fragmentation                     |
| **Embolization**                  | Detachment of the `thrombus`                  | Pulmonary embolism or systemic infarction                             |
| **Resolution**                    | Fibrinolytic degradation by plasmin           | Complete clearance; restoration of normal anatomy                     |
| **Organization & Recanalization** | Ingrowth of fibroblasts and endothelial cells | Permanent incorporation into vessel wall; partial blood flow restored |

---

**💡 Mnemonic to remember the fates of a thrombus:**
**P**oor **E**dgar **R**equires **O**xygen

- **P**ropagation
- **E**mbolization
- **R**esolution
- **O**rganization (and Recanalization)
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
