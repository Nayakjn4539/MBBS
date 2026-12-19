---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH CARE OF THE COMMUNITY
up: 443
---


# CENTRAL GOVERNMENT HEALTH SCHEME (CGHS)

The **Central Government Health Scheme (CGHS)**, originally known as the *Contributory Health Service Scheme*, was introduced in **New Delhi** in **1954**. It is a health facility scheme for Central Government employees and their dependents.

### **Core Principles**
*   **Objective:** To provide comprehensive medical care to Central Government employees and their families.
*   **Philosophy:** It operates on the principle of **cooperative effort** by the employee and the employer to their mutual advantage.
*   **Nature:** It is a **contributory scheme** (employees pay a contribution).

---

### **Beneficiaries**
Initially designed for current employees, the scope has expanded significantly over the years. Current beneficiaries include:
1.  All Central Government employees.
2.  **Retired** Central Government servants (Pensioners).
3.  Widows receiving family pension.
4.  Members of Parliament (MPs).
5.  Ex-Governors and retired Judges.
6.  Employees of certain **autonomous organizations**.
7.  Freedom fighters.

---

### **Facilities Provided**
The scheme offers comprehensive health services through a network of **dispensaries** (now called Wellness Centres) and **empanelled hospitals**.

**Mnemonic for Services: "DOCTORS"**
*   **D** - **Domiciliary visits:** Doctors visit patients at home if necessary.
*   **O** - **OPD Care:** Out-patient care through a network of dispensaries/wellness centres.
*   **C** - **Consultation:** Specialist consultation at polyclinics or hospitals.
*   **T** - **Tests:** Laboratory and X-ray investigations.
*   **O** - **Operation/Hospitalization:** Facilities at Government and recognized (empanelled) private hospitals.
*   **R** - **Reproductive Health:** Antenatal, natal, postnatal services, and Family Welfare services.
*   **S** - **Supplies:** Supply of necessary drugs and dressings; Supply of optical and dental aids at reasonable rates.

> **Note:** Emergency treatment is covered, and pediatric services including [[Influenza#Immunization|immunization]] are integral parts of the scheme.

---

### **Systems of Medicine**
The CGHS does not restrict itself to Allopathy. It embraces the concept of medical pluralism by providing services in:
*   **Allopathic**
*   **Homeopathic**
*   **Ayurvedic**
*   **Unani**
*   **Siddha** and **Yoga**
This falls under the umbrella of [[Family physician|AYUSH]] services.

---

### **Organization and Administration**
*   **Coverage:** The scheme started in Delhi but has expanded to over **72 cities** including Mumbai, Kolkata, Chennai, Bangalore, Hyderabad, etc..
*   **Infrastructure:** It operates through:
    *   **Wellness Centres:** 417+ units across the country (329 Allopathic and 88 AYUSH).
    *   **Empanelled Hospitals:** Over 1403 hospitals (including Eye Care and Dental Clinics) and 272 Diagnostic Centres.
*   **Administration:** It is administered by the **Directorate General of Health Services (DGHS)** under the **Ministry of Health and Family Welfare**.

> [!warning] Diagram Alert
> Flowchart showing the referral system in CGHS: Wellness Centre (Primary) -> Polyclinic/Govt Specialist (Secondary) -> Empanelled Private Hospital/Tertiary Govt Hospital (Tertiary)

### **Clinical Relevance**
*   **Referral System:** The CGHS functions on a strict referral system (except in emergencies). A patient must first visit the Dispensary/Wellness Centre. If the Medical Officer cannot manage the case, they refer the patient to a specialist or an empanelled hospital.
*   **Cashless Service:** For pensioners, the treatment at empanelled private hospitals is generally cashless (the hospital bills the CGHS directly), which significantly reduces the financial burden on the elderly.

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
