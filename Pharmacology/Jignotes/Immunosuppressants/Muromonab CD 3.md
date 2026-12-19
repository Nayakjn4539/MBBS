---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1336
---
# Muromonab CD 3

### Classification and Overview
**Muromonab-CD3** (also known as **OKT3**) is a potent immunosuppressant drug. It is a purely murine (mouse-derived) monoclonal antibody belonging to the IgG2a class. It was the first monoclonal antibody approved for clinical use in humans, primarily utilized to prevent and treat acute [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] in solid organ transplantation. 

---

### Mechanism of Action
Muromonab-CD3 specifically targets the immune system by crippling the function of [[T lymphocytes]].

*   **Target Specificity:** It binds specifically to the epsilon chain of the **CD3 glycoprotein complex** located on the surface of mature [[T Cells|T-cells]].
*   **Receptor Internalization:** The CD3 complex is structurally adjacent to and essential for the function of the **T-cell receptor (TCR)**. Binding of the antibody causes steric hindrance and rapid internalization (down-regulation) of the TCR-CD3 complex from the cell surface.
*   **T-cell Depletion and Inactivation:** Without a functional TCR, the T-cells become "blind" to foreign antigens and cannot become activated. The antibody also induces [[apoptosis]] and [[Phagocytosis|phagocytosis]] of the targeted T-cells by the reticuloendothelial system, leading to a profound, rapid depletion of circulating T lymphocytes. 

> [!warning] Diagram Alert
> Illustration showing a T-cell membrane with the TCR-CD3 complex, demonstrating Muromonab-CD3 binding to the CD3 epsilon chain, leading to receptor internalization and subsequent T-cell apoptosis.

---

### Clinical Uses
Because of its profound and rapid [[immunosuppression]], its use is reserved for severe or refractory cases.

*   **Acute Allograft Rejection:** It is highly effective for reversing acute, steroid-resistant rejection in renal transplantation, hepatic transplantation, and cardiac transplantation.
*   **Depletion Protocols:** Historically used as an induction agent to deplete T-cells immediately prior to or during transplant surgery.
*   *Clinical Note:* Due to its severe adverse effect profile and the development of safer chimeric or humanized [[monoclonal antibodies]] and [[polyclonal antibodies]] (like Anti-thymocyte globulin), the clinical use of Muromonab-CD3 has become largely obsolete in modern practice.

---

### Adverse Effects
The side effect profile of Muromonab-CD3 is significant and can be life-threatening, largely stemming from the initial massive activation of T-cells before they are depleted.

| Adverse Effect Category | Specific Clinical Manifestations |
| :--- | :--- |
| **Cytokine Release Syndrome (CRS)** | Occurs after the 1st or 2nd dose due to transient widespread T-cell activation causing massive release of [[Cytokines\|cytokines]] (like Tumor Necrosis Factor-alpha, Interleukin-2, and Interferon-gamma). Presents as high [[fever]], rigors, chills, nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease\|diarrhea]]. |
| **Cardiopulmonary Complications** | Severe [[Hemodynamic Pulmonary Edema\|pulmonary edema]], bronchospasm, [[Postural Hypotension\|hypotension]], and potentially fatal cardiovascular collapse (often secondary to severe CRS). |
| **Immunological Complications** | Profound immunosuppression significantly increases the risk of severe [[AIDS#Opportunistic Infections\|opportunistic infections]] (e.g., [[Cytomegalovirus#Cytomegalovirus\|Cytomegalovirus]], [[Herpes simplex virus]], [[HIV  AIDS\|Pneumocystis jirovecii]]) and malignancies like Post-transplant lymphoproliferative disorder (PTLD). |
| **Immunogenicity** | Being a murine (mouse) protein, the human body develops **Human Anti-Mouse Antibodies (HAMA)** against it. This neutralizes the drug's efficacy upon subsequent exposures and can trigger [[anaphylaxis]]. |
| **Neurological Effects** | Aseptic meningitis, [[Urea Cycle\|encephalopathy]], [[seizures]], and severe headache. |

---

### Contraindications
*   **Fluid Overload or Uncompensated [[Heart Failure]]:** Absolute contraindication due to the high risk of fatal pulmonary edema triggered by Cytokine Release Syndrome. Patients must be strictly evaluated for hypervolemia before the first dose.
*   **Previous Exposure:** Development of high titers of Human Anti-Mouse Antibodies (HAMA) from prior treatments renders the drug ineffective and highly allergenic.
*   **Pregnancy:** Risk of fetal harm and profound fetal immunosuppression.
*   **Uncontrolled Infections:** Active systemic infections must be treated before administration.

---

### Easy to Remember Mnemonic
Remember the key features of Muromonab-CD3 using **OKT3**:

*   **O** - **O**rgan transplant rejection (Acute, steroid-resistant cases)
*   **K** - **K**ills/depletes circulating **T-cells**
*   **T** - **T**errible side effect: **Cytokine Release Syndrome** (Requires pre-medication with [[glucocorticoids]], [[acetaminophen]], and antihistamines)
*   **3** - Targets the **CD3 receptor** complex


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
