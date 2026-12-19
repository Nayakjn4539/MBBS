---
status: pending
tags: []
subject: Surgery
topic: Transplant-Liver
up: 454
---

# Immunosuppression following Liver Transplant

### Immunological Status of the Liver Allograft

The liver is considered an **immunologically privileged** or **immunoregulatory** organ compared to other solid organs like the kidney or lung.
*   **Lower Rejection Rates:** It demonstrates lower rates of acute and chronic rejection and possesses a unique resistance to antibody-mediated rejection.
*   **Matching Requirements:** Unlike renal transplantation, human leukocyte antigen (HLA) matching and cross-matching are not strictly necessary and do not significantly influence the results.
*   **Mechanism:** This tolerance is attributed to specialized venous endothelial turnover, a high number of extramedullary hematopoietic stem cells, and the liver's ability to produce immunoregulatory substances.

### Phases of Immunosuppression

The immunosuppressive regimen generally consists of two phases: **Induction** (intense early suppression) and **Maintenance** (long-term lower dose suppression).

#### 1. Induction Therapy
This is administered perioperatively to prevent early acute rejection.
*   **Standard Agent:** [[Basiliximab]] (anti-CD25 monoclonal antibody) is commonly used.
*   **High-Risk Patients:** Alemtuzumab (anti-CD52 monoclonal antibody) may be used for induction in patients at high risk of allograft rejection or as part of a steroid-avoidance strategy (e.g., in patients prone to diabetes).

#### 2. Maintenance Therapy
A "Triple Therapy" regimen is standard, though this may be weaned over time. Dosages are adjusted daily based on blood levels and organ function.

**Standard Triple Regimen:**
1.  **Calcineurin Inhibitor (CNI):** Usually [[Tacrolimus]] (preferred) or [[Cyclosporine]].
2.  **Antiproliferative Agent:** Usually Mycophenolic acid (Mycophenolate Mofetil).
3.  **Corticosteroid:** Usually [[Prednisolone]].

**Goal:** The aim is to minimize side effects by reducing doses over time or eventually withdrawing steroids completely.

### Classes of Immunosuppressive Agents

| Drug Class | Examples | Mechanism/Notes | Side Effects |
| :--- | :--- | :--- | :--- |
| **Calcineurin Inhibitors (CNI)** | Tacrolimus, Cyclosporine | Inhibits T-cell activation (IL-2 production). Mainstay of therapy. | **Nephrotoxicity** (acute and chronic), Hypertension, Neurotoxicity (tremors), Hyperkalemia, Diabetes (Tacrolimus), Hirsutism/Gum hypertrophy (Cyclosporine). |
| **Antiproliferatives** | [[Mycophenolate Mofetil]] (MMF), [[Azathioprine]] | Inhibits DNA synthesis in T and B cells. | Bone marrow suppression (Leukopenia, Thrombocytopenia), GI upset (diarrhea). |
| **Corticosteroids** | Prednisolone, Methylprednisolone | Broad anti-inflammatory. Used for induction and acute rejection treatment. | Cushingoid features, Diabetes, Osteoporosis, weight gain, delayed wound healing. |
| **mTOR Inhibitors** | [[Sirolimus]], [[Everolimus]] | Inhibits T-cell proliferation. Used if CNI toxicity occurs (renal sparing). | Poor wound healing, hyperlipidemia, mouth ulcers. |
| **Antibodies** | Basiliximab, Alemtuzumab, Antithymocyte globulin (ATG) | Target specific T-cell surface markers. Used for induction or steroid-resistant rejection. | Cytokine release syndrome, severe opportunistic infections. |

### Allograft Rejection

Despite the liver's privileged status, rejection can occur. It is categorized into three types:

1.  **Hyperacute Rejection:**
    *   Extremely rare in liver transplantation.
    *   Usually due to preformed antibodies (ABO incompatibility).

2.  **Acute Rejection:**
    *   **Timing:** Most common in the first few weeks/months.
    *   **Pathology:** Cellular mediated.
    *   **Diagnosis:** Confirmed by liver biopsy.
    *   **Treatment:** Usually responsive to high-dose **corticosteroids** (Pulse therapy) or increased maintenance immunosuppression. Steroid-resistant cases may require Antithymocyte globulin (ATG) or Muromonab-CD3 (OKT3).

3.  **Chronic Rejection:**
    *   **Timing:** Occurs after 6 months.
    *   **Pathology:** Characterized by **Vanishing Duct Syndrome** (progressive loss of bile ducts) and obliterative arteriopathy.
    *   **Outcome:** Leads to graft failure.
    *   **Treatment:** Often resistant to drug therapy; may require **Retransplantation**.

> [!warning] Diagram Alert
> Flowchart showing the timeline of rejection types: Hyperacute (minutes/hours) -> Acute (weeks/months) -> Chronic (months/years) with associated pathological features

### Post-Transplant Complications Related to Immunosuppression

Chronic immunosuppression increases the recipient's risk for various non-transplant-related conditions.

#### 1. Infections
Prophylaxis is mandatory in the immediate post-transplant period.
*   **Bacterial:** Most common in the 1st month.
*   **Viral:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) is the most common viral infection. Prophylaxis with [[Valganciclovir]] is often used.
*   **Fungal:** *Pneumocystis carinii* (PCP) and *Candida*. Antifungal prophylaxis is standard.

#### 2. Malignancy
*   **Skin Cancer:** [[Squamous cell carcinoma]] is common; surveillance is required.
*   **Post-transplant lymphoproliferative disorder (PTLD):** B-cell proliferation driven by [[Epstein-Barr virus]] (EBV) in the setting of T-cell suppression.
*   **De Novo Tumors:** Increased risk of solid tumors over time.

#### 3. Metabolic and Systemic
*   **Renal Impairment:** CNI-induced nephrotoxicity is a major cause of morbidity.
*   **Metabolic Syndrome:** Diabetes mellitus, hyperlipidemia, and hypertension (exacerbated by steroids and CNIs) increase cardiovascular risk.
*   **Bone Disease:** Osteoporosis and metabolic bone disease.

### Monitoring
*   **Drug Levels:** Daily monitoring of CNI (Tacrolimus/Cyclosporine) trough levels is essential due to their narrow therapeutic index and nephrotoxicity.
*   **Graft Function:** Daily Liver Function Tests (LFTs), coagulation profile (INR), and full blood count.
*   **Surveillance:** Regular Doppler ultrasound to assess vascular patency (Hepatic artery thrombosis is a major complication).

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
