---
status: pending
tags: []
subject: Community Medicine
topic: OCCUPATIONAL HEALTH
up: 355
---

# What are the eligibility criteria for enrolment in ESI scheme? Write in brief the benefits available under ESI scheme during and after working tenure. What are the services available under medical benefits?

### [[ESI Act\|Employees State Insurance Act]], 1948

The **Employees' State Insurance (ESI) Act, 1948** is a pioneering piece of social legislation in India aimed at providing social security to workers against health-related contingencies. It is administered by the Employees State Insurance Corporation (ESIC).

### 1. Eligibility Criteria for Enrolment

The scheme applies to employees working in specific establishments who meet the wage ceiling requirements.

*   **Establishments Covered:**
    *   Non-seasonal factories employing **10 or more persons**.
    *   Extended to shops, hotels, restaurants, cinemas, road-motor transport undertakings, and newspaper establishments employing **10 or more persons** (previously 20).
    *   Private medical and educational institutions (in certain states).
    *   **Exclusions:** Mines, Railways, and Defence establishments are **not** covered under this act.

*   **Wage Ceiling:**
    *   Employees drawing wages up to **Rs. 21,000/- per month**.
    *   For persons with disabilities, the wage limit is **Rs. 25,000/- per month**.

*   **Contribution Rates (Revised w.e.f. 01.07.2019):**
    *   **Employee's Share:** **0.75%** of wages.
    *   **Employer's Share:** **3.25%** of wages.
    *   **Exemption:** Employees with a daily average wage of **Rs. 176/- or less** are exempted from their share of contribution, but the employer must still contribute their share.

---

### 2. Benefits Available Under ESI Scheme

The benefits are broadly classified into those available during service and those available after the tenure/unemployment.

#### A. Benefits During Working Tenure

The Act provides social protection through the following **7 major benefits**:

| Benefit Type | Description & Scale of Benefit |
| :--- | :--- |
| **1. Medical Benefit** | • **Full medical care** is provided to the insured person and their family members from day one of entering insurable employment.<br>• There is **no ceiling** on expenditure on the treatment of an insured person. |
| **2. Sickness Benefit** | • **Standard:** Cash payment at **70% of wages** for up to **91 days** in a year during certified illness.<br>• **Extended:** For 34 specified long-term diseases (e.g., TB, Cancer), cash benefit at **80% of wages** for up to **2 years**.<br>• **Enhanced:** Full wages (**100%**) for sterilization operations: **7 days** for Vasectomy and **14 days** for Tubectomy. |
| **3. Maternity Benefit** | • Paid at **100% of wages** (full average daily wages).<br>• Duration: **26 weeks** for confinement (delivery), **6 weeks** for miscarriage, and **4 weeks** for sickness arising from pregnancy. |
| **4. Disablement Benefit** | • **Temporary:** **90% of wages** as long as the disability lasts.<br>• **Permanent:** Life pension at **90% of wages** (or proportional to loss of earning capacity) determined by a Medical Board. |
| **5. Dependant's Benefit** | • Monthly pension to dependents (widow, children, parents) if the insured person dies due to employment injury.<br>• Rate: **90% of wages** shared among dependents. |
| **6. Funeral Expenses** | • A lump sum not exceeding **Rs. 15,000/-** is paid to the eldest surviving member or the person performing the last rites. |
| **7. Rehabilitation** | • Allowance granted for visiting Artificial Limb Centres for fitting aids/appliances. Rate is equal to Sickness Benefit rate. |

**Mnemonic for Benefits:** **M**edical **S**tudents **M**ust **D**o **D**aily **F**uneral **R**ites
*   **M**edical
*   **S**ickness
*   **M**aternity
*   **D**isablement
*   **D**ependants
*   **F**uneral
*   **R**ehabilitation

#### B. Benefits After Working Tenure / Unemployment

1.  **Rajiv Gandhi Shramik Kalyan Yojana (RGSKY):**
    *   This provides unemployment allowance to insured persons who lose their job involuntarily due to retrenchment, factory closure, or permanent invalidity (non-employment injury).
    *   **Benefit:** 50% of the wage for a maximum period of **2 years**.
    *   Medical care is also provided to the beneficiary and family during this period.

2.  **Medical Care for Retired/Disabled:**
    *   Insured persons who retire on superannuation or retire under VRS (Voluntary Retirement Scheme), or leave service due to permanent disability, can avail full medical care for themselves and their spouse.
    *   **Cost:** Payment of a nominal contribution of **Rs. 120/- per year** (Rs. 10 per month).

---

### 3. Services Available Under Medical Benefits

Medical benefit is the only benefit provided in **kind** (services) rather than cash. It includes "Full Medical Care" consisting of:

*   **Out-patient care:** Consultation and treatment through ESI dispensaries or panel clinics.
*   **Drugs and Dressings:** Free supply of necessary medicines.
*   **Diagnostic Services:** Pathological and radiological investigations.
*   **Specialist Services:** Consultation in all branches of medicine.
*   **In-patient Treatment:** Hospitalization in ESI hospitals or tie-up hospitals (including super-specialty treatment).
*   **Domiciliary Visits:** Doctor visiting the patient's home if necessary.
*   **Maternal & Child Health:** Antenatal, natal, postnatal care, and immunization services.
*   **Family Planning:** Services and supplies including sterilization.
*   **Emergency Services:** Available 24 hours.
*   **Ambulance Services:** For transportation of patients.
*   **Health Education:** Preventive health measures.
*   **Supply of Aids:** Spectacles, hearing aids, artificial limbs, dentures, spinal braces, etc., free of cost.

*Note: Medical care is provided via two systems:*
1.  **Direct System:** Through ESI hospitals and dispensaries run by the corporation/state.
2.  **Indirect (Panel) System:** Through registered private medical practitioners designated as Insurance Medical Practitioners (IMPs).

### Clinical Relevance
Doctors working in industrial areas must be aware of the **Notifiable Occupational Diseases** under the Factories Act and ESI Act. If a worker presents with conditions like **Silicosis**, **Lead Poisoning**, or **Occupational Dermatitis**, they are entitled to Disablement Benefits. Accurate medical certification by the treating physician is crucial for the worker to claim Sickness and Disablement benefits.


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
