---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 458
---

# pancrea donation and Preservation

# Pancreas Donation and Preservation

### 1. Introduction to Pancreas Transplantation
[[Pancreas Transplantation]] is primarily performed to restore normoglycaemia and insulin independence in patients with **Type 1 Diabetes Mellitus**, often in conjunction with [[Clinical Manifestations of Renal Disease|End-Stage Renal Disease]] (ESRD). While not immediately life-saving like heart or liver transplants, it significantly improves quality of life and halts diabetic complications.

### 2. Organ Donation Sources
The availability of suitable organs is a major limiting factor. Only approximately **50%** of pancreases retrieved with the intention of transplantation are actually used, a much higher discard rate than for livers or kidneys.

**Types of Donors:**

*   **Donation after Brainstem Death (DBD):**
    *   Constitutes **75%** of all pancreas donors.
    *   Organs are perfused with oxygenated blood until the moment of retrieval, resulting in better graft quality.
*   **Donation after Circulatory Death (DCD):**
    *   Constitutes **25%** of donors.
    *   Associated with a period of warm ischemia before retrieval, potentially increasing the risk of graft dysfunction.

### 3. Organ Retrieval (Procurement)
Retrieval is a standardized procedure performed by dedicated abdominal organ retrieval teams. The pancreas is highly susceptible to mechanical and ischemic injury.

*   **En Bloc Retrieval:** The [[Pancreas]] is usually retrieved **en bloc** (together) with the Liver to minimize handling and vascular injury.
*   **Separation:** The retrieval surgeon separates the organs on the back table.
*   **Vascular Requirements:**
    *   **Venous:** At least **10 mm** of the Portal Vein must be preserved.
    *   **Arterial:** Adequate lengths of the Splenic Artery and Superior Mesenteric Artery (SMA) are required for reconstruction.
*   **Additional Tissue:** The **bifurcation of the donor Iliac Vessels** (Common, Internal, and External Iliac arteries) must be retrieved with the pancreas to facilitate vascular reconstruction (Y-graft).

> [!warning] Diagram Alert
> Illustration of en bloc retrieval of liver and pancreas, showing the vascular anatomy of the celiac axis and superior mesenteric artery

### 4. Organ Preservation
Effective preservation is critical to prevent **ischaemia-reperfusion injury** and **[[Acute Pancreatitis|Pancreatitis]]** upon implantation.

#### Methods of Preservation
| Method | Status | Details |
| :--- | :--- | :--- |
| **Static Cold Storage (SCS)** | **Gold Standard** | The organ is flushed with cold preservation solution and packed in crushed ice. This remains the standard method. |
| **Machine Perfusion** | Research/Emerging | Used in kidney/liver, but not yet standard for pancreas due to risks of edema and endothelial damage. Research is ongoing to improve preservation and assessment. |

#### Preservation Solution
The most commonly used fluid is the **University of Wisconsin (UW) Solution**. It is injected into the aorta and portal vein.

**Constituents and Functions of UW Solution:**
*   **Hydroxyethyl Starch (HES):** A colloid that prevents cell swelling.
*   **Lactobionic Acid (as Lactone):** Impermeant anion to prevent cellular edema.
*   **[[Adenosine]]:** Precursor for ATP resynthesis.
*   **Allopurinol:** Inhibits free radical generation (xanthine oxidase inhibitor).
*   **[[Glutathione]]:** Antioxidant.

*   **Effects:** Flushes out blood (preventing thrombosis), cools the organ (reducing metabolic demand), and stabilizes cell membranes.

**Cold Ischemia Time:**
*   The safe maximum cold ischemia time for a pancreas is **10-18 hours**. However, shorter times are preferred to reduce the risk of graft thrombosis and pancreatitis.

### 5. Bench Surgery (Preparation for Implant)
Once retrieved, the pancreas requires meticulous "back table" preparation before it can be transplanted into the recipient. This is a crucial step to minimize post-operative bleeding and complications.

**Key Steps in Preparation:**
1.  **Splenectomy:** The [[Spleen]], retrieved attached to the pancreas, is removed, and the splenic vessels are ligated.
2.  **Duodenal Management:** The segment of the Duodenum attached to the pancreas is shortened and stapled. The staple lines are buried with sutures to prevent leaks.
3.  **Trimming:** Excess fat and Omentum are removed. The Inferior Mesenteric Vein is ligated.
4.  **Vascular Reconstruction (The Y-Graft):**
    *   The donor pancreas has two arterial inflows: the **Splenic Artery** and the **Superior Mesenteric Artery (SMA)**.
    *   To allow for a single arterial anastomosis in the recipient, a **Y-graft** is constructed using the donor's **Iliac Arteries**.
    *   The internal and external iliac branches of the Y-graft are anastomosed to the Splenic Artery and SMA of the pancreas.
    *   The **Common Iliac Artery** end of the graft is then used to connect to the recipient's arterial system.

> [!warning] Diagram Alert
> Line drawing of the Bench Surgery Y-Graft construction. Show the donor Iliac bifurcation (upside down Y) connecting to the Splenic Artery and SMA of the pancreas graft

### Mnemonics
**Components of UW Solution:**
**H-A-L-A-G** (Like a flag)
*   **H**ydroxyethyl starch
*   **A**denosine
*   **L**actobionic acid
*   **A**llopurinol
*   **G**lutathione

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
