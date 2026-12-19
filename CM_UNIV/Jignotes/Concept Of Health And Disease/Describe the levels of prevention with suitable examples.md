---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 20
---

# Describe the levels of prevention with suitable examples

### <u>**Levels of Prevention**</u>

Prevention is defined in terms of four distinct levels, corresponding to the different phases in the natural history of a disease. 

> [!warning] Diagram Alert
> Flowchart demonstrating the Natural History of Disease (Pre-pathogenesis and Pathogenesis phases) aligning with the corresponding four Levels of Prevention and five Modes of Intervention

**Mnemonic to remember the 4 Levels of Prevention:** 
*<u>**P**</u>enguins <u>**P**</u>refer <u>**S**</u>alty <u>**T**</u>omatoes* 
*(**P**rimordial, **P**rimary, **S**econdary, **T**ertiary)*

**Mnemonic to remember the 5 Modes of Intervention:** 
*<u>**H**</u>arry <u>**S**</u>potted <u>**E**</u>arly <u>**D**</u>ancing <u>**R**</u>abbits* 
*(**H**ealth promotion, **S**pecific protection, **E**arly diagnosis & treatment, **D**isability limitation, **R**ehabilitation)*

---

#### **1. Primordial Prevention**
It is a new concept, receiving special attention in the prevention of chronic, non-communicable diseases. It is primary prevention in its purest sense.
*   **Definition:** The prevention of the emergence or development of risk factors in countries or population groups in which they have not yet appeared.
*   **Phase of Disease:** Before the pre-pathogenesis phase (underlying economic, social, and environmental conditions).
*   **Modes of Intervention:** Individual education and Mass education.
*   **Target Group:** Total population or selected groups (especially children and adolescents).
*   **Suitable Examples:** 
    *   Discouraging children from adopting harmful lifestyles, such as smoking, eating junk food, and lack of physical exercise, to prevent the future development of obesity and hypertension.

#### **2. Primary Prevention**
This is a holistic approach that relies on measures designed to promote general health or to protect against specific disease agents and hazards.
*   **Definition:** Action taken prior to the onset of disease, which removes the possibility that a disease will ever occur.
*   **Phase of Disease:** Pre-pathogenesis phase (risk factors are present, but the disease has not yet taken place).
*   **Modes of Intervention:** 
    1.  **Health Promotion:** Enables people to increase control over and improve their health. Includes health education, environmental modifications, nutritional interventions, and lifestyle/behavioral changes.
    2.  **Specific Protection:** Includes immunization, use of specific nutrients, chemoprophylaxis, protection against occupational hazards, and protection from carcinogens/allergens.
*   **Suitable Examples:**
    *   Administration of Hepatitis B or Measles vaccine to a child.
    *   A person sleeping inside an insecticide-treated bednet to prevent malaria.
    *   Vitamin A prophylaxis in under-five children.
    *   Wearing seat belts by car drivers.

#### **3. Secondary Prevention**
This level is largely the domain of clinical medicine. It intercepts the disease process before irreversible pathological changes occur.
*   **Definition:** Action which halts the progress of a disease at its incipient stage and prevents complications.
*   **Phase of Disease:** Early pathogenesis phase.
*   **Modes of Intervention:**
    1.  **Early Diagnosis:** Detection of disturbances while biochemical, morphological, and functional changes are still reversible (e.g., screening tests and case finding).
    2.  **Adequate Treatment:** Shortens the period of communicability, reduces mortality, and prevents the occurrence of secondary cases.
*   **Suitable Examples:**
    *   Pap smear testing for the early detection of cervical cancer.
    *   Screening for Diabetes Mellitus using a urine strip or blood sugar testing.
    *   Sputum smear examination for AFB and starting DOTS therapy for Tuberculosis.

#### **4. Tertiary Prevention**
When the disease process has advanced beyond its early stages, prevention is still possible through this level to make the patient a productive member of society.
*   **Definition:** All measures available to reduce or limit impairments and disabilities, minimize suffering caused by existing departures from good health, and to promote the patient's adjustment to irremediable conditions.
*   **Phase of Disease:** Late pathogenesis phase.
*   **Modes of Intervention:**
    1.  **Disability Limitation:** Prevents or halts the transition of the disease process from *impairment* to *handicap*.
    2.  **Rehabilitation:** The combined and coordinated use of medical, vocational, social, and educational measures for training and retraining the individual to the highest possible level of functional ability.
*   **Suitable Examples:**
    *   Provision of calipers for walking in a child with residual polio.
    *   Reconstructive surgery in Leprosy.
    *   Occupational therapy and providing artificial limbs for amputees.

---

### <u>**Summary Table: Levels of Prevention**</u>

| Level of Prevention | Phase of Disease | Mode of Intervention | Target Group |
| :--- | :--- | :--- | :--- |
| **Primordial** | Underlying conditions leading to causation | Establishing and maintaining healthy environmental, economic, and social policies | Total population, selected groups |
| **Primary** | Pre-pathogenesis | Health promotion, Specific protection | Total population, healthy individuals |
| **Secondary** | Early Pathogenesis | Early diagnosis, Prompt treatment | Patients with early or asymptomatic disease |
| **Tertiary** | Late Pathogenesis | Disability limitation, Rehabilitation | Patients with established disease and complications |

*[Data compiled from epidemiological prevention models]*,,

---

### <u>**Clinical Relevance in Practice**</u>
The concept of the four levels of prevention can be effectively applied to a single disease to halt it at various stages. Let us look at **Poliomyelitis** as an example:
1.  *Primordial:* Improving overall sanitation and socioeconomic status of the community before the virus is even a major threat.
2.  *Primary:* Administering Oral Polio Vaccine (OPV) or Inactivated Polio Vaccine (IPV) to infants to provide specific protection against the virus.
3.  *Secondary:* Active surveillance of Acute Flaccid Paralysis (AFP) and testing stool samples for early diagnosis.
4.  *Tertiary:* Providing physiotherapy and customized metal calipers to a child who has developed residual paralytic polio to restore functional mobility.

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
