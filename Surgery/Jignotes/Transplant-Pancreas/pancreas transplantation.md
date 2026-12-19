---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 457
---

# Pancreas Transplantation

Pancreas transplantation is a complex surgical procedure primarily aimed at restoring normoglycemia and halting the progression of diabetic complications in patients with [[Type 1 Diabetes Mellitus]] (T1DM). Unlike liver or heart transplants, it is not immediately life-saving but significantly improves quality of life and life expectancy.

### Indications and Patient Selection

The primary goal is freedom from [[Management of Diabetes Mellitus|insulin therapy]]. Candidates undergo rigorous assessment to ensure cardiovascular and surgical fitness.

**Primary Indications:**
*   **Type 1 Diabetes with End-Stage Renal Disease (ESRD):** The most common indication.
*   **Brittle Diabetes:** Patients with preserved renal function but life-threatening complications, such as:
    *   Hypoglycemia unawareness.
    *   Recurrent [[diabetic ketoacidosis]].
    *   Failure of exogenous insulin to control glucose levels.

**Preoperative Assessment:**
*   **Cardiac Evaluation:** Essential due to high risk of occult [[ischemic heart disease]] in diabetics. Angiography or stress echocardiography is often required.
*   **BMI:** Most centers have a cut-off (e.g., <30–32 kg/m²) as obesity increases surgical morbidity.
*   **Vascular Assessment:** Evaluation of iliac vessels for anastomosis suitability.

### Types of Pancreas Transplant

There are three main categories based on the recipient's renal status:

| Type | Abbreviation | Description | Outcomes |
| :--- | :--- | :--- | :--- |
| **Simultaneous Pancreas-Kidney** | **SPK** | Performed in diabetic patients with ESRD. Both organs usually come from the same deceased donor. | Best survival rates; kidney rejection serves as a sentinel for pancreas rejection. |
| **Pancreas After Kidney** | **PAK** | Performed in diabetic patients who previously received a living donor kidney transplant. | Good outcomes, but requires two separate major surgeries. |
| **Pancreas Transplant Alone** | **PTA** | Performed in diabetic patients with adequate renal function but severe metabolic complications. | Immunological monitoring is most difficult here (no sentinel kidney). |

### Organ Retrieval and Preservation

*   **Donor Source:** Majority (75%) are from Donation after Brainstem Death (DBD); 25% from Donation after Circulatory Death (DCD).
*   **Organ Quality:** The pancreas is fragile and susceptible to manipulation injury. High donor BMI or age (>50) often leads to organ discard.
*   **Preservation:** University of Wisconsin (UW) solution is the gold standard for cold storage.
*   **Cold Ischemia Time:** Ideally kept short; safe maximum is generally **10–18 hours**.

### Surgical Technique

The operation involves bench preparation followed by implantation.

**1. Bench Preparation (The Y-Graft)**
The donor pancreas is retrieved with the [[Parts of GI System|duodenum]] and spleen. The spleen is removed on the back table. A crucial step is vascular reconstruction because the pancreas has a dual blood supply (Superior Mesenteric Artery and Splenic Artery).
*   **Y-Graft Construction:** A "Y" shaped vascular graft is created using the donor's iliac arteries. The limbs of the Y are anastomosed to the donor SMA and Splenic Artery, creating a single common inflow channel (the end of the donor Common Iliac Artery) for anastomosis to the recipient.

> [!warning] Diagram Alert
> Illustration of the Y-graft construction showing donor iliac bifurcation anastomosed to the splenic artery and SMA of the pancreas graft

**2. Implantation**
The graft is usually placed intraperitoneally in the right or left iliac fossa.

*   **Arterial Anastomosis:** The donor Y-graft is anastomosed to the recipient's Common Iliac Artery or External Iliac Artery.
*   **Venous Drainage:**
    *   **Systemic Drainage (Standard):** Donor Portal Vein is anastomosed to the recipient Inferior Vena Cava (IVC) or iliac vein. This bypasses the liver, leading to peripheral hyperinsulinemia initially.
    *   **Portal Drainage:** Venous drainage into the recipient Superior Mesenteric Vein. More physiologic (insulin goes to liver first) but technically harder.
*   **Exocrine Drainage (Handling Pancreatic Juices):**
    *   **Enteric Drainage (Standard):** Donor duodenum is anastomosed to the recipient's jejunum or ileum (side-to-side or Roux-en-Y). Physiologically preferred.
    *   **Bladder Drainage:** Donor duodenum anastomosed to the urinary bladder.
        *   *Advantage:* Allows monitoring of **Urinary Amylase** as a marker for rejection.
        *   *Disadvantage:* Causes loss of bicarbonate (metabolic acidosis), [[cystitis]], urethritis, and reflux pancreatitis.

> [!warning] Diagram Alert
> Flowchart comparing Enteric vs. Bladder drainage techniques

### Postoperative Management

**1. Anticoagulation**
*   **Rationale:** The pancreas is a low-flow organ prone to thrombosis. Thrombosis accounts for a significant number of early graft losses.
*   **Protocol:** Low molecular weight heparin or unfractionated heparin is started early to prevent graft thrombosis.

**2. Glycemic Control**
*   Patients may require transient glucose support initially due to high circulating insulin levels (drainage into IVC bypasses first-pass hepatic metabolism).
*   Hyperglycemia (>8 mmol/L) post-transplant warrants immediate imaging to rule out thrombosis.

**3. Immunosuppression**
*   **Induction:** T-cell depleting agents (e.g., Alemtuzumab or Anti-thymocyte globulin) or IL-2 receptor antagonists ([[Basiliximab]]).
*   **Maintenance:** Triple therapy typically including [[Tacrolimus]] (calcineurin inhibitor), [[Mycophenolate Mofetil]] (antiproliferative), and [[Prednisolone]] (steroid).

### Complications

**Surgical Complications (High Morbidity)**
*   **Graft Thrombosis (8%):** Major cause of early graft loss. Usually requires transplant pancreatectomy.
*   **Reperfusion Pancreatitis:** Common. Causes "graft tenderness" and elevated serum amylase.
*   **Anastomotic Leak:** From the duodenal stump. Can lead to intra-abdominal sepsis.
*   **Bleeding:** Often from the vascular reconstruction sites or raw surface of the pancreas.

**Medical/Immunological Complications**
*   **Rejection:**
    *   *SPK:* Kidney rejection (rise in creatinine) is an early marker ("Sentinel Kidney").
    *   *PTA:* Difficult to diagnose early. Serum amylase/lipase are late markers. **Urinary amylase** drops during rejection in bladder-drained grafts. Gold standard is **biopsy** (cystoscopic or percutaneous).
*   **Metabolic:** [[Metabolic acidosis]] and dehydration (common in bladder-drained grafts due to bicarbonate loss).

### Outcomes
*   Successful transplant results in insulin independence and stabilization of diabetic retinopathy and neuropathy.
*   SPK offers a survival advantage compared to kidney transplant alone for diabetic nephropathy.
*   Major limiting factors are donor shortage and surgical morbidity.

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
