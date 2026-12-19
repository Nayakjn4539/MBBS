---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 195
---

# Coronavirus Disease in neonates

### **Epidemiology and Transmission**
*   **Causative Agent:** [[COVID-19|SARS-CoV-2]].
*   **Prevalence:** Infection in children and neonates is assumed to be less frequent than in adults.
*   **Transmission Risk:** The disease is highly infectious. Healthcare providers must use recommended infection prevention measures, including hand washing and the use of personal protective equipment (PPE), when taking a history, during clinical examinations, and while providing treatment to sick infants and children to protect themselves and prevent cross-transmission.

### **Clinical Features**
Children and neonates infected with COVID-19 often experience a mild form of the illness or may be completely asymptomatic (almost one-half of the pediatric cases).

*   **Common Symptoms:**
    *   Fever with cough is the most common presentation.
    *   Runny nose, sneezing, nasal obstruction, and sore throat.
    *   Sudden loss of smell (anosmia) and taste (ageusia), which is similar to adult presentations (typically reported by older children).
*   **Severe Signs:**
    *   Symptoms of severe pneumonia.
    *   Hypoxemia with an SpO2 < 92%.
*   **Differential Diagnosis:** The clinical presentation strongly mimics [[influenza]], [[streptococcal pharyngitis]], and [[allergic rhinitis]].

### **Criteria for Suspicion**
Suspect COVID-19 in a neonate or child if any of the following are present:
*   History of contact with COVID-19 patients during the last 14 days.
*   Fever and cough of less than 10 days’ duration accompanied by signs of severe pneumonia or SpO2 < 92%.
*   Sudden loss of smell or taste.

### **Complications: Multisystem Inflammatory Syndrome in Children (MIS-C)**
A severe systemic hyperinflammation and shock syndrome can occur in children following exposure to COVID-19, well characterized as Multisystem inflammatory syndrome in children (MIS-C).

#### **Cardiovascular Manifestations of MIS-C**
*   Ventricular dysfunction (often with reduced ejection fraction).
*   Coronary artery dilation and giant coronary artery aneurysm.
*   Rhythm disorders, including complete heart block and sinus node dysfunction.
*   Thrombotic complications.
*   Profound hypotension and multiorgan dysfunction due to concurrent vasoplegia and cardiogenic shock.

> *Mnemonic for MIS-C Cardiac Features: **VD-CRT***
> * **V**entricular dysfunction
> * **D**ilation of coronary arteries
> * **C**omplete heart block
> * **R**hythm disorders
> * **T**hrombotic complications

### **Diagnosis and Investigations**

> [!warning] Diagram Alert
> flowchart for the diagnostic testing and biomarker evaluation of a child with suspected COVID-19 and MIS-C

#### **Virological Testing**
| Test Type | Modalities | Description |
| :--- | :--- | :--- |
| **Preferred Test** | Reverse transcriptase – Polymerase chain reaction ([[Dengue\|RT-PCR]]) | Tests for SARS-CoV-2 RNA; remains the gold standard. |
| **Alternative Tests** | CBNATT / TrueNat | Used as valid diagnostic alternatives in place of RT-PCR. |

#### **Laboratory Markers**
*   **Hematology:** Viral infections like COVID-19 are important causes of [[leukopenia]].
*   **Inflammatory Markers (in MIS-C):** Elevated [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP), procalcitonin (PCT), ESR (ESR), ferritin, and IL-6.
*   **Coagulation Profile (in MIS-C):** Altered profile with significantly increased D-dimer (e.g., ≥3 mg/mL) and fibrinogen.
*   **Cardiac Biomarkers (in MIS-C):** Elevated brain natriuretic peptide (BNP), CK-MB, and [[troponin]].

### **Management**

#### **Mild to Moderate Illness**
*   Most children experience a mild form of the illness and should be managed symptomatically.
*   Patients presenting with influenza-like symptoms should be diverted and evaluated in a designated Flu Screening area.

#### **Management of Severe MIS-C and Shock**
Aggressive management is warranted when multiorgan dysfunction or shock is present.

*   **Supportive Care:** Intensive care unit admission, mechanical ventilation, and administration of inotropes.
*   **Circulatory Support:** Extracorporeal membranous oxygenator (ECMO) may be necessary if adequate perfusion cannot be restored with inotropes alone.
*   **Immunomodulation:**
    *   [[Immunoglobulins|Intravenous immunoglobulin]] (IVIG).
    *   Steroids (e.g., high-dose methylprednisolone).
    *   Biologic drugs (tocilizumab, anakinra, [[infliximab]]) for severely ill children unresponsive to first-line therapy.
*   **Anticoagulation & Antiplatelet Therapy:**
    *   Indicated for abnormal coagulation profiles, severe ventricular dysfunction, or giant coronary aneurysms.
    *   Therapy options include unfractionated heparin or low molecular weight heparin (LMWH), followed by oral anticoagulants in select cases.
    *   Long-term antiplatelet therapy is mandatory for persistent coronary artery dilation.
*   **Follow-up:** Serial echocardiography and ECGs are critical to monitor delayed or incomplete recovery of ventricular function and coronary dilation.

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
