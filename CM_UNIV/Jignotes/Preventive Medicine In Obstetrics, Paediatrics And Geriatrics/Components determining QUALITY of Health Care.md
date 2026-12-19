---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 349
---

# Components determining QUALITY of Health Care

### **The Core Components of Health Care Quality**

The rating and evaluation of health care quality, particularly in the fields of Obstetrics, Paediatrics, and Geriatrics, are determined by three fundamental components of assessment ``:

| **Quality Component** | **Description & Focus** | **Examples in Clinical Practice** |
| :--- | :--- | :--- |
| **<u>Structure Quality</u>** | Evaluates whether physical facilities, equipment, manpower, and organizational settings meet expert-accepted standards ``. | Provision of adequate personnel density per patient, 24/7 First Referral Units (FRUs), and functional newborn care corners ``. |
| **<u>Process Quality</u>** | Assesses operating processes, diagnostic procedures, clinical management, care, and prevention activities ``. Verifies if resources are rationally utilized ``. | Adherence to standard treatment protocols, frequency of ANC check-ups, and proper implementation of the "5 Cleans" during delivery ``. |
| **<u>Product / Outcome Quality</u>** | Focuses on the end results of medical treatment relative to the patient's state of health ``. | Measurable benefits like improved survival (reduced MMR/IMR), or reduction in the "*5 Ds*" (disease, discomfort, dissatisfaction, disability, and death) ``. |

> [!warning] Diagram Alert
> Flowchart illustrating the components of Health Care Quality: Structure (Facilities/Manpower) -> Process (Clinical Care/Management) -> Outcome/Product (Patient Health Status)

### **Essential Characteristics Determining Quality of Care**

For any health care system to deliver high-quality services, it must successfully embody the following essential characteristics ``:

1.  **Appropriateness (Relevance):** The service provided must be genuinely needed in relation to essential human needs, priorities, and national policies ``.
2.  **Adequacy:** The service must be sufficiently proportionate to the workload and health requirement of the community ``. 
3.  **Accessibility:** The proportion of the given population that can realistically use a specified facility without facing physical, economic, or socio-cultural barriers ``.
4.  **Availability:** An optimal ratio between the population of an administrative unit and the health facility (e.g., doctor-population ratio or bed-population ratio) ``.
5.  **Acceptability:** The services designed must be socially and culturally acceptable to the recipients to ensure full utilization ``.
6.  **Affordability:** The cost of health care should be well within the financial means of both the individual and the state ``.
7.  **Comprehensiveness:** There must be an optimal mix of preventive, curative, promotive, and rehabilitative services ``.
8.  **Effectiveness & Efficiency:** *Effectiveness* measures how well the underlying problem is prevented or alleviated, while *Efficiency* measures how well resources (money, men, material, and time) are utilized to achieve that effectiveness ``.

> **💡 Mnemonic to remember the characteristics of Quality Care:**
> "*<u>A</u>ll <u>A</u>ngry <u>A</u>liens <u>A</u>lways <u>A</u>ttack <u>E</u>very <u>E</u>xtraterrestrial <u>C</u>at*"
> *   **A** - **A**ppropriateness
> *   **A** - **A**dequacy
> *   **A** - **A**ccessibility
> *   **A** - **A**vailability
> *   **A** - **A**cceptability
> *   **E** - **E**ffectiveness
> *   **E** - **E**fficiency
> *   **C** - **C**omprehensiveness

### **Quality Indicators Specific to Obstetrics and Paediatrics**

In the context of Maternal and Child Health (MCH), the quality of maternity and pediatric services is continuously monitored and evaluated through specific indicators ``:

*   **Mortality Rates:** The maternal mortality rate (MMR), direct obstetric rate, and indirect obstetric rate are extremely fine, sensitive measures of the quality of maternity services ``.
*   **Process Quality Indicators (under RCH programmes)** ``:
    *   Number of antenatal cases registered (total and at <12 weeks of gestation).
    *   Number of pregnant women who received at least 3 to 4 antenatal check-ups.
    *   Number of high-risk pregnant women identified and referred.
    *   Number of pregnant women administered 2 doses of TT injections and IFA prophylaxis.
    *   Number of deliveries supervised by trained vs. untrained birth attendants.
    *   Number of newborns with accurately recorded birth weights.
    *   Number of women given 3 post-natal check-ups.

### **Clinical Relevance & Medical Audit**

In modern preventive medicine, evaluating the quality of care is executed through a **Medical Audit** ``. This is an objective, systematic evaluation of the quality of medical care through the rigorous analysis of medical records by a committee comprising the medical staff itself ``. In Obstetrics and Geriatrics, maintaining *structure quality* (like establishing blood storage and surgical capabilities) and adhering to *process quality* (like evidence-based management of hypertension and diabetes) minimizes professional and administrative bottlenecks ``. This guarantees a superior *product quality*, ultimately reflected in the drastic reduction of perinatal, neonatal, and maternal mortality ``.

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
