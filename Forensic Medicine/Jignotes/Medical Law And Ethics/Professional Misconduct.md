---
status: Done
tags: []
subject: Forensic Medicine
topic: Medical Law And Ethics
up: 11
---

# Professional Misconduct

### Definition
**Professional Misconduct**, also known as **Infamous Conduct in a Professional Respect**, is defined as any conduct by a medical practitioner which might be reasonably regarded as **disgraceful or dishonourable** by his professional brethren of good repute and competence.

It involves an **abuse of professional position**. It is not merely a violation of law but a violation of the Medical Ethics code.

### The Warning Notice
The State Medical Council (SMC) and the National Medical Commission (NMC/MCI) issue a **Warning Notice** to all registered practitioners. This serves as a guideline for offenses that constitute professional misconduct. However, this list is **not exhaustive**; the council can judge other acts as misconduct based on circumstances.

### Common Acts of Professional Misconduct
The infamous conduct usually falls into the **"6 A's"**:
1.  **A**dultery
2.  **A**dvertising
3.  **A**bortion (Illegal)
4.  **A**ssociation (Covering)
5.  **A**ddiction
6.  **A**lcohol

#### Detailed Classification of Misconduct
**1. Adultery (Improper Conduct)**
*   Abusing professional position to commit adultery or maintain an improper emotional/sexual relationship with a patient.
*   **Note:** "A patient must not become a mistress, but a mistress may become a patient."

**2. Advertising**
*   Directly or indirectly soliciting patients.
*   Using large signboards, adding non-recognized titles, or boasting of cures/success rates in the lay press.
*   **Exceptions (Permitted Announcements):**
    *   Starting practice.
    *   Change of address.
    *   Temporary absence/resumption of duty.
    *   Disposal of practice.
    *   *Condition:* These must be small, modest, and not contain photos.

**3. Abortion (Illegal)**
*   Performing or aiding in criminal abortion (violation of MTP Act).

**4. Association (Covering)**
*   Assisting or enabling an unqualified person (quack) to practice medicine.
*   Using an unqualified person to perform tasks requiring professional discretion (e.g., surgery) under the doctor's protection.
*   Issuing certificates of efficiency to unqualified persons.

**5. Addiction and Alcohol**
*   Practicing medicine while under the influence of alcohol or drugs.
*   Prescribing narcotic/psychotropic drugs without medical indication.

**6. Certificates (False Certificates)**
*   Issuing false, misleading, or improper medical certificates (e.g., for leave, insurance, passport, court attendance).
*   **Medicolegal Aspect:** Issuing a false certificate is punishable under **Sec 197 IPC**.

**7. Dichotomy (Fee Splitting)**
*   Receiving or giving commissions, rebates, or bonuses for referring patients to other doctors, labs, or chemists.
*   This is colloquially known as "Cut Practice."

**8. Professional Secrecy**
*   Willful disclosure of a patient's secrets without consent or legal justification (Privileged Communication).

**9. Sex Determination**
*   Performing prenatal sex determination tests to aid female foeticide (Violation of PCPNDT Act).

**10. Medical Records Violations**
*   Failure to maintain indoor records for **3 years**.
*   Refusal to provide records to the patient/legal representative within **72 hours**.

**11. Other Offences**
*   Not displaying the **Registration Number** in the clinic and on prescriptions.
*   Refusal to treat on religious grounds.
*   Selling Schedule 'H' & 'L' drugs to the public (open shop).
*   Not notifying **Notifiable Diseases** to public health authorities.

---

### Disciplinary Action
The State Medical Council acts as a distinct disciplinary body (Medical Court). Upon receiving a complaint or taking *suo moto* cognizance:

1.  **Inquiry:** The council holds an inquiry where the doctor is given a chance to be heard.
2.  **Punishment:** If found guilty, the following actions are taken:
    *   **Warning:** For minor offenses.
    *   **Temporary Erasure:** Suspension of registration for a specific period.
    *   **Penal Erasure:** Removal of the name from the medical register permanently. This is known as the **"Professional Death Sentence"** as it deprives the doctor of the right to practice.

**Appeal:**
*   A doctor aggrieved by the SMC decision can appeal to the **Central Government** (which consults the National Medical Commission/MCI).

---

### Difference between Professional Misconduct and Negligence
This table is crucial for exams.

| Feature | Professional Misconduct | [[Medical Negligence]] |
| :--- | :--- | :--- |
| **Definition** | Violation of Code of Medical Ethics (Disgraceful conduct). | Absence of reasonable care and skill resulting in damage. |
| **Duty of Care** | Need not be present. | Must be present. |
| **Damage/Injury** | Need not be present (e.g., advertising). | Must be present (physical/financial). |
| **Adjudication** | Tried by **State Medical Council**. | Tried by **Civil/Consumer/Criminal Courts**. |
| **Punishment** | Warning or Erasure of Name (Penal Erasure). | Fine (Compensation) or Imprisonment. |
| **Appeal** | To Central Govt/NMC. | To Higher Courts. |

---

### Mnemonic
To remember the causes of Infamous Conduct: **"6 A's DC"**

*   **A**dultery
*   **A**dvertising
*   **A**bortion
*   **A**ssociation (Covering)
*   **A**ddiction
*   **A**lcohol
*   **D**ichotomy (Fee splitting)
*   **C**ertificates (False)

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
