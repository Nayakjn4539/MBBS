---
status: Exam2
tags: []
subject: Community medicine
topic: Aetcom
up: 648
---

# Explain Patient centered care

# Patient-Centered Care

> [!warning] Diagram Alert
> Flowchart showing the triad of Patient-Centered Care: Effective Communication, Ethical Medical Practice, and Protection of Patient Rights

Patient-centered care is the cornerstone of modern medical practice, emphasizing that the physician must treat the *patient* as a whole, rather than just treating the *disease*. It integrates clinical expertise with a deep understanding of the patient's psychosocial, cultural, and emotional background. 

### 1. The Three Planes of Doctor-Patient Communication
Effective communication is vital to establish a strong doctor-patient relationship and bridge the "social distance" between the practitioner and the patient. 

| Plane of Communication | Key Features & Implementation |
| :--- | :--- |
| **Emotional Plane** | Give a sympathetic ear to complaints. Build mutual trust to break down emotional barriers. *Humour* is considered the best icebreaker for a patient frozen by fear and anxiety. |
| **Cultural Plane** | Be aware of the community's cultural concepts of health and disease (e.g., "hot" and "cold" foods). Do not unnecessarily challenge deep-rooted harmless beliefs; instead, couch scientific advice in terms that fit existing cultural patterns. |
| **Intellectual Plane** | Avoid complex medical jargon. Translate scientific concepts into the local language and ensure the teaching is completely within the mental capacity of the audience. |

**Mnemonic to remember the 3 Planes (ICE):**
*<u>I</u>ndian <u>C</u>urries <u>E</u>xcite!*
**I**ntellectual, **C**ultural, **E**motional.

### 2. Safeguarding Patient Rights
Patient-centered care mandates absolute respect for the fundamental rights of the patient, which are also legally protected under the Consumer Protection Act (CPA).

*   **Right to Information:** Full disclosure regarding the diagnosis, treatment plan, and available healthcare services.
*   **Right to Informed Consent:** The patient has absolute autonomy to accept or refuse any treatment, participation in human experimentation, or life-support systems.
*   **Right to Confidentiality:** Complete privacy regarding their medical illness and personal data during and after treatment.
*   **Right to Professional Details:** Knowing the qualifications of the treating professionals.
*   **Right to Safety & Emergency Care:** Prompt treatment in emergencies and safety from medical errors and malpractice.
*   **Right to Medical Records:** Easy access to copies of their own medical data and the right to choose and seek a second opinion.

**Mnemonic for Patient Rights (SECRET):**
**S**afety from malpractice
**E**mergency care access
**C**onfidentiality and privacy
**R**ecords and second opinion
**E**xplanation of diagnosis (Information)
**T**rue informed consent

### 3. The Counseling Process (GATHER Approach)
Counseling is a core component of patient-centered care, empowering the patient to make voluntary, informed decisions rather than simply passively following a doctor's orders.

*   **G**reet the client, make them comfortable, and give them your full attention.
*   **A**sk about and ascertain their needs, problems, and reasons for the visit.
*   **T**ell them about the merits, demerits, logistics, and costs of different medical options.
*   **H**elp the client make a voluntary and informed decision.
*   **E**xplain and educate them fully on the chosen action or method.
*   **R**eturn for a follow-up visit to ensure continuous care.

### 4. Ethical and Psychosocial Dimensions
*   **Transition to Social Ethics:** Modern medical codes have evolved to give utmost importance to social justice, individual autonomy, and shared decision-making. Patients today share or replace the physician in determining what is ethically acceptable.
*   **The "Sick Role":** Understand that a patient assumes a temporary "sick role" where they are exempt from normal social responsibilities but are obligated to seek competent medical care and actively cooperate with the physician to get well.

### Clinical Relevance
*   **Improves Treatment Compliance:** A doctor who talks the language of the people and respects their culture experiences significantly lower default rates and higher compliance with long-term dietary or medication regimens (e.g., in hypertension or diabetes).
*   **Prevents "White Coat Syndrome":** A sympathetic, patient-centered approach reduces the conditioned fear response that artificially spikes a patient's blood pressure in the clinical setting.
*   **Mitigates Legal Risks:** Good communication, transparency, and documented informed consent are the most robust defenses against medical negligence suits under the Consumer Protection Act.
*   **Psychoneuroimmunology (The Placebo Effect):** A patient’s psychological state and their trust in the physician directly impact their immune system. High morale and positive expectations fostered by a comforting doctor lead to better healing and surgical outcomes.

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
