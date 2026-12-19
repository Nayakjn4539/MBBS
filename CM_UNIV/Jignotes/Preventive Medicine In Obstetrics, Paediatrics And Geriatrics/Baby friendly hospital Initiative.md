---
status: Exam2
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 312
---

# Baby friendly hospital Initiative

### **Baby Friendly Hospital Initiative (BFHI)**

**Background & Origin**
*   The **Baby Friendly Hospital Initiative (BFHI)** was created and launched globally in **1992** by the **WHO and UNICEF**. 
*   It was developed as part of the *'Innocenti Declaration'* to promote, protect, and support breastfeeding on a global scale.
*   **Goal:** To prevent the deaths of millions of children every year by encouraging optimal infant and young child feeding practices, starting immediately at birth.

---

### **The Ten Steps to Successful Breastfeeding (Core Principles)**
To achieve the "Baby-Friendly" certification, hospitals providing maternity and newborn services must adhere to ten core steps. 

**🔥 FUN MNEMONIC TO REMEMBER THE 10 STEPS:**
*“<u>**P**</u>enguins <u>**T**</u>each <u>**I**</u>gloos <u>**I**</u>n <u>**S**</u>now, <u>**N**</u>ever <u>**D**</u>emand <u>**R**</u>oom <u>**N**</u>ear <u>**F**</u>oxes”*

1.  **<u>P</u>olicy:** Have a written breastfeeding **P**olicy that is routinely communicated to all health care staff.
2.  **<u>T</u>rain:** **T**rain all health care staff in the skills necessary to implement this policy.
3.  **<u>I</u>nform:** **I**nform all pregnant women about the benefits and management of breastfeeding.
4.  **<u>I</u>nitiate:** Help mothers **I**nitiate breastfeeding within half an hour of a normal vaginal delivery (and within 4 hours for a Cesarean section).
5.  **<u>S</u>how:** **S**how mothers how to breastfeed and how to maintain lactation, even if they are separated from their infants.
6.  **<u>N</u>o other food/drink:** Give newborn infants **N**o food or drink other than breast milk, unless medically indicated.
7.  **<u>D</u>emand feeding:** Encourage breastfeeding on **D**emand.
8.  **<u>R</u>ooming-in:** Practice **R**ooming-in; allow mothers and infants to remain together 24 hours a day.
9.  **<u>N</u>o pacifiers:** Give **N**o artificial teats or pacifiers to breastfeeding infants.
10. **<u>F</u>oster support:** **F**oster the establishment of breastfeeding support groups and refer mothers to them upon discharge from the hospital or clinic.

---

### **Revised BFHI Guidelines (2018)**
In 2018, WHO and UNICEF updated the implementation guidelines to integrate these 10 steps into broader health systems. The revised steps are now divided into two primary categories:

**A. Critical Management Procedures:**
*   **1a.** Comply fully with the *International Code of Marketing of Breast-milk Substitutes* and relevant World Health Assembly resolutions.
*   **1b.** Have a written infant feeding policy and establish an ongoing monitoring and data-management system.
*   **2.** Ensure that all staff have sufficient knowledge, competence, and skills to effectively support breastfeeding.

**B. Key Clinical Practices:**
*   **3.** Discuss the importance and management of breastfeeding with pregnant women and their families.
*   **4.** Facilitate immediate and uninterrupted *skin-to-skin contact* and support mothers to initiate breastfeeding as soon as possible after birth.
*   **5.** Support mothers to initiate and maintain breastfeeding, and help them manage common difficulties.
*   **6.** Do not provide breastfed newborns any food or fluids other than breast milk, unless medically indicated.
*   **7.** Enable mothers and their infants to remain together and practice *rooming-in* 24 hours a day.
*   **8.** Support mothers to recognize and respond to their infant’s cues for feeding.
*   **9.** Counsel mothers on the use and associated risks of feeding bottles, teats, and pacifiers.
*   **10.** Coordinate discharge so parents and their infants have timely access to ongoing support and care.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of BFHI implementation in a hospital setting—starting from hospital policy formulation (Step 1-2), progressing through antenatal care and delivery (Steps 3-4), to postnatal ward practices (Steps 5-9), and concluding with discharge and community support (Step 10)

---

### **Supporting Legislation in India**
To further support the BFHI and protect breastfeeding, the Government of India enacted the **Infant Milk Substitutes, Feeding Bottles and Infant Foods (Regulation of Production, Supply and Distribution) Act in 1992**.
*   It legally prohibits the advertising, promotion, and offering of incentives for the sales of infant milk substitutes (IMS) to the public.
*   It prohibits the display of posters or placards of IMS in hospitals and the giving of gifts to health care workers for IMS promotion.

---

### **Clinical Relevance & Public Health Importance**
*   **Mortality Reduction:** Proper implementation of BFHI standards has been shown to drastically reduce infant mortality rate (IMR) and neonatal mortality by preventing diarrheal diseases and acute respiratory tract infections.
*   **Immune Protection:** Exclusive breastfeeding (promoted strongly by BFHI) provides neonates with antimicrobial factors like Secretory IgA, macrophages, lysozyme, and lactoferrin, offering protection against necrotizing enterocolitis and other infections.
*   **Maternal & Neonatal Bonding:** Practices like rooming-in and early skin-to-skin contact strongly promote emotional bonding between the mother and the infant and establish successful physiological adaptations.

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
