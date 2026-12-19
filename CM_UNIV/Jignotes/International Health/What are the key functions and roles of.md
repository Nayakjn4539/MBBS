---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 627
---

# What are the key functions and roles of

### **Key Functions and Roles of the World Health Organization (WHO)**

**Table: Basic Profile of the World Health Organization (WHO)**

| Attribute                         | Details                                                                             |
| :-------------------------------- | :---------------------------------------------------------------------------------- |
| **Establishment Date**            | 7th April 1948 (Celebrated globally as *World Health Day*)                          |
| **Headquarters**                  | Geneva, Switzerland                                                                 |
| **Core Objective**                | *"Attainment by all peoples of the highest possible level of health"*               |
| **First Constitutional Function** | To act as the directing and coordinating authority on all international health work |

---

### **Mnemonic to Remember the 8 Key Functions of WHO**
To remember the core functions of the WHO for your exams, use this funny mnemonic: 
**P**lease **D**on't **F**orget **E**very **S**tudent **R**eally **L**oves **C**holera!

*   **P** - **P**revention and control of specific diseases
*   **D** - **D**evelopment of comprehensive health services
*   **F** - **F**amily health
*   **E** - **E**nvironmental health
*   **S** - **S**tatistics (Health)
*   **R** - **R**esearch (Bio-medical)
*   **L** - **L**iterature and information
*   **C** - **C**ooperation with other organizations

---

### **Detailed Breakdown of WHO Functions**

**1. Prevention and Control of Specific Diseases**
*   **Global Eradication:** WHO leads global efforts to eradicate diseases. It successfully eradicated Smallpox (declared on 8th May 1980) and is currently directing the global battle against poliomyelitis.
*   **Epidemiological Surveillance:** WHO maintains continuous surveillance of communicable diseases subject to International Health Regulations (IHR) (e.g., cholera, plague, yellow fever) and disseminates information through the *Weekly Epidemiological Record (WER)* and *Automatic Telex Reply Service (ATRS)*.
*   **Non-Communicable Diseases (NCDs):** It focuses on the prevention of cancer, cardiovascular diseases, diabetes, genetic disorders, and mental health issues.
*   **Immunization:** Promotes vaccination against common childhood diseases via the *Expanded Programme on Immunization (EPI)*.

**2. Development of Comprehensive Health Services**
*   WHO’s most important single function is promoting and supporting national health policy development.
*   Organizes health systems based on the *Primary Health Care (PHC)* approach.
*   Focuses on health manpower development, appropriate technology for health (ATH), and building long-term national health infrastructures.

**3. Family Health**
*   This has been a major programmatic activity since 1970.
*   **Key Sub-areas:** Maternal and Child Health (MCH) care, human reproduction, nutrition, and health education.
*   **Goal:** Improvement of the quality of life of the family as a unit.

**4. Environmental Health**
*   Advises governments on providing basic sanitary services.
*   Focuses on the protection of the quality of air, water, and food.
*   Monitors health conditions of work, radiation protection, and early identification of new technological hazards (e.g., *WHO Environmental Health Criteria Programme*).

**5. Health Statistics**
*   **Dissemination of Data:** WHO publishes worldwide morbidity and mortality statistics in the *Weekly Epidemiological Record* and *World Health Statistics Annual*.
*   **Standardization:** It publishes and periodically updates the *International Classification of Diseases (ICD)* to ensure that statistical data from different countries are uniform and comparable.

**6. Bio-Medical Research**
*   **Role:** WHO *does not* do research itself; instead, it *stimulates and coordinates* research work globally.
*   It establishes a worldwide network of WHO collaborating centers and provides grants to researchers.
*   **Target:** Special focus on six tropical diseases (Malaria, Schistosomiasis, Trypanosomiasis, Filariasis, Leishmaniasis, and Leprosy) to develop new tools and vaccines.

**7. Health Literature and Information**
*   Acts as a clearinghouse for information on global health problems.
*   The WHO library functions as a satellite center of the *Medical Literature Analysis and Retrieval System (MEDLARS)*, a fully computerized indexing system covering the whole of medicine internationally.

**8. Cooperation with Other Organizations**
*   WHO collaborates closely with the United Nations (UN) and other specialized agencies like UNICEF, FAO (Food and Agriculture Organization), ILO (International Labour Organization), and the World Bank.
*   Maintains working relationships with various international governmental and non-governmental organizations to jointly tackle health issues.

---

### **Structure of the WHO**

> [!warning] Diagram Alert
> Flowchart depicting the Organizational Structure of the World Health Organization (WHO) showing its three principal organs: The World Health Assembly (Top), the Executive Board (Middle), and the Secretariat (Bottom), branching out into the 6 Regional Offices.

The WHO consists of three principal organs:
1.  <u>**The World Health Assembly (WHA):**</u> The "Health Parliament" of Nations and the supreme governing body. It meets annually (usually in May in Geneva) to determine international health policies, review work, and approve budgets.
2.  <u>**The Executive Board:**</u> Consists of 34 members who are technically qualified in the field of health. It meets twice a year to give effect to the decisions and policies of the WHA and can take immediate emergency action in cases of epidemics or natural disasters.
3.  <u>**The Secretariat:**</u> Headed by the Director-General, it is the chief technical and administrative organ. It provides member states with technical and managerial support.

---

### **Clinical Relevance in Routine Practice**
As future physicians, your clinical practice will be heavily guided by WHO's initiatives. For example:
*   **Diagnosis & Reporting:** You will code patient diagnoses using the *ICD-11* system created by WHO, which ensures global data uniformity.
*   **Treatment Protocols:** You will treat childhood illnesses using the *IMNCI (Integrated Management of Neonatal and Childhood Illness)* guidelines and prescribe TB medications following the *DOTS* strategy—both developed by WHO in collaboration with agencies like UNICEF.
*   **Outbreak Management:** During pandemics like COVID-19 or local outbreaks of Cholera, WHO's International Health Regulations (IHR) dictate how cases are isolated, quarantined, reported, and managed.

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
