---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 324
---

# Initiatives under national program for health care of

### **National Programme for Health Care of the Elderly (NPHCE)**

The **National Programme for Health Care of the Elderly (NPHCE)** was launched by the Government of India to provide separate, specialized, and comprehensive healthcare to senior citizens at various levels of the state healthcare delivery system, including outreach services. 

The tertiary component of this programme has been renamed as the **_Rashtriya Varishth Jan Swasthya Yojana (RVJSY)_**.

#### **Aims and Objectives**
1. To provide accessible, affordable, and high-quality long-term, comprehensive, and dedicated care services to the aging population.
2. To promote the concept of **Active and Healthy Ageing**.
3. To converge with the National Health Mission (NHM), AYUSH, and other line departments to build a new "architecture" for aging.
4. To develop geriatric services, medical rehabilitation, and therapeutic interventions.

---

### **Key Initiatives and Setup at Various Healthcare Levels**

The NPHCE establishes a dedicated hierarchical framework to cater to geriatric populations from the grassroots up to apex institutes. 

| **Level of Healthcare** | **Infrastructure & Initiatives Provided under NPHCE** |
| :--- | :--- |
| **National Level** | • Establishment of 2 **National Centres of Ageing (NCA)** at AIIMS (New Delhi) and Madras Medical College (Chennai). <br>• **Core functions:** High-end healthcare delivery, training of health professionals, and advanced research. |
| **Regional Level / Super Specialized Institutions** | • Development of **Regional Geriatric Centres (RGCs)** in selected medical colleges across the country.<br>• Provision of a **30-bedded** in-patient geriatric facility.<br>• **Core functions:** Referral treatment, manpower development, updating training materials, and developing IEC (Information, Education & Communication) materials. |
| **District Hospital (DH)** | • Establishment of a **10-bedded geriatric ward**.<br>• Dedicated geriatric OPD services.<br>• Provision of grant-in-aid for contractual manpower, equipment, medicines, and training. |
| **Community Health Centre (CHC)** | • Dedicated health clinics for elderly persons **twice a week**.<br>• Setup of **Rehabilitation Units** where a dedicated rehabilitation worker provides physiotherapy to needy elderly persons. |
| **Primary Health Centre (PHC)** | • **Weekly geriatric clinics** arranged by a trained Medical Officer.<br>• Referral of cases needing further investigation/treatment to CHC or DH.<br>• One-time grant for the procurement of specialized equipment. |
| **Sub-Centre (SC) / Health & Wellness Centre** | • **Domiciliary (home) visits** by ANMs/Male Health Workers to bed-bound/disabled elderly persons.<br>• Arrangement of suitable calipers and supportive devices to make the elderly ambulatory.<br>• **Comprehensive Geriatric Assessment** twice a year for cognitive decline, mobility, malnutrition, visual/hearing loss, and depression. |

> [!warning] Diagram Alert
> A hierarchical pyramid flowchart illustrating the referral chain and bed-capacities under NPHCE, starting from Sub-Centres (Domiciliary visits) at the base up to the National Centres of Ageing at the apex.

---

### **Other Major Interventions Under NPHCE**
*   **Research:** Implementation of the **Longitudinal Ageing Study in India (LASI)** project to continuously monitor and independently evaluate the health, economic, and social determinants of the aging population.
*   **Information, Education & Communication (IEC):** Massive awareness campaigns using mass media, folk media, and other communication channels to promote healthy lifestyles, balanced diets, and regular physical activity.
*   **Capacity Building:** Training of human resources within the public health setup (doctors, paramedics, nursing staff, rehabilitation workers) to handle geriatric syndromes.

---

### **Mnemonic to Remember NPHCE Key Components**

Remember the word **"OLD AGES"** to recall the multi-level initiatives under the programme!

*   **O** - **O**PD services dedicated exclusively for the elderly (at District Hospitals).
*   **L** - **L**ongitudinal Ageing Study in India (LASI) for research.
*   **D** - **D**omiciliary home visits by ANMs for bed-bound seniors.
*   **A** - **A**pex institutions (2 National Centres of Ageing at Delhi & Chennai).
*   **G** - **G**eriatric wards (10-bedded at District, 30-bedded at Regional level).
*   **E** - **E**quipment and calipers provided at Sub-centres to make them ambulatory.
*   **S** - **S**pecialized Rehabilitation Units at CHCs (with physiotherapy twice a week).

---

### **Clinical Relevance**

Elderly patients rarely present with a single textbook disease; they classically suffer from **"Geriatric Syndromes"** and multiple co-morbidities (e.g., Hypertension, Diabetes, Cataract, Osteoarthritis, and Dementia existing simultaneously). 
*   <u>*Polypharmacy:*</u> Because of multiple illnesses, the elderly consume 25-30% of total health service expenditure on drugs, increasing the risk of adverse drug reactions. The NPHCE emphasizes rationalizing prescriptions at geriatric clinics. 
*   <u>*The "Rule of Halves" in tracking:*</u> Routine opportunistic screening at NPHCE clinics helps catch "silent killers" like essential hypertension and diabetes early, significantly reducing the burden of stroke and coronary heart disease in later life.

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
