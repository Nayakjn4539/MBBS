---
status: pending
tags: []
subject: Surgery
topic: Transplant-Heart
up: 467
---

# Heart Transplantation

Heart transplantation is considered the gold standard surgical treatment for selected patients with end-stage [[heart failure]] who remain symptomatic despite optimal medical therapy and device management.

### Historical Context
*   **Experimental Phase:** Experimental procedures by Demikhov (1940s) paved the way for modern techniques.
*   **First Xenotransplant:** Performed by Hardy in 1964 using a chimpanzee heart.
*   **First Human Transplant:** Performed by **Christian Barnard** in 1967 in South Africa.
*   **Advancements:** Early mortality was high until the advent of modern [[immunosuppressants]] (e.g., [[Cyclosporine]]).

---

### Indications
Candidates are typically those with severe functional impairment and poor prognosis.
*   **End-stage Heart Failure:** NYHA class III–IV heart failure with Left ventricular ejection fraction (LVEF) <35%.
*   **Cardiomyopathy:** [[Dilated cardiomyopathy]], [[restrictive cardiomyopathy]], or [[hypertrophic cardiomyopathy]].
*   **Ischemic Heart Disease:** Severe coronary artery disease with intractable angina or extensive infarction not amenable to revascularization.
*   **Valvular Heart Disease:** End-stage disease with ventricular dysfunction.
*   **Congenital Heart Disease:** Complex anomalies where corrective surgery is not feasible.
*   **Arrhythmias:** Life-threatening refractory [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].

### Contraindications
Selection is rigorous due to donor organ shortage.
*   **Fixed Pulmonary Hypertension:** High pulmonary vascular resistance can lead to immediate right ventricular failure of the donor heart (which is unaccustomed to high pressures).
*   **Active Infection/Sepsis:** Increases post-transplant mortality.
*   **Active Malignancy:** Generally a contraindication due to immunosuppression risks.
*   **Irreversible Organ Dysfunction:** Significant renal or hepatic failure (unless combined transplant is planned).
*   **Psychosocial Factors:** Poor compliance, active substance abuse, or lack of social support.

---

### Donor Selection and Organ Preservation
Organ retrieval requires coordination to minimize ischemic time.

**Donor Criteria:**
*   **Brainstem Death (DBD):** Most common source. The heart is arrested using cold cardioplegia solutions.
*   **Circulatory Death (DCD):** Recent expansion into using DCD hearts has been facilitated by normothermic regional perfusion.
*   **Compatibility:**
    *   **ABO Compatibility:** Essential.
    *   **Size Matching:** Height and weight ratio between donor and recipient.
    *   **HLA Matching:** Prospective HLA cross-matching is *not* routinely performed due to time constraints, unlike in renal transplantation, but retrospective matching is important.

**Organ Preservation:**
*   **Method:** Cold static storage (ice) or machine perfusion.
*   **Time Limit:** Safe maximum cold ischemia time is **4–6 hours**. Ischemic time >4 hours is a risk factor for mortality.

---

### Operative Technique (Orthotopic Transplantation)

The procedure involves removing the recipient's diseased heart and replacing it with the donor heart in the correct anatomical position.

**Preparation:**
*   **Access:** Median sternotomy.
*   **Cardiopulmonary Bypass (CPB):** Essential. Cannulation of the ascending aorta, Superior Vena Cava (SVC), and Inferior Vena Cava (IVC).
*   **Cooling:** Systemic cooling to approximately 32°C.

> [!warning] Diagram Alert
> Illustration of the orthotopic heart transplantation technique showing the atrial cuffs and vascular anastomoses

**Steps of Implantation:**
The recipient's heart is excised, leaving behind the posterior walls of the atria (or cuffs of the SVC/IVC and pulmonary veins in the bicaval technique).

**Sequence of Anastomosis:**
The standard sequence for sewing the donor heart is,:
1.  **Left Atrium:** Anastomosed first (often the most difficult).
2.  **Right Atrium:** (Or bicaval anastomosis: SVC and IVC separately).
3.  **Pulmonary Artery:** End-to-end anastomosis.
4.  **Aorta:** End-to-end anastomosis.

*Mnemonic for Sequence:* **L**eft **R**ight **P**ulmonary **A**orta (**L**ittle **R**ed **P**umping **A**pparatus).

**Handling:**
*   **Two-hand technique:** When handling the heart, use flat palms and straight fingers to squeeze gently (rate 100/min) if manual massage is needed, to avoid unequal pressure and trauma.
*   **De-airing:** Carbon dioxide is insufflated into the pericardial cavity to reduce the risk of [[air embolism]]. Before releasing the aortic cross-clamp, air must be vented from the heart.

---

### Post-operative Management and Monitoring

**Surveillance:**
*   **Endomyocardial Biopsy:** The gold standard for detecting [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]]. Performed via the internal jugular vein (transjugular route) to obtain tissue from the right ventricular septum.

**Immunosuppression:**
*   **Induction:** Often uses [[Basiliximab]] (anti-CD25) or Antithymocyte globulin.
*   **Maintenance:** Triple therapy is standard:
    1.  **Calcineurin Inhibitor:** [[Tacrolimus]] or Cyclosporine.
    2.  **Antiproliferative Agent:** [[Mycophenolate mofetil]] or [[Azathioprine]].
    3.  **Corticosteroids:** [[Prednisolone]] (tapered over time), .

---

### Complications

| Category | Specific Complications | Notes |
| :--- | :--- | :--- |
| **Early** | **Bleeding** | Due to extensive suture lines and coagulopathy. |
| | **Rejection** | Hyperacute (rare), Acute cellular, or Antibody-mediated. |
| | **Infection** | Bacterial (early), Viral (CMV is common), Fungal. |
| | **Right Ventricular Failure** | Due to pre-existing [[pulmonary hypertension]] in the recipient. |
| **Late** | **Cardiac Allograft Vasculopathy** | A form of accelerated coronary atherosclerosis; major cause of late graft failure. |
| | **Malignancy** | Skin cancers (SCC) and Post-transplant lymphoproliferative disorder (PTLD) due to immunosuppression. |
| | **Renal Impairment** | Nephrotoxicity from Calcineurin inhibitors. |

### Future Perspectives
*   **Xenotransplantation:** Recent breakthroughs using genetically modified pig hearts (knockout pigs lacking swine antigens) to prevent rapid rejection. First pig-to-human transplant performed in 2022.
*   **Mechanical Circulatory Support:** Use of Ventricular Assist Devices (VADs) as a bridge to transplant or destination therapy.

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
