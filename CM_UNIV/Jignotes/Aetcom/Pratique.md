---
status: pending
tags: []
subject: Community medicine
topic: Aetcom
up: 646
---

# Pratique

# **<u>Ethical Medical Practice & Communication (AETCOM)</u>**

In the context of the Attitude, Ethics, and Communication (AETCOM) module, **Medical Practice** (*Pratique*) is governed by strict moral principles, legal frameworks, and effective communication strategies. 

## **1. Core Concepts: Ethics vs. Etiquette**
A professional medical practice requires a balance of both ethics and etiquette.

| Feature | *Medical Ethics* | *Medical Etiquette* |
| :--- | :--- | :--- |
| **Definition** | Moral principles guiding the doctor-patient relationship and obligations to the state. | Code of conduct, courtesy, and behavior between medical professionals. |
| **Focus** | Patient welfare, autonomy, and justice. | Professional harmony and mutual respect. |
| **Violation** | Can lead to legal action, penal erasure, or loss of license. | Usually leads to professional unpopularity rather than legal punishment. |

## **2. The Doctor-Patient Relationship & Communication**
Effective communication is the cornerstone of clinical practice. To build a successful doctor-patient relationship, a physician must communicate across three distinct planes:

1. **Emotional Plane:** Giving a sympathetic ear to the patient's complaints. Breaking emotional barriers establishes mutual trust and quick rapport.
2. **Cultural Plane:** Understanding the local customs and social organization. For example, framing scientific advice within existing cultural beliefs (like "hot" and "cold" foods) increases patient confidence and compliance.
3. **Intellectual Plane:** Bridging the "social distance" between a sophisticated practitioner and an illiterate patient by avoiding scientific jargon and speaking in the local vernacular.

**Mnemonic to remember the planes of communication:** **ICE**
*   **I**ntellectual 
*   **C**ultural
*   **E**motional

> [!warning] Diagram Alert
> A triangular flowchart illustrating the Doctor-Patient Relationship at the center, surrounded by the three intersecting nodes: Emotional Plane, Cultural Plane, and Intellectual Plane, leading to 'Enhanced Patient Compliance'

## **3. Professional Misconduct (Infamous Conduct)**
Under the MCI Act 1956, "infamous conduct" refers to serious professional misconduct that can result in **Penal Erasure** (temporary or permanent removal of the doctor's name from the medical register). 

**Mnemonic to remember MCI Misconducts:** **A BAD DOCTOR**
*   **A** - **A**dultery or improper conduct with a patient.
*   **B** - **B**reaking confidentiality (Disclosing secrets of a patient, except in a court of law, for notifiable diseases, or serious community risk).
*   **A** - **A**bortion performed illegally or enabling an unqualified person to perform it.
*   **D** - **D**rugs and Cosmetics Act violations.
*   **D** - **D**isplaying unusually large signboards or advertising to solicit practice.
*   **O** - **O**mitting to maintain medical records (must be kept for 3 years and provided within 72 hours of request).
*   **C** - **C**onviction by a Court of Law.
*   **T** - **T**outs or agents used for procuring patients.
*   **O** - **O**mitting to take written informed consent.
*   **R** - **R**efusal to treat on religious grounds alone (e.g., refusing birth control, MTP, or circumcision).

## **4. Medical Negligence & Malpractice**
Medical negligence is defined as the failure to act in accordance with the standards of reasonably competent medical men at the time. 

*   **The Bolam Test:** The standard of care is based on the ordinary skilled man exercising and professing to have that special skill.
*   **Components of Negligence:** 
    1. **Duty of care** in deciding whether to undertake the case.
    2. **Duty of care** in deciding what treatment to give.
    3. **Duty of care** in the administration of that treatment.
*   **Consumer Protection Act (COPRA):** Enacted in 1986, it provides an alternative, quick, and economic remedy for patients to file grievances against deficient medical services. District, State, and National Consumer Courts handle claims based on the compensation amount demanded.

## **5. Rights of the Patient**
Every medical practice must respect the fundamental rights of the consumer/patient:
1. Right to **information** regarding diagnosis, treatment, and available healthcare services.
2. Right to **safety** from errors and malpractice.
3. Right to **confidentiality** and privacy.
4. Right to **prompt treatment** in an emergency.
5. Right to get copies of **medical records**.
6. Right to **informed consent**.
7. Right to **refuse** participation in human experimentation or research.
8. Right to seek a **second opinion**.

**Clinical Relevance:** 
In everyday medical practice, adhering to AETCOM principles directly reduces the risk of litigation under COPRA and prevents allegations of medical negligence. Utilizing the **GATHER** approach (*Greet, Ask, Tell, Help, Explain, Return*) during patient counseling ensures informed consent is properly obtained and patient autonomy is respected. Integrating emotional and cultural intelligence into clinical communication significantly improves treatment adherence, particularly in chronic diseases like Tuberculosis (DOTS) and Hypertension.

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
