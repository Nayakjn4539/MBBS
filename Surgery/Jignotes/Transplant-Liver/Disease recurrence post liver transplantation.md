---
status: pending
tags: []
subject: Surgery
topic: Transplant-Liver
up: 455
---

### Disease Recurrence Post Liver Transplantation

Disease recurrence following Orthotopic Liver Transplantation (OLT) is a significant cause of late graft failure and morbidity. The likelihood and severity of recurrence depend heavily on the original etiology of the liver disease. While short-term outcomes are excellent, long-term survival is often compromised by the return of the primary pathology.

---

### 1. Recurrence of Malignancy (Hepatocellular Carcinoma)

Recurrence of [[Hepatocellular Carcinoma]] (HCC) occurs in **8–20%** of cases despite strict selection criteria. The prognosis is generally poor, with a median survival of **7–16 months** after recurrence is diagnosed.

#### Risk Factors for HCC Recurrence
The following factors significantly increase the risk of tumour recurrence in the graft or extra-hepatic sites:
*   **Tumour Burden:** Exceeding the **Milan Criteria** (Single lesion ≤5 cm, or up to 3 lesions ≤3 cm).
*   **Tumour Biology:** Poor tumour differentiation and poor biology.
*   **Vascular Invasion:** Presence of microvascular invasion.
*   **Biomarkers:** High levels of [[Alpha Fetoprotein|Alpha-fetoprotein]] (AFP).
*   **Recipient Factors:** Viral etiology (HBV/HCV) and obesity.
*   **Iatrogenic:** Spillage of cells during preoperative **percutaneous biopsy** of the tumour.
*   **Donor Factors:** Higher donor age and use of DCD (Donation after Circulatory Death) grafts.
*   **Immunosuppression:** High burden of immunosuppression post-transplant (suppresses host anti-tumor immunity).

**Mnemonic for HCC Recurrence Risk: "BIG MASS"**
*   **B**iology (Poor differentiation)
*   **I**nvasion (Microvascular)
*   **G**raft (DCD donors)
*   **M**ilan criteria exceeded
*   **A**FP High
*   **S**pillage (Biopsy)
*   **S**uppression (High immunosuppression)

> [!warning] Diagram Alert
> Chart showing the Milan Criteria vs. UCSF criteria for transplantation eligibility

---

### 2. Recurrence of Viral Hepatitis

#### Hepatitis B Virus (HBV)
*   **Recurrence Rate:** Historically high, but now reported in approximately **10%** of patients.
*   **Prophylaxis:** Recurrence rates have dropped significantly due to standard post-LT prophylaxis protocols combining:
    *   [[Viral Hepatitis B and C\|Hepatitis B Immunoglobulin]] (HBIG)
    *   Nucleos(t)ide analogues (e.g., lamivudine, entecavir, tenofovir).

#### Hepatitis C Virus (HCV)
*   **Pathophysiology:** Recurrence leads to accelerated liver disease and cirrhosis in the graft, reducing both graft and patient survival.
*   **Risk Factors for Severe Recurrence:**
    *   Older donor age.
    *   High burden of immunosuppression (specifically treatment of acute rejection).
    *   HCV Genotype 1.
    *   High viral load at the time of transplant.
*   **Management:** The introduction of **Direct-Acting Antivirals (DAAs)** and protease inhibitors has revolutionized management, significantly reducing the consequences of recurrent HCV infection.

---

### 3. Recurrence of Autoimmune Liver Diseases

Autoimmune conditions frequently recur, potentially requiring re-transplantation.

#### Autoimmune Hepatitis (AIH)
*   **Trigger:** Recurrence is commonly precipitated when **[[Topical and Systemic Corticosteroids|corticosteroids]]** are withdrawn post-transplant.
*   **Prognosis:** Patients usually respond rapidly to the reintroduction of steroids without significant adverse long-term impact.

#### Primary Biliary Cholangitis (PBC) and Primary Sclerosing Cholangitis (PSC)
*   **Incidence:** Can recur in **20%** of patients at 5 years.
*   **Nature:** Some cases may represent *de novo* secondary disease rather than true recurrence.
*   **PSC Specifics:** Recurrence of [[Primary Sclerosing Cholangitis]] is particularly challenging and may lead to graft failure.

---

### 4. Recurrence of Metabolic and Lifestyle Diseases

#### Alcoholic Liver Disease (ALD)
*   **Mechanism:** Recurrence is entirely dependent on the resumption of alcohol consumption by the recipient post-transplant ("recidivism").
*   **Outcome:** Resumption of drinking leads to recurrent ALD and has an overall poor outcome.

#### Non-Alcoholic Fatty Liver Disease (NAFLD)
*   **Mechanism:** Patients often retain the underlying **[[Metabolic Syndrome]]** phenotype. Continued poor dietary habits post-LT lead to steatosis and fibrosis in the new graft.
*   **Outcome:** Can eventually progress to cirrhosis requiring re-transplantation.

---

### 5. Recurrence of Vascular Disorders

#### Budd-Chiari Syndrome
*   **Pathology:** This is a prothrombotic condition causing hepatic vein obstruction.
*   **Recurrence:** The underlying prothrombotic state can cause thrombosis in the transplanted liver.
*   **Outcome:** May require re-transplantation, but generally carries dismal outcomes.

---

### Summary of Recurrence Risks

| Disease Entity | Recurrence Characteristics | Key Management/Prevention |
| :--- | :--- | :--- |
| **Hepatocellular Carcinoma** | 8-20% recurrence; poor survival. Risk increases with tumor size and vascular invasion. | Adhere to Milan Criteria; Avoid biopsy; Minimize immunosuppression. |
| **[[Hepatitis B]]** | ~10% recurrence. | HBIG + Nucleos(t)ide analogues. |
| **[[Hepatitis C]]** | Universal recurrence without treatment; accelerated fibrosis. | Direct-Acting Antivirals (DAAs). |
| **[[Autoimmune Hepatitis]]** | Common upon steroid withdrawal. | Reintroduction of steroids. |
| **Primary Sclerosing Cholangitis** | ~20% at 5 years. | Monitoring; Ursodeoxycholic acid (debated efficacy for recurrence). |
| **[[Alcoholic Liver Disease]]** | Dependent on relapse of alcohol use. | Addiction support/counseling. |
| **[[Budd-Chiari Syndrome]]** | Thrombosis of graft. | Anticoagulation; Hematological management. |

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
