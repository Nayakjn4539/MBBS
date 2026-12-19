---
status: pending
tags: []
subject: Surgery
topic: Transplant-Kidney
up: 447
---


# Lung Transplantation: Indications and Patient Selection

### **General Principles of Patient Selection**

The primary goal of [[lung transplantation]] is to provide a survival benefit or a significant improvement in the quality of life for patients with end-stage lung disease who have exhausted all medical and non-transplant surgical therapies.

**Core Selection Criteria:**
*   **Irreversible Disease:** The patient must have severe, progressive, and irreversible pulmonary parenchymal disease or pulmonary vascular disease.
*   **Life Expectancy:** The predicted life expectancy without transplantation is generally limited (often cited as < 2-3 years), and the patient falls into a functional class (e.g., NYHA Class III or NYHA Class IV) that severely limits daily activities.
*   **Age Limits:** While center-specific, general guidelines suggest:
    *   **Heart-Lung Transplant:** Generally < 55 years of age.
    *   **Single/Double Lung Transplant:** Generally < 65 years of age.
*   **Ambulatory Status:** Patients should ideally be ambulatory and capable of participating in a vigorous rehabilitation program.

---

### **Specific Indications for Lung Transplantation**

The most common diseases requiring lung transplantation are categorized based on the underlying pathology.

#### **1. Obstructive Lung Diseases**
*   **Chronic Obstructive Pulmonary Disease ([[Chronic Bronchitis|COPD]]) / [[Emphysema]]:** This is the most common indication for lung transplantation worldwide.
*   **[[Alpha 1 antitrypsin|Alpha-1 antitrypsin deficiency]]:** A genetic cause of early-onset emphysema.

#### **2. Suppurative and Septic Lung Diseases**
*   **[[Cystic Fibrosis]] (CF):** Requires replacement of both lungs (bilateral sequential lung transplant) to prevent cross-contamination from a remaining infected native lung to the new graft.
*   **[[Bronchiectasis]]:** Non-CF bronchiectasis that is diffuse and refractory to medical management.

#### **3. Restrictive / Interstitial Lung Diseases**
*   **Interstitial Lung Disease (ILD):** Includes [[Idiopathic Pulmonary Fibrosis]] (IPF) and [[Sarcoidosis]].
*   **Prognosis:** Patients with IPF often have a more precipitous decline than those with COPD, necessitating earlier listing.

#### **4. Pulmonary Vascular Diseases**
*   **[[Pulmonary Hypertension]] (PH):** Primary or secondary (e.g., chronic thromboembolic pulmonary hypertension).
*   **[[Heart Disease in Pregnancy#Eisenmenger Syndrome|Eisenmenger Syndrome]]:** Typically requires combined heart-lung transplantation due to the irreparable cardiac defects associated with the pulmonary hypertension.

---

### **Procedure Selection Based on Pathology**

The choice between single lung, double lung, or heart-lung transplantation depends on the specific disease process and anatomical considerations.

| Disease Category | Preferred Procedure | Rationale |
| :--- | :--- | :--- |
| **Cystic Fibrosis / Bronchiectasis** | **Double Lung Transplantation** | Leaving a native lung acts as a reservoir for infection (sepsis), which can infect the allograft. |
| **COPD / Emphysema** | **Single or Double Lung** | Single lung is often sufficient, but double lung provides better functional reserve. |
| **Interstitial Lung Disease** | **Single or Double Lung** | Single lung is technically easier; double lung is preferred in younger patients. |
| **Pulmonary Hypertension** | **Double Lung** | Double lung prevents ventilation-perfusion mismatch; single lung causes all cardiac output to flow through the low-resistance graft, causing edema. |
| **Eisenmenger Syndrome** | **Heart-Lung Transplantation** | Correction of both the irreversible lung vascular disease and the congenital cardiac defect. |

> [!warning] Diagram Alert
> flowchart showing the decision tree for single vs. double vs. heart-lung transplant based on the diseases listed in the table above

---

### **Contraindications to Transplantation**

Careful screening is required to ensure the donated organ is not wasted on a recipient with little chance of success.

#### **Absolute Contraindications**
*   **Active Malignancy:** History of malignancy within the last 2-5 years (depending on tumor type) is generally a contraindication due to the risk of recurrence under [[immunosuppression]].
*   **Major Organ Dysfunction:** Significant irreversible dysfunction of the liver, kidneys, or [[heart]] (unless a combined organ transplant is planned).
*   **Active Infection:** Uncontrolled systemic infection or sepsis (e.g., HIV, Hepatitis B/C with active replication, though criteria are evolving).
*   **Substance Abuse:** Ongoing addiction to tobacco, alcohol, or narcotics. Smoking cessation (often verified by serum cotinine) is mandatory.
*   **Chest Wall Deformity:** Severe deformity may make the surgical implantation of the graft mechanically impossible.

#### **Relative Contraindications**
*   **Poor Nutritional Status:** Severe cachexia or morbid obesity.
*   **Osteoporosis:** Symptomatic osteoporosis is a risk due to post-transplant steroid use.
*   **Psychosocial Instability:** Inability to comply with complex post-transplant medical regimens.
*   **Ventilator Dependency:** Patients on invasive mechanical ventilation have significantly lower survival rates post-transplant.

---

### **Preoperative Assessment and "The Window"**

The "Transplant Window" refers to the period when the patient is sick enough to need a transplant but well enough to survive the surgery and rehabilitation.

*   **Pulmonary Function Tests (PFTs):** To objectively assess the severity of airflow limitation or restriction.
*   **Cardiac Evaluation:** Coronary angiography to rule out coronary artery disease; Echocardiography to assess right ventricular function.
*   **Infection Screening:** Sputum cultures (crucial in Cystic Fibrosis to rule out pan-resistant organisms like *Burkholderia cepacia*), viral serologies (CMV, EBV, HIV).
*   **Imaging:** HRCT of the chest to evaluate lung parenchyma and pleural space issues.

### **Mnemonic for Indications**
**"C-CLIP"**
*   **C**ystic Fibrosis
*   **C**OPD
*   **L**ung Fibrosis (ILD)
*   **I**diopathic Pulmonary Hypertension
*   **P**rimary ciliary dyskinesia / Bronchiectasis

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
