---
status: pending
tags: []
subject: Pediatrics
topic: Immunization
up: 179
---

# SARS-CoV-2 vaccine
Vaccination against [[COVID-19]] is reported to reduce the incidence of severe disease in adults. The exact pediatric immunization schedules and regimens for the SARS-CoV-2 vaccine are maintained in national health program guidelines, forming a critical pillar of pandemic control. 

Standard infection prevention measures remain essential in clinical settings. These include:
*   Routine use of personal protective equipment (PPE) and strict hand washing by healthcare workers.
*   Advising parents and caregivers to use a [[Oxygen therapy#Face Mask|face mask]] and maintain adequate physical distance.
*   Directing all patients with influenza-like symptoms to a designated Flu Screening area for triage and testing.

### Clinical Presentation in Children
Almost one-half of pediatric patients infected with the virus may be entirely asymptomatic. 
*   **Common Symptoms:** Fever with cough is the most frequent clinical presentation of COVID-19 illness in children. 
*   **Symptom Overlap:** The presentation closely mimics other common pediatric respiratory conditions such as [[influenza]] (runny nose, fever), [[streptococcal pharyngitis]] (fever, sore throat), and [[allergic rhinitis]] (sneezing, runny nose, and nasal obstruction).
*   **Sensory Disturbances:** Older children can report specific smell and taste disturbances, mirroring adult symptomatology. 
*   **Disease Severity:** Most children experience a mild form of the illness, which can be managed symptomatically.

### Diagnostic Criteria and Testing
SARS-CoV-2 infection must be suspected in pediatric patients meeting specific clinical and epidemiological criteria:
1.  History of contact with COVID-19 patients during the preceding 14 days.
2.  Presence of fever and cough of less than 10 days’ duration accompanied by signs of severe pneumonia or an oxygen saturation (SpO2) <92%.
3.  Sudden loss of smell or taste.

**Laboratory Testing:**
*   The most preferred diagnostic modality is the reverse transcriptase-polymerase chain reaction ([[Dengue|RT-PCR]]) test for SARS-CoV-2 RNA.
*   Alternative testing platforms include [[National Tuberculosis Elimination Program|CBNAAT]] and TrueNat.

### Severe Complications: Multisystem Inflammatory Syndrome in Children (MIS-C)
A small proportion of children exposed to the virus develop severe systemic hyperinflammation and shock, clinically classified as multisystem inflammatory syndrome in children (MIS-C). There is a noted clinical overlap between MIS-C and [[Kawasaki disease]].

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis, systemic progression, and cardiovascular collapse in MIS-C following SARS-CoV-2 exposure

**Cardiovascular Manifestations:**
The cardiovascular system is heavily impacted in MIS-C, leading to potentially life-threatening emergencies. Key manifestations include:
*   Ventricular dysfunction featuring a reduced ejection fraction.
*   Coronary artery dilation.
*   Rhythm disorders, notably complete heart block and sinus node dysfunction.
*   Thrombotic complications.
*   Profound hypotension driven by vasoplegia, which often results in [[cardiogenic shock]] and multiorgan dysfunction.

**Biomarkers of MIS-C:**
Extensive laboratory abnormalities hallmark the hyperinflammatory and prothrombotic state of MIS-C. 

*Mnemonic to remember the elevated markers in MIS-C:* **C**OVID **P**atients **F**requently **E**xperience **D**angerous **T**hrombosis.
*   **C** = [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP) & CK-MB
*   **P** = Procalcitonin (PCT)
*   **F** = Ferritin & [[Fibrinogen]]
*   **E** = ESR (ESR)
*   **D** = D-dimer
*   **T** = [[Cardiac troponins|Troponin]]

Additionally, levels of [[Cytokines|interleukin-6]] (IL-6) and brain natriuretic peptide (BNP) are significantly elevated, confirming cardiac strain and severe inflammation.

### Management of Severe Disease and MIS-C
The management of cardiogenic shock and MIS-C requires rapid, aggressive intervention in an intensive care unit.

| Therapy Modality | Treatment Details |
| :--- | :--- |
| **Cardiovascular Support** | Institution of mechanical ventilation and inotropes to restore adequate tissue perfusion. Extracorporeal membranous oxygenation (ECMO) is indicated when standard measures fail. |
| **Immunomodulation** | First-line treatment typically involves [[Immunoglobulins\|intravenous immunoglobulin]] (IVIG) administration, with or without high-dose methylprednisolone. |
| **Biologic Agents** | Severely ill children who do not respond to initial immunomodulation may require biologic drugs such as tocilizumab, anakinra, or [[infliximab]]. |
| **Anticoagulation** | Indicated for patients with abnormal coagulation profiles (e.g., D-dimer $\ge$ 3 mg/mL), documented thrombosis, severe ventricular dysfunction, or giant coronary artery aneurysm. Regimens utilize unfractionated heparin or low molecular weight heparin, followed by oral anticoagulants in selected instances. |
| **Long-Term Management**| Patients with persistent coronary artery dilation require ongoing antiplatelet therapy and serial echocardiography and electrocardiograms (ECGs) to monitor delayed or incomplete recovery. |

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
