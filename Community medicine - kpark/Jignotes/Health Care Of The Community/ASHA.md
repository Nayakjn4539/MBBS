---
status: pending
tags: []
subject: Community medicine - kpark
topic: Health Care Of The Community
up: 186.1
---
# ASHA

### **Roles and Responsibilities of Accredited Social Health Activists (ASHA)**

**Core Identity**
The ASHA acts as a vital **interface between the community and the health care system**, serving as a strategic bridge between the Auxiliary Nurse Midwife (ANM) and the village. She is primarily accountable to the Panchayat.

#### **Key Responsibilities**

**1. Awareness and Health Education**
*   **Information Dissemination:** Takes steps to create awareness regarding health determinants such as nutrition, basic sanitation, and healthy living/working conditions.
*   **Targeted Counselling:** Counsels women on birth preparedness, the importance of safe delivery, early and exclusive breast-feeding, complementary feeding, contraception, and the prevention of Reproductive Tract Infections/Sexually Transmitted Infections (RTI/STIs). 

**2. Service Facilitation and Escort**
*   **Mobilization:** Mobilizes the community to utilize health services (like immunization, ANC/PNC, and supplementary nutrition) at Anganwadi centers, sub-centers, and Primary Health Centres (PHCs). 
*   **Escort Duties:** Arranges escort and actively accompanies pregnant women and sick children requiring treatment or admission to the nearest pre-identified health facility (PHC/CHC/FRU). 

**3. Primary Medical Care & DOTS Provider**
*   **Minor Ailments:** Delivers primary medical care for minor ailments such as diarrhea, fevers, and first-aid for minor injuries.
*   **Tuberculosis Control:** Acts as a Directly Observed Treatment Short-course (DOTS) provider under the National Tuberculosis Elimination Programme (NTEP).

**4. Depot Holder for Essential Commodities**
*   Serves as a reliable depot holder for essential medical provisions making them readily available in the habitation. These include:
    *   Oral Rehydration Solution (ORS)
    *   Iron Folic Acid (IFA) tablets
    *   Chloroquine
    *   Disposable delivery kits
    *   Oral contraceptive pills and condoms.

**5. Home-Based Newborn Care (HBNC)**
*   Conducts a series of structured home visits for newborns (6 visits for institutional deliveries, 7 visits for home deliveries).
*   Provides essential newborn care including weighing the baby, measuring temperature, ensuring warmth, and providing skin, cord, and eye care.
*   Assesses high-risk babies (preterm or low birth weight) and identifies signs of neonatal sepsis or postpartum complications in the mother for prompt referral.

**6. Demographic Surveillance and Reporting**
*   Acts as the eyes and ears of the health system by informing the sub-center/PHC about **births and deaths** in her village.
*   Reports any unusual health problems or disease outbreaks in the community.

**7. Community Planning and Sanitation**
*   Works closely with the *Village Health and Sanitation Committee* of the Gram Panchayat to develop a comprehensive village health plan.
*   Actively promotes the construction of household toilets under the total sanitation campaign.

---

### **Mnemonic to Remember ASHA's Roles**

**"SUPER ASHA"**
*   **S**urveillance (Tracks births, deaths, and disease outbreaks)
*   **U**nique interface (Bridge between the community and the health system)
*   **P**rimary medical care (Treats minor ailments & first-aid)
*   **E**scort (Accompanies pregnant women and sick children to hospitals)
*   **R**ecords & Reporting 
*   **A**wareness & counselling (Nutrition, hygiene, family planning)
*   **S**anitation promotion (Advocates for household toilets)
*   **H**ome-Based Newborn Care (HBNC visits and cord care)
*   **A**ct as Depot Holder & DOTS provider

---

### **Clinical Relevance**
By actively tracking high-risk pregnancies, performing neonatal skin/cord care, and maintaining a high index of suspicion for early danger signs like *neonatal sepsis* or *postpartum hemorrhage*, ASHAs act as the critical first responders in reducing the **Maternal Mortality Ratio (MMR)** and **Neonatal Mortality Rate (NMR)** at the extreme grass-root level.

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
