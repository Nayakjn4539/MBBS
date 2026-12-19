---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 631
---

# Role of WHO in Health and Disease

### Role of the World Health Organization (WHO) in Health and Disease

**Establishment and Basic Facts**
*   **Established:** 7th April 1948 (celebrated annually as **World Health Day**).
*   **Headquarters:** Geneva, Switzerland.
*   **Primary Objective:** *"The attainment by all peoples of the highest level of health"*. 
*   **Current Vision:** To permit all people to lead a socially and economically productive life.

---

### Functions and Role of WHO

> **Mnemonic to remember the 8 core functions of WHO:**
> ***"P*lease *D*on't *F*orget *E*very *S*ick *B*aby *L*oves *C*are"**
> 
> *   **P** = **P**revention & control of specific diseases
> *   **D** = **D**evelopment of comprehensive health services
> *   **F** = **F**amily health
> *   **E** = **E**nvironmental health
> *   **S** = **S**tatistics (Health)
> *   **B** = **B**iomedical research
> *   **L** = **L**iterature and information
> *   **C** = **C**ooperation with other organizations

**1. Prevention and Control of Specific Diseases**
*   Acts as the directing and coordinating authority on international health work.
*   Maintains epidemiological surveillance of communicable diseases via the **Weekly Epidemiological Record (WER)** and the **Automatic Telex Reply Service (ATRS)**.
*   Led the successful global eradication of smallpox and currently spearheads campaigns to eradicate poliomyelitis and guinea worm.
*   Addresses non-communicable diseases (NCDs) like cancer, cardiovascular diseases, genetic disorders, diabetes, and mental health issues.
*   Administers **International Health Regulations (IHR)** to ensure maximum security against the international spread of diseases (e.g., Cholera, Plague, Yellow Fever) with minimum interference in world traffic.

**2. Development of Comprehensive Health Services**
*   Promotes and supports national health policy development and organizing health systems based on **Primary Health Care**.
*   Focuses on health infrastructure development, manpower training, and appropriate technology for health (ATH) to encourage self-sufficiency.

**3. Family Health**
*   Recognized as a major programmatic activity since 1970 to improve the quality of life of the family unit.
*   Sub-divided into maternal and child health (MCH), human reproduction, nutrition, and health education.

**4. Environmental Health**
*   Advises governments on the provision of basic sanitary services (water and sanitation).
*   Protects the quality of air, water, and food, alongside monitoring occupational health and radiation hazards.

**5. Health Statistics**
*   Sets international standards for reporting diseases and health conditions globally.
*   Publishes the **International Classification of Diseases (ICD)** (currently ICD-11), which is updated regularly to ensure worldwide comparability of morbidity and mortality data.
*   Disseminates data via the *World Health Statistics Annual* and *Quarterly* reports.

**6. Biomedical Research**
*   WHO does not conduct research itself but stimulates and coordinates global research work.
*   Operates a worldwide network of WHO collaborating centers and provides grants.
*   Targets six tropical diseases under the Special Programme for Research and Training in Tropical Diseases (TDR): *Malaria, Schistosomiasis, Trypanosomiasis, Filariasis, Leishmaniasis, and Leprosy*.

**7. Health Literature and Information**
*   Acts as a clearinghouse for global health information.
*   Maintains the **MEDLARS** (Medical Literature Analysis and Retrieval System) computerized indexing system.

**8. Cooperation with Other Organizations**
*   Collaborates effectively with the UN and other specialized agencies (e.g., UNICEF, FAO, ILO, World Bank) and numerous international non-governmental organizations (NGOs).

---

### Organizational Structure of WHO

> [!warning] Diagram Alert
> Flowchart depicting the organizational structure of WHO highlighting the three main organs: World Health Assembly (Top), Executive Board (Middle), and Secretariat (Bottom)

1.  **The World Health Assembly (WHA):** The "Health Parliament" of nations and supreme governing body. Meets annually (usually in May in Geneva). Determines international health policies, reviews past work, and approves budgets.
2.  **The Executive Board:** Consists of 34 health-qualified members designated by member states (serving 3-year terms). It meets twice a year to give effect to the decisions of the WHA and takes action in emergencies (e.g., epidemics, earthquakes).
3.  **The Secretariat:** The administrative and technical organ, headed by the **Director-General**. It provides member states with technical and managerial support for national health development.

---

### WHO Regional Organizations

To meet specific health needs based on geography, WHO divides the world into 6 regions:

| **Region** | **Headquarters** |
| :--- | :--- |
| **South-East Asia (SEAR)** | New Delhi, India |
| **Africa** | Brazzaville, Congo |
| **The Americas (PAHO)** | Washington D.C., USA |
| **Europe** | Copenhagen, Denmark |
| **Eastern Mediterranean** | Alexandria, Egypt |
| **Western Pacific** | Manila, Philippines |

---

### Clinical Relevance 
As a clinician or medical officer, your daily practice is directly shaped by WHO guidelines:
*   **Disease Diagnosis & Billing:** You use the **ICD coding system** (ICD-10/ICD-11) for standardized diagnosis reporting and mortality/morbidity tracking.
*   **Growth Monitoring:** You will plot pediatric growth using **WHO Child Growth Standards**, which serve as the definitive benchmark for evaluating infant and child nutritional status globally.
*   **Treatment Protocols:** Adherence to WHO's standard treatment protocols, such as DOTS for Tuberculosis, the WHO-ORS formula for acute diarrheal diseases, and standard vaccination schedules, is paramount in clinical medicine and primary care.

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
