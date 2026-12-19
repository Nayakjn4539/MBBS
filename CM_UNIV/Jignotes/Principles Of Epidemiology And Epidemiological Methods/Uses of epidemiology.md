---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 73
---

### **Uses of Epidemiology**

Epidemiology extends far beyond the mere search for disease causes; it is fundamentally integrated into the day-to-day management of modern medicine and public health. J.N. Morris identified **seven distinct uses of epidemiology**, which are broadly classified into two categories: those related to *health status and services*, and those related to *disease etiology*.

> [!warning] Diagram Alert
> A flowchart dividing the 7 uses of epidemiology into two main branches: "Health Status and Services" and "Disease Etiology" based on J.N. Morris's classification

#### **💡 Mnemonic to Remember the 7 Uses:**
**H**appy **C**ats **P**lay **E**verywhere, **S**cratching **N**ew **C**ouches!
*   **H** = **H**istorical study of disease
*   **C** = **C**ommunity diagnosis
*   **P** = **P**lanning and evaluation
*   **E** = **E**valuation of individual risks
*   **S** = **S**yndrome identification
*   **N** = **N**atural history of disease (completing it)
*   **C** = **C**auses and risk factors

---

#### **1. To Study Historically the Rise and Fall of Disease**
*   **Trend Tracking:** Epidemiology is used to study the disease profiles and time trends in human populations over short and long periods. 
*   **Future Projections:** By studying these trends, public health experts can make useful projections into the future and identify emerging health problems and their correlates.
*   *Clinical Relevance:* Recognizing that old diseases (e.g., smallpox) have been conquered while new ones (e.g., COVID-19, AIDS) are emerging, or tracking the rise of lifestyle diseases like coronary heart disease (CHD) alongside the decline of infectious diseases.

#### **2. Community Diagnosis**
*   **Quantification:** It refers to the identification and quantification of health problems in a community in terms of mortality and morbidity rates and ratios.
*   **Prioritization:** It helps to lay down priorities in disease control and prevention.
*   **Identifying At-Risk Groups:** It defines those individuals or groups who are at risk or in need of health care, factoring in social, cultural, and environmental characteristics.
*   *Clinical Relevance:* Acts as a baseline or benchmark for the future evaluation of health services, acting as the fundamental "diagnostic tool" of community medicine.

#### **3. Planning and Evaluation**
*   **Planning:** Essential for the rational allocation of limited financial and human resources. It guides the planning of medical care facilities (e.g., hospital beds), preventive services (e.g., immunization and screening programs), and research.
*   **Evaluation:** Any implemented measure must be evaluated to see if it effectively reduces disease frequency. It measures cost-effectiveness, the risks to recipients, and the overall benefit to the community.
*   *Clinical Relevance:* The development of randomized controlled trials (RCTs) has allowed for the scientific evaluation of treatment modalities, avoiding the waste of resources on ineffective interventions.

#### **4. Evaluation of Individual's Risks and Chances**
*   **Risk Measurement:** Epidemiologists calculate the absolute risk (incidence), relative risk, and attributable risk for a factor related to a disease.
*   *Clinical Relevance:* Estimating the risk of a mother bearing a child with Down's syndrome based on her age, or assessing the risk of lung cancer and CHD for smokers versus non-smokers.

#### **5. Syndrome Identification**
*   **Refining Clinical Pictures:** Medical syndromes are identified and refined by observing frequently associated findings in population groups.
*   **Correcting Misconceptions:** Epidemiological studies can differentiate conditions that were previously lumped together.
*   *Clinical Relevance:* The "poverty gradient" in certification helped differentiate gastric ulcers from duodenal ulcers. Similarly, epidemiological testing clarified the Patterson-Kelly syndrome (dysphagia associated with iron-deficiency anemia).

#### **6. Completing the Natural History of Disease**
*   **Broad Perspective:** A hospital physician only sees the "tip of the iceberg" (clinical cases). Epidemiology studies the entire spectrum of disease in the community, including subclinical and inapparent cases.
*   *Clinical Relevance:* An outstanding contribution of epidemiology was recognizing that one-third to two-thirds of all deaths due to ischemic heart disease are sudden (occurring in less than one hour)—a fact hospital studies missed because victims never reached the hospital. This directly led to the creation of intensive coronary care units.

#### **7. Searching for Causes and Risk Factors**
*   **Identifying Etiology:** By relating diseases to interpopulation differences and cohort attributes, epidemiology identifies the underlying causes and risk factors of diseases.
*   *Clinical Relevance:* Epidemiological studies successfully incriminated rubella as a cause of congenital defects, thalidomide as a teratogenic agent, and cigarette smoking as a major cause of lung cancer.

---

### **Summary Table: Uses of Epidemiology (J.N. Morris)**

| **Domain** | **Specific Epidemiological Use** | **Primary Goal** |
| :--- | :--- | :--- |
| **Health Status & Health Services** | 1. Study history of health/populations | Identify epidemics, endemics, and emerging disease trends over time. |
| | 2. Community diagnosis | Quantify health problems and prioritize them for prevention and control. |
| | 3. Examine working of health services | Plan preventive/curative services and conduct cost-effectiveness studies. |
| **Disease Etiology** | 4. Estimate individual risks and chances | Calculate incidence, relative risk, and attributable risk. |
| | 5. Identify syndromes | Define and refine syndromes by observing associated characteristics. |
| | 6. Complete the clinical picture | Conduct community studies to complete the natural history of disease. |
| | 7. Search for causes and risk factors | Establish causes and risk factors using comparison groups. |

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
