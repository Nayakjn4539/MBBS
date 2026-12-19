---
status: pending
tags: []
subject: Community medicine - kpark
topic: Demography And Family Planning
up: 107
---
# Medical Termination of Pregnancy Act
The Medical Termination of Pregnancy Act was passed by the Indian Parliament in **1971** and came into force on **April 1, 1972**. It legalizes abortion in India under specific conditions to reduce maternal morbidity and mortality resulting from unsafe abortions.

Prior to this Act, abortion was a crime under the Indian Penal Code (Section 312), unless done to save the life of the mother.

### **Objectives of the Act**
1.  **Health Measure:** To protect the health and life of women from the hazards of illegal/unsafe abortions.
2.  **Humanitarian:** To offer relief in cases of sexual violence.
3.  **Eugenic:** To prevent the birth of children with serious physical or mental abnormalities.

### **Indications for MTP (Conditions for Termination)**
Pregnancy can be terminated legally only if one of the following conditions is met:
1.  **Therapeutic:** Continuation of pregnancy endangers the pregnant woman's life or causes grave injury to her **physical or mental health**.
2.  **Eugenic:** Substantial risk that the child, if born, would suffer from serious physical or mental abnormalities (e.g., [[Down Syndrome|Down's syndrome]], structural malformations).
3.  **Humanitarian:** Pregnancy caused by **rape**. (The anguish caused by such pregnancy is presumed to constitute grave injury to the mental health of the woman).
4.  **Social/Contraceptive Failure:** Pregnancy resulting from the **failure of any contraceptive device** or method used by a woman or her partner to limit the number of children.
    *   *Note:* Under the **MTP Amendment Act 2021**, this applies to *all* women (married or unmarried), whereas previously it applied largely to married women.
5.  **Environmental:** Where the actual or reasonably foreseeable environment (social/economic) could injure the mother's health.

> **Mnemonic for Indications: "REST"**
> *   **R** - Rape (Humanitarian)
> *   **E** - Eugenic (Fetal abnormalities)
> *   **S** - Social (Contraceptive failure)
> *   **T** - Therapeutic (Risk to mother's life/health)

---

### **Who Can Perform MTP? (Provider Qualifications)**
MTP can only be performed by a **Registered Medical Practitioner (RMP)** with specific experience/training:

*   **For pregnancy up to 12 weeks:** An RMP who has assisted in at least 25 MTP cases in an approved institution.
*   **For pregnancy 12–20 (or 24) weeks:**
    *   A postgraduate degree/diploma in Obstetrics and Gynecology (MD/MS/DGO).
    *   **OR** A doctor with 6 months of house surgeonship in Obs & Gyn.
    *   **OR** A doctor with at least 1 year of practice in Obs & Gyn.

---

### **Consent Requirements**
*   **Adult Woman (≥ 18 years):** Only the **written consent of the woman** is required.
    *   *Crucial Exam Point:* Consent of the **husband/partner is NOT required**.
*   **Minor (< 18 years) or Mentally Ill Person:** Written consent of the **guardian** is mandatory.

---

### **Gestational Limits and Approval (Key Updates)**
The MTP Amendment Act 2021 brought significant changes to the gestational limits.

| Feature | **MTP Act 1971 (Old)** | **MTP Amendment Act 2021 (New)** |
| :--- | :--- | :--- |
| **Up to 12 Weeks** | Advice of **1 RMP** | Advice of **1 RMP** |
| **12 to 20 Weeks** | Advice of **2 RMPs** | Advice of **1 RMP** |
| **20 to 24 Weeks** | **Not Allowed** | Advice of **2 RMPs**<br>*(Only for special categories of women)* |
| **Beyond 24 Weeks** | **Not Allowed** | Allowed only for **substantial fetal abnormalities** diagnosed by a **Medical Board** |
| **Contraceptive Failure** | Applied to "Married woman" | Applies to **"Any woman"** (marital status no longer a barrier) |
| **Breach of Confidentiality** | Fine up to ₹1,000 | Fine and/or Imprisonment up to **1 year** |

**Special Categories for 20-24 Weeks:**
Survivors of sexual assault/rape, minors, change of marital status during pregnancy (widowhood/divorce), women with physical disabilities, mentally ill women, fetal malformation incompatible with life, and pregnancy in humanitarian settings.

> [!warning] Diagram Alert
> Flowchart showing the timeline of pregnancy (0-24+ weeks) and the number of doctors required for approval at each stage based on the 2021 amendment.

---

### **Place of Termination**
MTP can only be performed at:
1.  A hospital established or maintained by the **Government**.
2.  A place approved for this purpose by the **Government/District Level Committee** (Private clinics/hospitals).
    *   Must have facilities for safe abortion, anesthesia, and emergency resuscitation (blood transfusion, etc.).

---

### **Documentation and Confidentiality**
*   **Admission Register:** A secret register is maintained. The patient is allotted a **serial number**. The name of the patient is **NOT** disclosed on the bed-head ticket or outdoor card (only the serial number is used).
*   **Custody:** The register is kept in the safe custody of the head of the institution. It is destroyed after **5 years**.
*   **Reporting:** Monthly reports are sent to the Chief Medical Officer (CMO) comprising statistical data (no names).

---

### **Methods of Termination**
*   **First Trimester (Up to 12 weeks):**
    *   Medical Abortion: [[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (200 mg) + [[Misoprostol]] (800 mcg). FDA approved up to 9 weeks (63 days).
    *   Surgical: Manual Vacuum Aspiration (MVA) or Suction Evacuation.
*   **Second Trimester:**
    *   Medical/Surgical methods involving prostaglandins, oxytocin, or D&E (Dilation and Evacuation).

---

### **Clinical Relevance**
*   **Ectopic Pregnancy:** MTP Act does **not** apply to [[ectopic pregnancy]]; it can be terminated by any RMP irrespective of the place/training requirements of the Act because it is a life-threatening emergency.
*   **Emergency:** In a bona fide emergency (immediate threat to the woman's life), **ONE RMP** can perform MTP at **ANY place** (even non-approved) irrespective of the gestation period.
*   **Complications:** While MTP is safe, complications like incomplete abortion, hemorrhage, sepsis, and uterine perforation can occur, especially in second-trimester procedures.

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
