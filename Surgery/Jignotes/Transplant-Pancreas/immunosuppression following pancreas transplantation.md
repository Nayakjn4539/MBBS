---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 461
---

### Immunosuppression Following Pancreas Transplantation

Successful [[pancreas transplantation]] requires a delicate balance between preventing [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] and minimizing the risks associated with long-term [[immunosuppression]]. Unlike kidney or liver transplantation, monitoring for rejection in the pancreas is notoriously difficult due to the lack of sensitive biomarkers.

#### 1. Principles of Immunotherapy
The goals of the regimen are to restore normoglycaemia, achieve insulin independence, and prevent the progression of diabetic complications while managing the immune response against the foreign tissue.

*   **Necessity:** Immunosuppression is required for both solid organ pancreas transplant and islet cell transplant to prevent rejection.
*   **Risk/Benefit Analysis:** The significant morbidity and mortality associated with the procedure and the complications of long-term immunosuppression must be weighed against the potential benefits prior to listing a patient.

#### 2. Therapeutic Regimens
While protocols vary by center, the general approach mirrors that of renal transplantation, particularly because many pancreas transplants are performed as **Simultaneous Pancreas-Kidney (SPK)** procedures.

**A. Induction Therapy**
*   **Purpose:** To reduce the risk of acute rejection in the immediate post-operative period.
*   **Agents:**
    *   **Lymphocyte-depleting antibodies:** Such as alemtuzumab (anti-CD52) or Anti-thymocyte globulin (ATG).
    *   **Efficacy:** The use of these agents has reduced rejection rates, though they have not significantly changed overall graft and patient survival statistics.
    *   **IL-2 Receptor Antagonists:** [[Basiliximab]] (anti-CD25) is used in renal protocols and may be applicable here, often followed by maintenance therapy.

**B. Maintenance Therapy**
A multidrug regimen is typically employed to target different pathways of the immune response:
*   **Calcineurin Inhibitors (CNIs):** Usually [[tacrolimus]].
*   **Antiproliferative Agents:** Commonly mycophenolic acid or [[mycophenolate mofetil]].
*   **Corticosteroids:** [[Prednisolone]] is standard, though alemtuzumab induction allows for steroid-avoidance strategies in some high-risk patients (e.g., those at risk of post-transplant diabetes, though less relevant if the pancreas is working).
*   **mTOR Inhibitors:** Agents like [[sirolimus]] may be used as alternatives or adjuncts.

#### 3. Monitoring for Graft Rejection
Diagnosing rejection in the pancreas is the major limiting factor in management.

**A. Challenges in Diagnosis**
*   **No Biomarker:** There is an absence of a reliable serum biomarker for early rejection.
*   **Late Indicator:** Blood glucose monitoring is reassuring for the patient, but once glucose levels rise, the rejection process is usually advanced and often too late to reverse.
*   **Other Markers:**
    *   **HbA1c:** An independent predictor of long-term graft function.
    *   **Amylase/Lipase:** Serum levels are often unreliable indicators of rejection.

**B. Surrogate Markers in SPK**
*   **Serum Creatinine:** In Simultaneous Pancreas-Kidney (SPK) transplants, the kidney acts as a sentinel organ. A rise in serum creatinine usually indicates rejection of the kidney, and it is assumed the pancreas is rejecting simultaneously.
*   **Discordant Rejection:** This is a well-recognized event where the pancreas rejects but the kidney does not (or vice versa). Diagnosis is extremely difficult and relies on high clinical suspicion and imaging to exclude vascular complications.

**C. Monitoring in Pancreas Transplant Alone (PTA)**
In the absence of a kidney graft to act as a sentinel, alternative monitoring methods are required, often dictated by the surgical drainage technique used (Enteric vs. Bladder drainage).

| Drainage Type | Monitoring Technique | Mechanism |
| :--- | :--- | :--- |
| **Bladder Drainage** | **Urinary Amylase** | Exocrine secretions drain into the bladder. A *reduction* in urinary amylase levels may indicate rejection. |
| **Enteric Drainage** | **Cystoscopic Duodenal Biopsy** | Can be performed to obtain tissue, but histology is difficult to interpret; the presence of [[lymphocytes]] does not necessarily indicate rejection. |
| **General** | **Imaging** | Computed tomography angiography (CT) may show peripancreatic inflammation consistent with rejection, serving as an indication for rescue therapy. |

#### 4. Post-operative Management and Complications
Immunosuppressed patients require careful management of surgical and medical complications.

*   **Anticoagulation:** Essential to minimize graft thrombosis (affecting up to 8% of patients). Protocols vary but may include intravenous unfractionated heparin, [[dextran]], or epoprostenol.
*   **Reperfusion Pancreatitis:** A common sequel to implantation caused by ischemia-reperfusion injury. It results in an amylase-rich transudate and may require drainage or washout.
*   **Metabolic Monitoring:** Close monitoring of blood glucose, HbA1c, and oral glucose tolerance testing is required to assess organ dysfunction.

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
