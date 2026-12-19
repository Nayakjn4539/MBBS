---
status: pending
tags: []
subject: Community Medicine
topic: OCCUPATIONAL HEALTH
up: 354
---

# In an accident in a factory, a male worker lost his left lower limb below thigh. Enumerate the benefits he is entitled to under ESI Act. In case of death of the worker what are the benefits his family is entitled to get? What are the steps to be taken to prevent future occurrence?

### Benefits Entitled to the Injured Worker Under [[ESI Act|ESI Act, 1948]]

The Employees' State Insurance Act, 1948 provides comprehensive social security. For a male worker who has lost his left lower limb below the thigh due to an employment injury, the following benefits are applicable:

| Benefit Category | Description & Entitlement |
| :--- | :--- |
| **1. [[ESI Act\|Medical Benefit]]** | • **Full Medical Care:** Free treatment including hospitalization, drugs, and specialist consultation.<br>• **Specific to Injury:** Free supply of **Artificial Limbs** (prosthetics) and necessary appliances (e.g., crutches, wheelchair) to the insured person who loses a limb.<br>• **Duration:** Available from day one of entering insurable employment. |
| **2. Disablement Benefit** | • **Temporary Disablement Benefit:** Cash payment at **90% of average daily wages** as long as the temporary disability lasts (during the healing period of the stump) and the worker is unable to work.<br>• **Permanent Disablement Benefit:** Since the limb is lost, this is a permanent disability. He is entitled to a **Life Pension** (cash). The rate is calculated based on the loss of earning capacity determined by a **Medical Board**. For total permanent disablement, it is approx. 90% of wages; for partial (like limb loss), it is proportional to the loss of earning capacity. |
| **3. Rehabilitation Benefit** | • **Vocational Rehabilitation:** Training at Vocational Rehabilitation Centres.<br>• **Physical Rehabilitation:** If admitted to an artificial limb center for the fitting/replacement of the limb, he is entitled to a **Rehabilitation Allowance** (100% of daily average wage) for each day of admission. |
| **4. Sickness Benefit** | • Though primarily for sickness, if required, cash benefit at **70% of wages** is available for up to 91 days in a year (provided contribution conditions are met). |

---

### Benefits Entitled to the Family (In Case of Worker's Death)

If the accident results in the death of the worker due to employment injury, the "dependants" are entitled to the following:

**1. Dependants' Benefit**
*   **Nature:** Periodical pension payment.
*   **Rate:** Equivalent to **90% of the average daily wages** of the deceased worker.
*   **Beneficiaries & Duration:**
    *   **Widow:** For life or until remarriage.
    *   **Children:** Sons up to age 25; Daughters up to age 25 or until marriage (whichever is earlier).
    *   **Infirm Children:** If infirm at birth, benefit continues as long as infirmity lasts.

**2. Funeral Expenses**
*   A lump sum cash payment is payable to the eldest surviving member of the family or the person who incurs the expenditure.
*   **Amount:** Not exceeding **Rs. 15,000/-**.

**3. Medical Benefit for Dependants**
*   The family members continue to be eligible for medical care.

> **Mnemonic for ESI Benefits:** **"Dr. S.M. D.F.R"**
> *   **D**ependants' Benefit
> *   **R**ehabilitation Allowance
> *   **S**ickness Benefit
> *   **M**aternity Benefit (Not applicable here, but part of the Act)
> *   **D**isablement Benefit
> *   **F**uneral Expenses
> *   **R**ajiv Gandhi Shramik Kalyan Yojana (Unemployment allowance)

---

### Steps to Prevent Future Occurrence (Prevention of [[Web of Causation of Accidents\|Industrial Accidents]])

Prevention requires a multidisciplinary approach involving medical, engineering, and administrative measures.

#### A. Medical Measures
1.  **[[Pre-placement Examination]]:** Ensure **Ergonomics** (fitting the worker to the job). Do not assign jobs involving heavy machinery to workers with physical limitations (e.g., poor vision, epilepsy).
2.  **Periodical Examination:** Regular health checkups to detect physiological fatigue or stress that may predispose to accidents.
3.  **Detection of Accident Proneness:** Identifying workers who repeatedly commit unsafe acts or have psychological stress factors.

#### B. Engineering and Environmental Measures
1.  **Proper Design & Layout:** ensuring adequate floor space (minimum **500 cu. ft** per worker) to prevent overcrowding.
2.  **Fencing of Machinery:** Strict enforcement of the **Factories Act, 1948** regarding encasing moving parts, fencing dangerous machines, and using safety guards.
3.  **Maintenance:** Regular checking of boilers, cranes, and hoists to prevent mechanical failure.
4.  **Environmental Control:**
    *   **Illumination:** Adequate lighting to prevent visual errors (minimum 6–12 foot candles for regular work).
    *   **Temperature/Ventilation:** Controlling heat and humidity to prevent fatigue and heat syncope.
    *   **Noise Control:** Reducing noise levels to allow clear communication of warnings.

#### C. Administrative and Educational Measures
1.  **Safety Education:** Training workers on safe operating procedures and the importance of using **Personal Protective Equipment (PPE)**.
2.  **Safety Officer:** Appointment of a Safety Officer is mandatory in factories employing **1,000 or more workers**.
3.  **Reporting and Analysis:** Proper notification of all accidents and analyzing the root cause to implement corrective actions.
4.  **Psychological Environment:** Reducing shift-work stress and maintaining good human relations to prevent mental fatigue and negligence.

> [!warning] Diagram Alert
> Flowchart showing the triad of accident prevention: Human Factors (Host) <-> Environmental Factors (Environment) <-> Agent Factors (Machine/Chemical)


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
