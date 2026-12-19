---
status: pending
tags: []
subject: Surgery
topic: Transplant-Pancreas
up: 456
---

# Indications and patient selection for Pancreas transplant

# Indications and Patient Selection for [[Pancreas Transplantation]]

## **Overview and Goals**
Pancreas transplantation is a life-changing procedure primarily aimed at restoring **normoglycemia** and achieving **freedom from insulin therapy**. While not an immediately life-saving procedure (unlike heart or liver transplants), it significantly improves both **quality of life** and **life expectancy**. The procedure is most commonly performed for patients with **Type 1 Diabetes Mellitus**.

**Primary Goals:**
*   Restore physiological glucose control (normoglycemia).
*   Independence from exogenous [[insulin]].
*   Limit or halt the progression of secondary diabetic complications (neuropathy, retinopathy, nephropathy).

---

## **Types of Pancreas Transplants**
The choice of procedure depends largely on the patient's renal function:

| Type | Description | Primary Indication |
| :--- | :--- | :--- |
| **Simultaneous Pancreas-Kidney (SPK)** | Both organs transplanted from the same deceased donor during the same surgery. | **Type 1 Diabetes** with **End-Stage Renal Disease (ESRD)**. This provides the best long-term survival advantage compared to kidney transplant alone. |
| **Pancreas Transplant Alone (PTA)** | Only the pancreas is transplanted. | **Type 1 Diabetes** with **preserved renal function** but severe metabolic complications (e.g., hypoglycemic unawareness). |
| **Pancreas After Kidney (PAK)** | Pancreas transplanted following a successful previous kidney transplant (usually from a living donor). | Patients who have already received a kidney and wish to correct diabetes subsequently. |

---

## **Indications for Transplantation**

### **1. Simultaneous Pancreas-Kidney (SPK)**
This is the most common form of pancreas transplantation.
*   **Target Group:** Patients with **Type 1 Diabetes** and **End-Stage Renal Disease (ESRD)**.
*   **Rationale:** Diabetic nephropathy is a common complication. SPK addresses both kidney failure and the underlying diabetes, protecting the new kidney from diabetic recurrence.

### **2. Pancreas Transplant Alone (PTA)**
This is reserved for patients with Type 1 Diabetes who do **not** have renal failure but suffer from life-threatening metabolic instability.
**Key Indications:**
*   **Severe Hypoglycemic Unawareness:** A total lack of warning signs before blood glucose drops dangerously low.
*   **Frequent, Severe Hypoglycemia:** Episodes requiring third-party assistance to treat.
*   **Metabolic Instability:** "Brittle diabetes" that cannot be managed despite optimal medical therapy.
*   **Incapacitating Problems:** Clinical or emotional problems with exogenous insulin therapy that are incapacitating.
*   **Failure of Insulin Management:** Inability to prevent acute complications despite best efforts.

> [!warning] Diagram Alert
> Flowchart showing the decision tree for SPK vs. PTA based on renal function (GFR) and hypoglycemic awareness status

---

## **Patient Selection and Preoperative Assessment**
Due to the significant morbidity associated with the surgery and long-term [[immunosuppression]], rigorous assessment is vital to ensure benefits outweigh risks.

### **1. Cardiovascular Assessment**
Patients with long-standing diabetes often have significant, sometimes occult, [[Cardiovascular Diseases|cardiovascular disease]] (CVD).
*   **Screening:**
    *   **Anaesthetic review** is mandatory.
    *   **Echocardiogram** to assess structural heart integrity.
    *   **Dynamic Imaging:** Myocardial perfusion scan or **dobutamine stress echocardiogram** to detect inducible ischemia.
*   **Intervention:** If occult **[[Atherosclerosis|Ischaemic Heart Disease]]** is found, angiography and revascularization (angioplasty or bypass) may be required *before* listing for transplant.

### **2. Surgical Fitness and Body Habitus**
*   **Body Mass Index (BMI):** Obesity increases surgical risk. Most centers have a strict BMI cut-off, typically **<30–32 kg/m²**.
*   **Vascular Anatomy:** The iliac vessels must be suitable for anastomosis (usually assessed via imaging if vascular disease is suspected).

### **3. Assessment of Diabetic Complications**
Existing complications must be evaluated as they impact surgical strategy and outcomes:
*   **[[Diabetic Retinopathy]]:** Severe retinopathy is a risk because post-transplant **anticoagulation** can cause retinal hemorrhage and blindness.
*   **Diabetic Gastropathy:** Severe gastroparesis can complicate post-op nutrition and absorption of immunosuppressants. A **feeding jejunostomy** might be required at the time of surgery.
*   **Sensory Neuropathy & Foot Ulcers:** Must be managed to prevent infection and sepsis.
*   **Autonomic Neuropathy:** Can lead to postural hypotension and bladder dysfunction.

### **4. Psychosocial Assessment**
*   Patients must be psychologically prepared for major surgery and a lifetime of immunosuppression.
*   Evaluation of social support systems is crucial.

---

## **Contraindications**
While specific contraindications can vary by center, general exclusions include:
*   **Severe, uncorrectable Cardiovascular Disease:** Prohibitive operative risk.
*   **Malignancy:** Recent history of cancer (usually requires a disease-free interval).
*   **Active Infection:** Systemic sepsis is an absolute contraindication.
*   **Severe Obesity:** BMI >32 kg/m² is often a barrier due to technical difficulty and wound complications.
*   **Non-compliance:** Inability to adhere to complex medical regimens.

---

### **Summary Table: Selection Criteria**

| Parameter | Criteria for Acceptance | Caution / Evaluation |
| :--- | :--- | :--- |
| **Diabetes Type** | Primarily Type 1 | Highly selected Type 2 |
| **Renal Function** | ESRD (for SPK) or Normal (for PTA) | Moderate dysfunction (requires careful decision on SPK vs PTA) |
| **Cardiovascular** | No inducible ischemia | Occult IHD requires revascularization first |
| **BMI** | < 30–32 kg/m² | > 32 kg/m² (technical difficulty) |
| **Hypoglycemia** | Unawareness / Severe episodes | Managed well with insulin (Transplant may not be needed) |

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
