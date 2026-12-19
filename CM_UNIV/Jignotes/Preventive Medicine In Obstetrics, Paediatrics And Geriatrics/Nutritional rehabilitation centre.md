---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 344
---

# Nutritional rehabilitation centre

### **Nutritional Rehabilitation Centre (NRC)**

**Nutritional Rehabilitation Centres (NRCs)** are facility-based units providing dedicated medical and nutritional care to children under 5 years of age suffering from **Severe Acute Malnutrition (SAM)** who present with *medical complications*. 

They serve as a critical bridge between hospital-based emergency care and community-based health structures, ensuring that deaths among severely malnourished children are prevented through timely intervention.

#### **Core Objectives**
1. To provide 24-hour facility-based medical and nutritional care to SAM children.
2. To improve the skills of mothers regarding child care and appropriate feeding practices, ensuring that the child continues to receive adequate care at home.

#### **Services Provided at NRCs**
The management at NRCs encompasses a holistic approach focusing on both the child and the family's socio-cultural background. 

**Mnemonic to remember NRC Services: *C*ats *T*hink *T*hey *S*mell *C*heese *D*uring *S*unday *F*easts**
*   ***C*are:** 24-hour care and monitoring of the child.
*   ***T*reatment:** Prompt treatment of medical complications.
*   ***T*herapeutic feeding:** Administering specially formulated energy-dense diets.
*   ***S*ensory stimulation:** Providing emotional care and sensory stimulation.
*   ***C*ounselling:** Educating the mother on appropriate feed, care, and hygiene.
*   ***D*emonstration:** Practice-by-doing sessions on preparing energy-dense foods using locally available, culturally acceptable, and affordable items.
*   ***S*ocial assessment:** Evaluating the family's background to identify and address contributory factors to malnutrition.
*   ***F*ollow-up:** Tracking the progress of children discharged from the facility.

#### **Dietary Therapy Protocol at NRC**
The dietary management of a malnourished child is structured carefully to prevent refeeding syndrome and ensure steady recovery. 

**Mnemonic for Dietary Therapy: *BEST***
*   **B**eginning of feeding (Initiating with a "Starter Diet" to stabilize metabolic functions).
*   **E**nergy-dense feeding (Transitioning to a "Catch-up Diet" for rapid weight gain).
*   **S**timulation of emotional and sensorial development.
*   **T**ransfer to home-based diets before discharge.

#### **Discharge and Community Follow-Up**
Discharging a child from the NRC is not the end of the treatment; it relies heavily on a robust community follow-up mechanism.

*   **Information Sharing:** The list of discharged SAM children is shared with the area-specific Auxiliary Nurse Midwife (ANM) and Integrated Child Development Services (ICDS) supervisors.
*   **Anganwadi Integration:** Discharged children are enrolled in the Anganwadi Centre (AWC) and given supplementary food.
*   **Home Visits:** The Anganwadi Worker (AWW) prioritizes these children for home visits:
    *   *First 4 weeks:* Weekly visits.
    *   *Thereafter:* Once in 2 weeks until the child is formally discharged from the program.
    *   *Action during visits:* Observe feeding practices, provide counselling, and support the mother.
*   **Weight Monitoring:** Children must be weighed every week at the AWC.
*   **Return Visits:** ASHA and AWW must ensure the child returns to the NRC for scheduled follow-ups.

| **Incentives for ASHA Workers** | **Amount (Rs.)** |
| :--- | :--- |
| Accompanying the child to NRC and motivating the mother to stay for at least 7 days (until the child stabilizes and starts eating) | 50 |
| Each successful follow-up visit to the NRC (maximum of 3 visits) | 50 per visit |

#### **Clinical Relevance**
Children suffering from SAM are up to 9 times more likely to die than well-nourished children, primarily due to a vicious cycle where malnutrition severely compromises immunity, making them susceptible to lethal common illnesses like diarrhea and pneumonia. NRCs are clinically vital because they address not just the macronutrient deficit, but simultaneously manage life-threatening complications like *hypoglycemia, hypothermia, electrolyte imbalances, and severe infections* before transitioning the child to catch-up growth diets.

> [!warning] Diagram Alert
> A flowchart illustrating the patient pathway in an NRC. Box 1: Admission of SAM child with complications to NRC. Box 2: Stabilization Phase (Treatment of medical complications & Starter Diet). Box 3: Rehabilitation Phase (Catch-up Diet & Sensory Stimulation). Box 4: Discharge & Mother Education. Box 5: Community Follow-up by AWW/ASHA (Weekly home visits and scheduled NRC return).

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
