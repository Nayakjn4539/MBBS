---
status: pending
tags: []
subject: Community medicine
topic: Aetcom
up: 645
---

# Enlist the rights of the patient

### Rights of the Patient

The rights of a patient are fundamental principles ensuring ethical, humane, and legally sound medical care. Under the Consumer Protection Act and medical ethics guidelines, patients are granted specific rights to protect their well-being, autonomy, and dignity.

> [!warning] Diagram Alert
> A radial flowchart depicting the patient at the center, surrounded by interconnected nodes of their core rights such as Consent, Privacy, Information, Safety, and Emergency Care

#### 1. Fundamental Rights of the Patient
According to standard healthcare and ethical guidelines, every patient is entitled to the following core rights:

1. **Right to Information:** Complete information regarding available healthcare services, their specific diagnosis, and the proposed treatment plan.
2. **Right to Know the Professionals:** Information about the identity, qualifications, and roles of the doctors and professionals involved in their care.
3. **Right to Safety:** Protection and safety from medical errors, negligence, and malpractice.
4. **Right to Confidentiality and Privacy:** Strict maintenance of privacy during examination and absolute confidentiality of their medical and personal details.
5. **Right to Emergency Care:** Prompt and immediate life-saving treatment in an emergency, without administrative or financial delays.
6. **Right to Medical Records:** The right to obtain copies of their own medical records and investigation reports upon request.
7. **Right to Informed Consent:** No procedure, specific treatment, or test can be done without explicit, informed consent from the patient.
8. **Right to Refuse Research:** Absolute right to refuse participation in any human experimentations, clinical trials, or research studies.
9. **Right to Know Hospital Rules:** Proper briefing regarding the rules and regulations of the hospital that apply to them and the facilities they can obtain.
10. **Right to a Second Opinion:** The freedom to choose their doctor and seek a second medical opinion regarding their disease and treatment.
11. **Right to Complain and Compensation:** The right to lodge grievances, have them redressed, and receive compensation for medical negligence within a reasonably short time.
12. **Right to Dignity:** To be treated with utmost respect and dignity, entirely free from any form of discrimination.
13. **Right regarding Deceased:** Timely release of a dead body commensurate to legal protocols, without holding it hostage for pending bills.

---

#### 2. Mnemonic to Remember Patient Rights

> **Mnemonic:** Medical bills often leave patients with **"CREDIT SCARS"**! 

*   **C** - **C**onsent (*Informed consent before procedures*)
*   **R** - **R**ecords (*Right to obtain copies of medical records*)
*   **E** - **E**mergency Care (*Prompt life-saving treatment*)
*   **D** - **D**ignity (*Treatment with respect, without discrimination*)
*   **I** - **I**nformation (*About diagnosis, treatment, and treating doctors*)
*   **T** - **T**ime-bound compensation (*Right to complain and seek redressal*)
*   **S** - **S**afety (*Protection from malpractice and errors*)
*   **C** - **C**onfidentiality (*Total privacy of health status*)
*   **A** - **A**void Experiments (*Refusal to participate in research*)
*   **R** - **R**ules (*Information about hospital policies*)
*   **S** - **S**econd Opinion (*Freedom to consult another doctor*)

---

#### 3. Practical Application of Patient Rights

| **Category of Right** | **Practical Application / Expectation in a Clinical Setting** |
| :--- | :--- |
| **Autonomy & Choice** | The patient can legally say "NO" to a surgery or a clinical trial even if the doctor believes it is beneficial. They can also demand discharge against medical advice (DAMA). |
| **Information & Transparency** | Doctors must explain the side effects of medications, the exact stage of the disease, and the names of the surgical team operating on them. |
| **Privacy** | Use of screens/curtains during physical examinations. Doctors cannot discuss a patient's HIV or STD status with unauthorized individuals. |
| **Grievance Redressal** | Patients have the legal backing of the *Consumer Protection Act (COPRA)* to file suits against hospitals for medical negligence without paying heavy court fees. |

#### 4. Clinical Relevance & Medico-Legal Importance
*   **Consumer Protection Act (COPRA) 1986:** Healthcare services (except those rendered completely free of charge to all) fall under the ambit of COPRA. Violation of a patient's right to safety (e.g., leaving a sponge in the abdomen) or information leads to heavy financial compensation awarded by District, State, or National Consumer Forums.
*   **Informed Consent:** Performing a surgery without informed consent is considered *battery/assault* in the court of law, not just negligence. 
*   **Emergency Care:** Supreme Court rulings mandate that in medico-legal cases (MLC) or emergencies (like road traffic accidents), the fundamental *Right to Life (Article 21)* supersedes administrative procedures. Treatment must be initiated instantly.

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
