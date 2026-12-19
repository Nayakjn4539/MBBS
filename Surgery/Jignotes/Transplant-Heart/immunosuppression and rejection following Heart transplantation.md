---
status: pending
tags: []
subject: Surgery
topic: Transplant-Heart
up: 470
---

### Immunosuppression and Rejection Following Heart Transplantation

[[Heart transplantation]] remains the gold standard surgical treatment for end-stage [[heart failure]]. However, the long-term success of the graft depends heavily on the management of the recipient's immune response to prevent [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] while minimizing the side effects of [[immunosuppression]].

---

### Immunosuppressive Therapy

The goal of immunosuppression is to dampen the immune system sufficiently to prevent the body from attacking the foreign heart, without rendering the patient defenseless against infection or malignancy.

#### 1. Induction Therapy
This is intense immunosuppression administered at the time of transplantation to prevent early acute rejection.
*   **Agents:**
    *   **[[Basiliximab]]:** An anti-CD25 monoclonal antibody (IL-2 receptor antagonist). Often used for standard-risk patients.
    *   **Alemtuzumab:** An anti-CD52 monoclonal antibody. Used for patients at high risk of rejection or in steroid-avoidance strategies.
    *   **Polyclonal antibodies:** Antithymocyte globulin (ATG) may also be used in some protocols.

#### 2. Maintenance Therapy
Long-term suppression is usually achieved via a "triple therapy" regimen.

| Drug Class | Common Agents | Mechanism/Notes |
| :--- | :--- | :--- |
| **Calcineurin inhibitors (CNI)** | **[[Tacrolimus]]**<br>**[[Cyclosporine]]** | The backbone of maintenance therapy. Tacrolimus is generally preferred. They inhibit T-cell activation. |
| **Antiproliferative Agents** | **[[Mycophenolate mofetil]] (MMF)**<br>**[[Azathioprine]]** | Inhibits DNA synthesis, preventing the proliferation of T and B lymphocytes. |
| **Corticosteroids** | **[[Prednisolone]]** | Broad anti-inflammatory and immunosuppressive effects. Doses are usually tapered down over time to minimize side effects (e.g., [[Diabetes Mellitus\|diabetes]], [[osteoporosis]]). |

**mTOR Inhibitors:** Drugs like [[Sirolimus]] or [[Everolimus]] may be used as alternatives or adjuncts, particularly if there is renal toxicity from CNIs or to slow the progression of vasculopathy .

---

### Allograft Rejection

Rejection occurs when the recipient's immune system recognizes the donor heart as foreign. It is classified based on timing and pathophysiology.

#### 1. Hyperacute Rejection
*   **Timing:** Occurs within minutes to hours of transplantation (often on the operating table).
*   **Mechanism:** Caused by preformed antibodies (IgG) against donor antigens (ABO blood group or HLA antigens).
*   **Pathology:** Results in massive intravascular thrombosis and graft necrosis. The organ may appear "dusky" immediately upon reperfusion.
*   **Prevention:** Virtually eliminated by ABO matching and cross-matching prior to surgery.

#### 2. Acute Rejection
*   **Timing:** Most common in the first few weeks to months (highest risk in the first 6 months), .
*   **Types:**
    *   **Cellular Rejection:** T-cell mediated (Type IV hypersensitivity). T-cells infilitrate the myocardium and damage myocytes.
    *   **Antibody-Mediated Rejection (AMR):** B-cell mediated production of antibodies against the graft endothelium.
*   **Clinical Signs:** May present with signs of heart failure, [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]], or be asymptomatic (detected on biopsy).

#### 3. Chronic Rejection
*   **Timing:** Occurs months to years after transplantation.
*   **Manifestation:** In the heart, this primarily manifests as **Cardiac Allograft Vasculopathy (CAV)**.
    *   This is a form of accelerated coronary artery disease affecting the graft vessels.
    *   Unlike typical atherosclerosis, it is diffuse and concentric.
*   **Mechanism:** Complex interplay of immune (antibody and cellular) and non-immune factors (e.g., hyperlipidemia, CMV infection).
*   **Consequence:** Leading cause of late graft failure and mortality.

> [!warning] Diagram Alert
> timeline of transplant rejection showing hyperacute (minutes), acute (weeks/months), and chronic (years) curves

---

### Diagnosis and Monitoring of Rejection

Because the heart cannot be physically palpated like a kidney or liver graft, and biochemical markers (like creatinine for kidneys) are less specific for early rejection, invasive monitoring is the gold standard.

#### Endomyocardial Biopsy
*   **Procedure:** A bioptome is introduced via the **Internal jugular vein** (usually the right side).
*   **Path:** The catheter passes through the Superior Vena Cava $\rightarrow$ Right Atrium $\rightarrow$ into the Right Ventricle.
*   **Sampling:** Tissue samples are taken from the interventricular septum (subendocardial biopsy).
*   **Frequency:** Performed routinely (e.g., weekly initially, then monthly, then annually) to detect rejection before symptoms develop.

---

### Future Perspectives: Xenotransplantation

To address the shortage of human donor organs, research into **Xenotransplantation** (using animal organs) has been revitalized.

*   **Source:** **Transgenic pig hearts** are the primary focus.
*   **Gene Editing:** Modern techniques (e.g., CRISPR) are used to modify the pig genome to prevent rejection:
    *   **Knockout pigs:** Genes responsible for antigens that cause hyperacute rejection (e.g., galactose-alpha-1,3-galactose) are "knocked out".
    *   **Human Genes:** Human genes (e.g., complement regulatory proteins) are added to increase tolerance.
*   **Milestone:** The first pig-to-human heart transplant using these genetic modifications was performed in 2022, demonstrating good early function, though long-term rejection and infection (e.g., porcine retroviruses) remain concerns.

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
