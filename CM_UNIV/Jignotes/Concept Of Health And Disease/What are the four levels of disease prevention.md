---
status: pending
tags: []
subject: Community medicine
topic: Concept Of Health And Disease
up: 1
---

# What are the four levels of disease prevention

### **Four Levels of Disease Prevention**

Disease prevention is traditionally defined in terms of four distinct levels, corresponding to the different phases in the natural history of a disease. 

**1. Primordial Prevention**
*   **Definition:** The prevention of the emergence or development of risk factors in population groups or countries where they have not yet appeared. 
*   **Phase:** It operates even before the pre-pathogenesis phase (purest form of primary prevention).
*   **Application:** Specially relevant in chronic, non-communicable diseases. For example, discouraging children from adopting harmful lifestyles like smoking or eating junk food.

**2. Primary Prevention**
*   **Definition:** Action taken *prior* to the onset of disease, which removes the possibility that a disease will ever occur.
*   **Phase:** Pre-pathogenesis phase (when risk factors are present but the disease has not yet taken place). 
*   **Application:** Includes concepts of "positive health" and utilizing specific protective measures like immunization or nutritional supplementation.

**3. Secondary Prevention**
*   **Definition:** Action which halts the progress of a disease at its incipient stage and prevents complications.
*   **Phase:** Early pathogenesis phase.
*   **Application:** Arrests the disease process, seeks out unrecognized disease, and treats it before irreversible pathological changes take place. 

**4. Tertiary Prevention**
*   **Definition:** All measures available to reduce or limit impairments and disabilities, minimize suffering caused by existing departures from good health, and promote the patient's adjustment to irremediable conditions.
*   **Phase:** Late pathogenesis phase.
*   **Application:** Focuses on restoring the highest possible level of functional ability.

---

### **Clinical Scenario: Pap Smear in a 35-year-old Female**

**Level of Prevention Followed:** **Secondary Prevention**.

*   **Reasoning:** A Pap smear is a screening test used for the *early diagnosis* of cervical cancer in apparently healthy or asymptomatic women. Because screening aims to detect and halt the disease at its incipient (pre-clinical) stage to prevent fatal complications, it perfectly fits the definition of Secondary Prevention.

*   **Clinical Relevance:** Detecting cervical dysplasia early via a Pap smear allows for prompt surgical or medical treatment before it progresses to invasive carcinoma, significantly increasing the 5-year survival rate and reducing morbidity.

---

### **Modes of Intervention of Diseases**

An "intervention" is any attempt to intervene or interrupt the usual sequence in the development of a disease in humans. There are **five continuous modes of intervention** that correspond to the four levels of prevention.

> [!warning] Diagram Alert
> Flowchart illustrating the natural history of a disease mapped alongside the 4 levels of prevention and the 5 modes of intervention

#### **1. Health Promotion**
*   *Level of Prevention:* Primary.
*   *Concept:* The process of enabling people to increase control over and to improve their health. It is not directed at a single disease but aims to strengthen the host overall.
*   *Key Interventions:* 
    *   **Health education:** Changing views, behavior, and habits.
    *   **Environmental modifications:** Safe water, sanitary latrines, and improved housing.
    *   **Nutritional interventions:** Food distribution and fortification.
    *   **Lifestyle changes:** Promoting regular exercise and adequate sleep.

#### **2. Specific Protection**
*   *Level of Prevention:* Primary.
*   *Concept:* Measures aimed at avoiding a specific disease altogether. 
*   *Key Interventions:*
    *   **Immunization** against vaccine-preventable diseases.
    *   **Chemoprophylaxis** (e.g., antimalarials for travelers).
    *   **Use of specific nutrients** (e.g., Iodine to prevent goiter).
    *   **Protection against occupational hazards** (e.g., earplugs for noise, masks for dust).

#### **3. Early Diagnosis and Treatment**
*   *Level of Prevention:* Secondary.
*   *Concept:* Detection of disturbances while biochemical, morphological, and functional changes are still *reversible*.
*   *Key Interventions:*
    *   **Screening programs:** (e.g., Pap smear, Mammography, Blood sugar monitoring).
    *   **Mass treatment:** Prompt pharmacological treatment (e.g., DOTS in TB, MDT in Leprosy) to shorten the period of communicability and prevent secondary cases.

#### **4. Disability Limitation**
*   *Level of Prevention:* Tertiary.
*   *Concept:* Intervening when a patient reports late in the pathogenesis phase to prevent or halt the transition of the disease process from *impairment* to *handicap*.
*   *Key Interventions:* 
    *   Adequate treatment of complications.
    *   Providing physiotherapy to prevent contractures (e.g., resting affected limbs in neutral positions in poliomyelitis).

> [!warning] Diagram Alert
> Flowchart showing the sequence: Disease -> Impairment -> Disability -> Handicap

#### **5. Rehabilitation**
*   *Level of Prevention:* Tertiary.
*   *Concept:* The combined and coordinated use of medical, social, educational, and vocational measures for training and retraining individuals to their highest possible level of functional ability.
*   *Key Interventions:*
    *   **Medical:** Provision of prostheses/artificial limbs.
    *   **Vocational:** Helping the individual learn a new trade or find modified employment.
    *   **Social & Psychological:** Reintegrating the patient confidently back into society.

---

### **Quick Summary Table & Mnemonics**

| Level of Prevention | Mode of Intervention | Timing in Disease History | Example |
| :--- | :--- | :--- | :--- |
| **Primordial** | General & Mass Education | *Before* risk factors appear | Discouraging junk food in kids |
| **Primary** | Health Promotion<br>Specific Protection | *Pre-pathogenesis* (Risk present, no disease) | Vaccines, Contraception |
| **Secondary** | Early Diagnosis & Tx | *Early pathogenesis* (Disease starts) | Pap smear, Sputum for AFB |
| **Tertiary** | Disability Limitation<br>Rehabilitation | *Late pathogenesis* (Complications arise) | Crutches for Polio patients |

> 💡 **MNEMONIC for Modes of Intervention:**  
> ***H**ow **S**oon **E**very **D**octor **R**esponds*  
> **H** = **H**ealth Promotion  
> **S** = **S**pecific Protection  
> **E** = **E**arly Diagnosis & Treatment  
> **D** = **D**isability Limitation  
> **R** = **R**ehabilitation  

> 💡 **MNEMONIC for the sequence of Disability Limitation:**  
> ***D**o **I** **D**eserve **H**elp?*  
> **D**isease ➔ **I**mpairment ➔ **D**isability ➔ **H**andicap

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
