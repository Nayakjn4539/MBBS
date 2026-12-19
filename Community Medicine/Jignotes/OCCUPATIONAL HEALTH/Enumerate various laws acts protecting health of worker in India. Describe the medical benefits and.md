---
status: pending
tags: []
subject: Community Medicine
topic: OCCUPATIONAL HEALTH
up: 349
---

# Enumerate various laws/ acts protecting health of worker in India. Describe the medical benefits and their modes of provision to the beneficiary under ESI act.

### Laws Protecting Health of Workers in India

The Indian Constitution and various legislative acts provide a framework to safeguard the health, safety, and welfare of workers. The key acts include:

1.  **[[Factories Act#The Factories Act, 1948|The Factories Act, 1948]]**: Focuses on health, safety, welfare, working hours, and employment of young persons in factories.
2.  **The Employees State Insurance Act, 1948 (ESI Act)**: A social security legislation providing cash and medical benefits.
3.  **The Workmen’s Compensation Act, 1923**: Provides compensation for employment-related injuries/death.
4.  **The Mines Act, 1952**: Regulations for safety and health in mines.
5.  **The Plantations Labour Act, 1951**: Covers workers in tea, coffee, rubber plantations.
6.  **The Maternity Benefit Act, 1961**: Regulates employment of women before/after childbirth.
7.  **The Child Labour (Prohibition and Regulation) Act, 1986**: Prohibits employment of children in hazardous occupations.
8.  **The Beedi and Cigar Workers (Conditions of Employment) Act, 1966**.
9.  **The Atomic Energy Act, 1973**: Protection against radiation hazards.

> **Mnemonic for Laws:** **"My Factory Workers Eat Choco-Pie"**
> *   **M**ines Act
> *   **F**actories Act
> *   **W**orkmen's Compensation Act
> *   **E**SI Act
> *   **C**hild Labour Act
> *   **P**lantation Labour Act

---

### Medical Benefit Under ESI Act

The [[ESI Act\|Medical Benefit]] is one of the major benefits provided under the ESI Act. It consists of full medical care, free of cost, to the insured person and their family members from the day the worker enters insurable employment.

**Key Features of Medical Benefit:**
*   **Comprehensive Care:** There is **no ceiling on expenditure** on the treatment of an insured person.
*   **Coverage:** It covers sickness, employment injury, and maternity.
*   **Extension:** Medical care is also extended to the families of workers.

**Services Included in Medical Benefit:**
1.  **Out-patient care:** Ambulatory treatment.
2.  **Supply of drugs and dressings.**
3.  **Specialist services:** In all branches of medicine.
4.  **Diagnostic services:** Pathological and radiological investigations.
5.  **Domiciliary services:** Doctors visiting patients at home if necessary.
6.  **Maternal Care:** Antenatal, natal, and postnatal services.
7.  **Immunization** and Family Planning services.
8.  **Emergency services** and Ambulance services.
9.  **In-patient treatment:** Hospitalization.
10. **Health Education.**

**Additional Medical Facilities:**
*   Supply of artificial limbs, dentures, spectacles, and hearing aids (often for employment injury cases).
*   Special appliances like hernia belts, spinal braces, and walking calipers.

---

### Modes of Provision of Medical Benefit

The medical care under the ESI Scheme is delivered through two main systems:

#### 1. Direct Pattern (Service System)
In this system, the ESI Corporation or State Government directly sets up hospitals and dispensaries with full-time staff.
*   **Service Dispensaries:** Established in areas with a concentration of **1,000 or more** employee family units. These have full-time medical and paramedical personnel.
*   **Part-time ESI Dispensaries:** Established in areas where there are **less than 750** employee family units.
*   **Mobile Dispensaries:** Established for residential concentrations of employees scattered over long distances.

#### 2. Indirect Pattern (Panel System)
This is adopted in areas where ESI infrastructure (hospitals/dispensaries) is not available.
*   **[[ESI Act|Insurance Medical Practitioners]] (IMPs):** Private medical practitioners are registered and designated as IMPs to provide medical care.
*   **Clinics:** Treatment is provided at the clinics of these private practitioners.
*   **Remuneration:** IMPs are paid remuneration (capitation fee) quarterly based on the number of family units attached to them.

#### 3. Hospitalization and Specialist Care
*   **ESI Hospitals:** Dedicated hospitals built for ESI beneficiaries.
*   **Tie-up Arrangements:** For super-specialty treatment not available in ESI hospitals, patients are referred to advanced government or private empanelled medical institutions. The ESI Corporation bears the cost, even for treatment outside the state if necessary.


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
