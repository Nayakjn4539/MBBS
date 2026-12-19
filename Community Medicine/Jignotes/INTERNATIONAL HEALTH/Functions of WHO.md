---
status: pending
tags: []
subject: Community Medicine
topic: INTERNATIONAL HEALTH
up: 462
---

# Functions of WHO

### Functions of the World Health Organization (WHO)

The **World Health Organization (WHO)** is a specialized, non-political health agency of the United Nations. Its primary objective is the **"attainment by all peoples of the highest possible level of health"**. The first constitutional function of WHO is to act as the **directing and coordinating authority** on all international health work.

The specific functions of the WHO can be broadly classified into the following eight areas:

#### 1. Prevention and Control of Specific Diseases
This is a major activity covering both communicable and non-communicable diseases.
*   **Communicable Diseases:**
    *   **Eradication and Elimination:** The global eradication of [[Smallpox]] is considered an outstanding achievement of WHO. It is currently directing the global battle for the eradication of [[Orthopaedics/Jignotes/Pediatric Orthopaedics/Poliomyelitis|Poliomyelitis]].
    *   **Surveillance:** WHO collects and disseminates epidemiological information on diseases subject to **International Health Regulations (IHR)** (e.g., Cholera, Plague, Yellow Fever) and others of international importance via the **Weekly Epidemiological Record (WER)**.
    *   **Immunization:** The Expanded Programme on Immunization (EPI) is a priority, targeting common childhood diseases.
*   **Non-Communicable Diseases (NCDs):**
    *   Focuses on problems such as cancer, cardiovascular diseases, diabetes, and genetic disorders.
    *   Addresses vector biology, immunology, and quality control of drugs.

#### 2. Development of Comprehensive Health Services
*   WHO promotes and supports national health policy development.
*   It encourages organizing health systems based on [[Primary Health Care#Primary Health Care|Primary Health Care]] (PHC) to achieve the goal of **"Health for All"**.
*   **Health Manpower:** It helps improve teaching standards and provides **fellowships** for training health personnel abroad.
*   **Appropriate Technology:** promoting self-sufficiency in solving health problems through the **Appropriate Technology for Health (ATH)** program.

#### 3. Family Health
Since 1970, this has been a major programme aimed at improving the quality of life of the family as a unit. It is subdivided into:
*   [[Indicators of Health\|Maternal and Child Health]] (MCH)
*   Human Reproduction
*   Nutrition
*   Health Education

#### 4. Environmental Health
WHO advises governments on providing basic sanitary services and protecting the quality of **air, water, and food**.
*   Activities include the **WHO Environmental Health Criteria Programme** and monitoring health conditions of work and radiation protection.
*   It is committed to targets like "Water for All".

#### 5. Health Statistics
*   **Dissemination:** WHO publishes morbidity and mortality statistics through the **World Health Statistics Quarterly** and **Annual**.
*   **Standardization:** To ensure data comparability between countries, WHO publishes the [[Measurement of Mortality\|International Classification of Diseases]] (ICD). The **11th Revision (ICD-11)** is the current version.
*   It assists countries in improving medical records and national health information systems.

#### 6. Biomedical Research
*   WHO **does not** conduct research itself but **stimulates, coordinates, and funds** research work.
*   It operates through a worldwide network of **WHO Collaborating Centres**.
*   **Targeted Tropical Diseases:** Special research focus is on six tropical diseases: Malaria, Schistosomiasis, Trypanosomiasis, Filariasis, Leishmaniasis, and Leprosy.

#### 7. Health Literature and Information
*   WHO acts as a **clearing house** for information on health problems.
*   **MEDLARS:** The WHO library functions as a satellite center for the Medical Literature Analysis and Retrieval System.
*   **Publications:** Important publications include the *Bulletin of WHO*, *WHO Chronicle*, and *Technical Report Series*.

#### 8. Cooperation with Other Organizations
*   WHO collaborates with the UN and specialized agencies like [[UNICEF]], [[UNICEF and Other Agencies\|FAO]], and ILO.
*   It also maintains relations with NGOs and international governmental organizations (e.g., CARE, Red Cross) to coordinate health efforts.

---

### Mnemonic for WHO Functions
**"PDF SEARCH"**

*   **P** - **P**revention and Control of Diseases
*   **D** - **D**evelopment of Health Services
*   **F** - **F**amily Health
*   **S** - **S**tatistics (Health)
*   **E** - **E**nvironmental Health
*   **A** - **A**gencies (Cooperation with other agencies)
*   **R** - **R**esearch (Biomedical)
*   **C** - **C**learing House for Information (Health Literature)

---

### Clinical Relevance
**Notification of Diseases:** Clinicians must be aware that certain diseases (Cholera, Plague, Yellow Fever, Smallpox, Wild Polio, Human Influenza, SARS) are notifiable to the WHO under [[International Health Regulations]]. Failure to notify can lead to international spread of epidemics. WHO uses this data to issue travel advisories and global alerts.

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
