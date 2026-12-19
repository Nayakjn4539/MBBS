---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 459
---
### Surgical Techniques for Pancreas Transplantation

[[Pancreas transplantation]] is a complex surgical procedure primarily aimed at restoring normoglycaemia and achieving freedom from [[Management of Diabetes Mellitus|insulin therapy]] in patients with type 1 diabetes and end-stage renal disease. The surgery involves intricate vascular reconstruction and management of exocrine secretions.

#### 1. Donor Organ Retrieval and Bench Preparation
Before implantation, the donor organ undergoes significant preparation on the "back-table" to ensure viability and technical success.

*   **Retrieval:** The pancreas is typically retrieved en bloc with the liver and separated by the retrieval surgeon. It is harvested with the [[spleen]] and a C-loop of the [[Parts of GI System|duodenum]] attached.
*   **Bench Surgery (Preparation):**
    *   **Spleen Removal:** The splenic vessels are ligated, and the spleen is removed.
    *   **Duodenal Management:** The duodenal segment is shortened, stapled, and the staple lines are buried with sutures to prevent leaks.
    *   **Fat Removal:** Excess fat and omentum are cleared.
    *   **Vascular Reconstruction (The Y-Graft):**
        *   The pancreas has two main arterial supplies: the superior mesenteric artery (SMA) and the splenic artery (SA).
        *   To facilitate a single arterial anastomosis in the recipient, a **Y-graft** is constructed using the donor's iliac vessels (specifically the bifurcation).
        *   The donor internal and external iliac arteries are anastomosed to the pancreas's SMA and SA, leaving the common iliac artery end available for implantation.

> [!warning] Diagram Alert
> Illustration of the Y-graft bench reconstruction showing the donor iliac bifurcation connecting the Superior Mesenteric Artery and Splenic Artery of the pancreas graft.

---

#### 2. Implantation Techniques
The transplantation is usually performed via a midline laparotomy and involves placing the graft intraperitoneally.

**A. Positioning**
*   **Enteric Drainage:** The organ is usually positioned with the head towards the liver and the tail towards the pelvis.
*   **Bladder Drainage:** The organ is positioned with the head facing the pelvis and the tail towards the liver.

**B. Vascular Anastomosis**
1.  **Venous Outflow:**
    *   The donor portal vein (PV) is anastomosed end-to-side to the recipient's inferior vena cava (IVC) or the common iliac vein.
    *   *Physiological Note:* This results in systemic delivery of insulin, bypassing the liver (first-pass metabolism), which may lead to transient hyperinsulinaemia.
2.  **Arterial Inflow:**
    *   The Y-graft (constructed from donor iliac vessels) is anastomosed to the recipient's common iliac artery (usually the right side).

**C. Exocrine Drainage Management**
The handling of pancreatic enzymes (exocrine function) is a critical decision in surgical technique.

| Feature | **Enteric Drainage** (Anastomosis to Bowel) | **Bladder Drainage** (Anastomosis to Bladder) |
| :--- | :--- | :--- |
| **Technique** | Anastomosis of donor duodenum to recipient jejunum. | Anastomosis of donor duodenum to recipient [[urinary bladder]]. |
| **Method** | Side-to-side anastomosis, often utilizing a **Roux-en-Y** limb or simple loop. | Two-layer anastomosis; a Foley catheter is kept for 7-10 days. |
| **Advantages** | More physiological; avoided need for stoma conversion if leaks occur (if Roux-en-Y used). | Allows monitoring of **urinary amylase** as a marker for graft rejection. |
| **Disadvantages** | Rejection is harder to diagnose (no urinary marker). | Complications like metabolic acidosis (loss of bicarbonate), [[urethritis]], [[cystitis]], and reflux pancreatitis. |

**Current Trend:** The majority of surgeons favor the **intraperitoneal approach with enteric drainage**, as the peritoneal cavity can reabsorb fluid from reperfusion pancreatitis.

> [!warning] Diagram Alert
> Comparison drawing of Enteric Drainage (pancreas attached to bowel loops) vs. Bladder Drainage (pancreas attached to the bladder).

---

#### 3. Postoperative Surgical Management

**Anticoagulation**
*   **Rationale:** To minimize the risk of graft thrombosis (occurs in up to 8% of patients), which is a leading cause of early graft loss.
*   **Protocol:** Intravenous unfractionated [[heparin]], dextran, or epoprostenol are used. Monitoring is done via thromboelastography (TEG) or [[Abnormalities of Coagulation|prothrombin time]].

**Management of Complications**
*   **Reperfusion Pancreatitis:** An amylase-rich transudate may collect around the pancreas. If sepsis develops, washout and debridement of peripancreatic necrosis may be required.
*   **Anastomotic Leaks:** particularly from the duodenal stump. May require surgical revision or drainage.
*   **Thrombosis:** Complete thrombosis of the portal vein or arterial inflow usually necessitates graft pancreatectomy.

#### 4. Types of Pancreas Transplants
The surgical technique is adapted based on whether the kidney is also being transplanted.

1.  **Simultaneous Pancreas-Kidney (SPK):** Most common; for Type 1 diabetics with end-stage renal disease.
2.  **Pancreas After Kidney (PAK):** For diabetic patients who have already received a kidney transplant.
3.  **Pancreas Transplant Alone (PTA):** For patients with life-threatening hypoglycaemia complications but without renal failure. *Note:* In PTA, bladder drainage is sometimes preferred to monitor rejection via urinary amylase.

---
### Mnemonic for Vascular Anastomosis
**"VIP Treatment"**
*   **V**enous drainage to
*   **I**VC (Systemic drainage)
*   **P**ortal vein of donor used for connection.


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
