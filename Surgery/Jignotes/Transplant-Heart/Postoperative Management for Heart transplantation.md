---
status: pending
tags: []
subject: Surgery
topic: Transplant-Heart
up: 469
---

# Postoperative Management for Heart Transplantation

The management of a patient following [[Heart Transplantation]] is a complex, multidisciplinary process that balances the restoration of hemodynamic stability with the suppression of the immune system to prevent graft rejection, while simultaneously monitoring for infections and drug toxicity.

### 1. Immediate Postoperative Care (ICU Phase)

The immediate phase focuses on hemodynamic stabilization and weaning from mechanical support.

**A. Hemodynamic Monitoring**
*   **Target:** Maintenance of adequate cardiac output and tissue perfusion.
*   **Physiology of the Transplanted Heart:**
    *   The donor heart is **denervated**. It does not respond to autonomic nervous system inputs (vagus nerve).
    *   **Sinus Tachycardia:** The resting heart rate is faster (90–110 bpm) due to loss of vagal tone.
    *   **Drug Response:** Drugs like **Atropine** (which blocks vagal tone) are **ineffective** for treating bradycardia. Isoproterenol or direct pacing is required.
    *   **Reliance on Catecholamines:** The heart relies on circulating [[Catecholamines]] rather than neural input to increase heart rate and contractility during stress or exercise.

**B. Ventilation and Fluid Management**
*   **Ventilation:** Patients remain intubated post-surgery until hemodynamically stable, awake, and showing satisfactory blood gas parameters. Early extubation is the goal to prevent pneumonia.
*   **Fluid Balance:** Strict input/output monitoring is essential.
*   **Drainage:** Mediastinal and pleural chest tubes are monitored for hemorrhage.

> [!warning] Diagram Alert
> Chart showing the physiology of a denervated heart vs. a normal heart, highlighting the lack of vagal input

---

### 2. Immunosuppression Strategy

Effective [[Immunosuppression]] is critical to prevent the recipient's immune system from attacking the allograft. Regimens generally consist of induction followed by maintenance therapy.

**A. Induction Therapy**
*   Used perioperatively to provide intense immunosuppression.
*   **Agents:** [[Basiliximab]] (anti-CD25 monoclonal antibody) or Antithymocyte Globulin (ATG).
*   **Purpose:** Delays the need for high-dose calcineurin inhibitors immediately post-op, sparing renal function (calcineurin-sparing strategy).

**B. Maintenance Therapy (Triple Regimen)**
Standard maintenance usually involves a combination of three drug classes to target different steps of the immune response:

| Drug Class | Examples | Mechanism/Notes |
| :--- | :--- | :--- |
| **Calcineurin Inhibitors (CNI)** | **[[Tacrolimus]]**, Ciclosporin | Cornerstone of therapy. Blocks T-cell activation. **Side effects:** Nephrotoxicity, hypertension, tremor. |
| **Antiproliferative Agents** | **[[Mycophenolate Mofetil]]** (MMF), Azathioprine | Inhibits purine synthesis, preventing lymphocyte proliferation. |
| **Corticosteroids** | **[[Prednisolone]]** | Anti-inflammatory. Doses are tapered down over time to minimize metabolic side effects. |

---

### 3. Surveillance for Rejection

Rejection surveillance is crucial because the denervated heart may not manifest classic angina pain during ischemia or rejection.

**A. Endomyocardial Biopsy (Gold Standard)**
*   **Procedure:** A bioptome is inserted via the right Internal Jugular Vein under fluoroscopic or echocardiographic guidance.
*   **Target:** Samples are taken from the right ventricular septum.
*   **Frequency:** Performed frequently in the first few months (e.g., weekly, then bi-weekly), then spaced out (e.g., annually) or if clinical signs of rejection appear.
*   **Grading:** Rejection is graded based on histological findings (lymphocytic infiltration and myocyte damage).

**B. Non-Invasive Monitoring**
*   **Echocardiography:** Assesses ventricular function and wall thickness.
*   **Clinical Signs:** Since chest pain is absent, rejection may present as:
    *   Fatigue/Malaise.
    *   Low-grade fever.
    *   Dyspnea.
    *   Signs of [[Heart Failure]] (edema, hypotension).

---

### 4. Postoperative Complications

Complications are the major cause of morbidity and mortality. They are categorized by timeline and etiology.

#### A. Rejection
1.  **Hyperacute Rejection:** Immediate (minutes/hours). Due to pre-formed antibodies (ABO incompatibility). Rare with proper cross-matching. Causes thrombosis and graft necrosis.
2.  **Acute Rejection:** Occurs within weeks to months. Can be **Cellular** (T-cell mediated) or **Antibody-Mediated (Humoral)**. Treated with pulsed steroids or anti-lymphocyte therapy.
3.  **Chronic Rejection (Cardiac Allograft Vasculopathy - CAV):**
    *   This is an accelerated form of coronary artery disease affecting the graft.
    *   **Pathology:** Diffuse concentric narrowing of coronary arteries (unlike focal plaques in standard atherosclerosis).
    *   **Presentation:** Silent MI (painless due to denervation), heart failure, or sudden death.
    *   **Management:** Re-transplantation is often the only definitive treatment.

#### B. Infection
Due to heavy immunosuppression, patients are at risk for opportunistic infections.
*   **Bacterial:** Pneumonia, wound infections, line sepsis.
*   **Viral:** [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) is a major threat. Prophylaxis with [[Valganciclovir]] is standard.
*   **Fungal:** *Candida*, *Aspergillus*.
*   **Protozoal:** *[[HIV  AIDS\|Pneumocystis jirovecii]]*. Prophylaxis with Antimicrobials (Septrin) is standard.

#### C. Malignancy
Long-term immunosuppression increases the risk of cancers.
*   **Post-Transplant Lymphoproliferative Disease (PTLD):** Associated with Epstein-Barr Virus (EBV). Ranges from benign hyperplasia to aggressive [[Lymphoma]].
*   **Skin Cancers:** Squamous cell and Basal cell carcinomas.

#### D. Drug Toxicity
*   **Nephrotoxicity:** Chronic use of Calcineurin inhibitors (Tacrolimus/Ciclosporin) leads to renal dysfunction in many heart transplant recipients.
*   **Metabolic:** Steroids and CNIs cause diabetes mellitus, hyperlipidemia, and hypertension.

---

### Summary of Long-Term Care

*   **Routine Biopsies:** To detect silent rejection.
*   **Coronary Angiography:** Annual surveillance for Cardiac Allograft Vasculopathy (CAV).
*   **Infection Prophylaxis:** Strict adherence to antimicrobial prophylaxis protocols.
*   **Malignancy Screening:** Regular dermatological reviews and cancer screening.

**Mnemonic for Complications: "RAMP"**
*   **R**ejection (Acute/Chronic/CAV)
*   **A**rrhythmias (Denervation issues)
*   **M**alignancy (PTLD, Skin)
*   **P**roblems with Kidneys (Nephrotoxicity from drugs)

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
