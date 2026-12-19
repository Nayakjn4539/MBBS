---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 460
---

### Postoperative Management of Pancreas Transplantation

The management of a patient following [[pancreas transplantation]] requires meticulous attention to hemodynamic stability, coagulation status, and glucose control. Due to the unique physiology of the transplanted organ and the risks associated with the procedure, patients typically require 24–48 hours of high-dependency or intensive care.

#### 1. Immediate Postoperative Care and Monitoring

**Hemodynamic and General Support**
*   **Setting:** Patients usually require care in a High-Dependency Unit (HDU) or Intensive Care Unit (ICU) for the first 24–48 hours.
*   **Monitoring:** Continuous assessment of vital signs, central venous pressure, and urine output is essential.
*   **Blood Glucose:** Strict monitoring is mandatory.
    *   **Physiological Change:** Insulin secreted by the graft drains directly into the inferior vena cava, entering systemic circulation without passing through the liver (bypassing first-pass metabolism).
    *   **Clinical Effect:** This leads to high systemic insulin levels. Patients may require intravenous glucose supplementation initially to prevent [[Hypoglycemia in neonate|hypoglycemia]].
    *   **Normalization:** This phenomenon typically accommodates within 48 hours.
    *   **Red Flag:** If blood glucose rises above 8 mmol/L, immediate cross-sectional imaging with arterial phase contrast is indicated to rule out graft thrombosis.

**Anticoagulation**
To minimize the risk of graft thrombosis (a leading cause of graft loss), early anticoagulation is indicated for all patients. The goal is to balance preventing thrombosis with the risk of bleeding.

*   **Agents Used:** Intravenous unfractionated heparin, [[dextran]], or epoprostenol.
*   **Monitoring:**
    *   **Prothrombin time (PT):** Traditional monitoring method.
    *   **Thromboelastography (TEG):** Preferred as it provides a real-time, comprehensive view of the clotting cascade and platelet function.
*   **Management:** The infusion rate is adjusted based on TEG or PT results.

---

#### 2. Management of Postoperative Complications

Up to one in three patients may require re-operation during the postoperative period.

| Complication | Pathophysiology & Features | Management |
| :--- | :--- | :--- |
| **Reperfusion Pancreatitis** | Ischemia-reperfusion injury causes an amylase-rich transudate around the pancreas and in the abdomen. | • Drainage of fluid.<br>• Washout and debridement of peripancreatic necrosis if sepsis/inflammation persists. |
| **Graft Thrombosis** | Affects up to 8% of patients. Can lead to early graft loss or β-cell dysfunction. <br>**Signs:** Sudden rise in blood glucose, pain. | • **Partial Thrombus:** Full anticoagulation if thrombus is in distal SMA stump or propagating.<br>• **Complete Thrombosis:** Thrombectomy usually fails; often necessitates graft pancreatectomy. |
| **Hemorrhage** | Result of extensive surgery and anticoagulation requirements. | • Blood transfusion.<br>• Inotropic support.<br>• Surgical exploration for hemostasis if severe. |
| **Anastomotic Leak** | **Duodenal Leak:** Rare but difficult to manage. <br>**Bladder Leak:** If bladder drainage technique was used. | • **Duodenal:** Direct drainage (e.g., Foley catheter in duodenum).<br>• **Severe:** May require surgical revision or graft removal. |

> [!warning] Diagram Alert
> Flowchart showing the algorithm for rising blood glucose >8 mmol/L post-transplant -> CT Angiography -> If Thrombosis confirmed -> Anticoagulation or Surgery

---

#### 3. Immunosuppression Strategy

The regimen typically mirrors that of renal transplantation but requires careful balancing due to the immunogenicity of the pancreas.

*   **Induction Therapy:**
    *   Uses lymphocyte-depleting antibodies such as [[basiliximab]] or alemtuzumab (anti-CD52 monoclonal antibody).
    *   **Anti-thymocyte globulin (ATG)** is also used.
    *   Benefit: Reduces rejection rates but does not necessarily change long-term graft survival.
*   **Maintenance Therapy:**
    *   **Calcineurin Inhibitors (CNI):** Usually [[tacrolimus]].
    *   **Antiproliferative Agents:** Usually [[mycophenolate mofetil]] (MMF).
    *   **Corticosteroids:** [[Prednisolone]].

---

#### 4. Diagnosis of Rejection

Diagnosing rejection in the pancreas is challenging because hyperglycemia is a late sign.

*   **Simultaneous Pancreas-Kidney (SPK):**
    *   The kidney graft acts as a sentinel.
    *   A rise in serum creatinine usually precedes pancreatic dysfunction, allowing early biopsy and treatment.
    *   **Discordant Rejection:** Rare cases where the pancreas rejects but the kidney does not. Difficult to diagnose; relies on imaging (CT angiography) to exclude vascular causes.
*   **Pancreas Transplant Alone (PTA):**
    *   **Bladder-Drained Transplants:** Sequential measurement of urinary amylase is used as a biomarker. A drop in urinary amylase levels may indicate rejection.
    *   **Enteric-Drained Transplants:** Diagnosis is difficult. Cystoscopic duodenal biopsy can be performed but histology is difficult to interpret.
    *   **Imaging:** CT Angiography may show peripancreatic inflammation consistent with rejection.

---

#### 5. Long-term Follow-up and Monitoring

*   **Glycemic Control:** Haemoglobin A1c (HbA1c) is an independent predictor of long-term function.
*   **Biomarkers:**
    *   Fasting [[C-peptide]] levels.
    *   Serum [[insulin]] levels.
    *   Oral glucose tolerance testing (OGTT).
*   **Complications:** Monitor for long-term immunosuppression side effects, including [[urethritis]] or [[cystitis]] (in bladder-drained grafts) due to enzyme activation in urine.

### Mnemonic for Post-op Priorities: **G-P-A-T**
*   **G**lucose (Watch for initial drop, then rise >8mmol/L)
*   **P**ancreatitis (Reperfusion injury management)
*   **A**nticoagulation (TEG/PT monitoring to prevent thrombosis)
*   **T**hrombosis (The major cause of graft loss)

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
