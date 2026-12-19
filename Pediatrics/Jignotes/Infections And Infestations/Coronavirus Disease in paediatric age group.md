---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 194
---

# Coronavirus Disease in paediatric age group

### Coronavirus Disease (COVID-19) in Children

#### Epidemiology and Clinical Presentation
Infection with [[COVID-19|SARS-CoV-2]] in the pediatric age group is generally considered to be less frequent and less severe compared to adults. 
* **Asymptomatic Carriers**: Almost one-half of the infected children may remain completely asymptomatic. 
* **Common Symptoms**: For those who develop symptoms, [[fever]] associated with cough is the most common clinical presentation. Older children may also frequently report smell and taste disturbances.
* **Clinical Overlap**: The presentation is highly similar to other common pediatric respiratory conditions such as [[influenza]], [[streptococcal pharyngitis]], and [[allergic rhinitis]] (which present with runny nose, fever, and sore throat). 
* **Severity**: The vast majority of children experience a mild form of the illness and recover with symptomatic management. 

#### When to Suspect COVID-19
A clinician should suspect COVID-19 in a child under the following conditions:
* A history of contact with confirmed COVID-19 patients within the preceding 14 days.
* Presence of fever and cough lasting for less than 10 days, accompanied by signs of severe pneumonia or an oxygen saturation (SpO2) of < 92%.
* Sudden onset of loss of smell or taste.

#### Diagnosis and Testing
Children presenting with influenza-like symptoms should be directed to a designated Flu Screening area and tested if they meet the risk criteria.
* **Gold Standard**: The Reverse transcriptase-polymerase chain reaction ([[Dengue|RT-PCR]]) test for SARS-CoV-2 RNA is the preferred diagnostic modality.
* **Alternatives**: [[National Tuberculosis Elimination Program|CBNAAT]] and TrueNat are acceptable alternative testing platforms when RT-PCR is unavailable. 

#### General Management and Infection Control
* **Symptomatic Care**: Most mild cases require only supportive and symptomatic management. 
* **Infection Prevention**: Healthcare workers must utilize recommended infection prevention measures, including personal protective equipment ([[Hospital Infection Control|PPE]]) and strict hand washing, while examining and treating sick infants to prevent cross-transmission. 
* **Caregiver Advice**: Parents and caregivers should be instructed to wear a [[Oxygen therapy#Face Mask|face mask]] and maintain adequate physical distancing while in health facilities. 

---

### Severe Complications: Multisystem Inflammatory Syndrome in Children (MIS-C)

While most pediatric cases are mild, a severe complication known as multisystem inflammatory syndrome in children (MIS-C) can occur following exposure to COVID-19. This syndrome is characterized by severe systemic hyperinflammation and [[shock]], sharing considerable clinical overlap with [[Kawasaki disease]].

#### Cardiovascular Manifestations of MIS-C
The cardiovascular system is heavily impacted in MIS-C, presenting with:
* **Myocardial dysfunction**: Ventricular dysfunction with a reduced ejection fraction is very common. 
* **Coronary changes**: Coronary artery dilation and giant coronary artery aneurysm formation. 
* **Arrhythmias**: Rhythm disorders including complete heart block and sinus node dysfunction. 
* **Shock**: A combination of reduced cardiac output and vasoplegia results in profound [[Postural Hypotension|hypotension]] and [[cardiogenic shock]].
* **Coagulopathy**: High risk of thrombotic complications.

#### Laboratory Investigations in MIS-C
Diagnosis and monitoring rely on identifying the profound inflammatory and cardiac injury markers:
* **Inflammatory Markers**: Elevated [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] ([[C-Reactive Protein|CRP]]), procalcitonin (PCT), ESR (ESR), [[Iron Storage\|ferritin]], and Interleukin-6 ([[Cytokines\|IL-6]]).
* **Cardiac Markers**: Elevated brain natriuretic peptide (BNP), CK-MB, and [[troponin]].
* **Coagulation Profile**: Markedly altered coagulation with significant increases in D-dimer and [[fibrinogen]].

> [!warning] Diagram Alert
> Algorithm for the step-wise intensive care and immunomodulatory management of MIS-C and cardiogenic shock

#### Management of MIS-C
MIS-C requires aggressive, multi-disciplinary intervention:
* **Supportive & Intensive Care**: Prompt admission to the intensive care unit for mechanical ventilation and inotropes to manage multiorgan dysfunction and shock.
* **Advanced Circulatory Support**: Use of an extracorporeal membranous oxygenator (ECMO) may be life-saving if standard perfusion measures fail.
* **Immunomodulation**: Timely administration of [[Immunoglobulins|intravenous immunoglobulin]] (IVIg) with or without high-dose methylprednisolone is the cornerstone of therapy.
* **Biologic Therapy**: In severely ill children refractory to first-line therapies, biologic drugs such as tocilizumab, anakinra, or [[infliximab]] may be considered.
* **Anticoagulation**: Patients with severe ventricular dysfunction, documented [[thrombosis]], giant coronary artery aneurysms, or highly abnormal coagulation (e.g., D-dimer $\ge$ 3 mg/mL) require unfractionated heparin or low molecular weight heparin ([[LMWH]]), followed by oral anticoagulants.
* **Follow-up**: Delayed and incomplete recovery of ventricular function and coronary arteries can occur. Serial echocardiography and electrocardiogram (ECG) monitoring is mandatory. Persistent coronary dilation necessitates long-term antiplatelet therapy.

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
