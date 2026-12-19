---
status: pending
tags: []
subject: Forensic Medicine
topic: Pregnancy And Infant Deaths
up: 167
---

# MTP Act and PCPNDT Act

# MEDICAL TERMINATION OF PREGNANCY (MTP) ACT

The [[National Family Welfare Program|MTP Act]] was enacted in 1971 and implemented in April 1972 (except J&K) to legalize abortion under specific conditions, primarily to reduce maternal mortality from [[Criminal Abortion]]. It has been significantly amended in **2021**.

### 1. Indications for MTP
Pregnancy can be terminated only if the medical practitioner acts in good faith and the case falls under the following grounds.

**Mnemonic: THE S**ituation
*   **T - Therapeutic:** Continuation of pregnancy involves a risk to the life of the pregnant woman or grave injury to her physical or mental health.
*   **H - Humanitarian:** Pregnancy caused by **Rape**. (Anguish caused by such pregnancy is presumed to constitute grave injury to mental health).
*   **E - Eugenic:** Substantial risk that if the child were born, it would suffer from physical or mental abnormalities to be seriously handicapped.
*   **S - Social/Environmental:** Pregnancy resulting from **failure of any device or method** used by any woman or her partner to limit the number of children (Contraceptive failure). 
    *   *Note:* The 2021 Amendment replaced "married woman" with "any woman", covering unmarried women under failure of contraception.

### 2. Qualifications of the Doctor (Who can perform?)
According to the MTP Rules, a Registered Medical Practitioner (RMP) must have one of the following to perform MTP:
*   A postgraduate degree or diploma in Obstetrics and Gynecology.
*   Six months of house surgency in Obs & Gyn.
*   Experience of assisting 25 cases of MTP in a government-recognized institution.
*   One year or more of practice in Obs & Gyn at any hospital.

### 3. Gestational Limits and Approval Required (MTP Amendment Act 2021)

| Gestational Age | Opinion Required | Indications |
| :--- | :--- | :--- |
| **Up to 20 Weeks** | **1 RMP** | Failure of contraception, health risk, rape, eugenic causes. |
| **20 to 24 Weeks** | **2 RMPs** | Specific categories of women: Survivors of sexual assault/rape, minors, change of marital status during pregnancy (widowhood/divorce), women with physical disabilities, mentally ill women, fetal malformation, and emergency humanitarian settings. |
| **> 24 Weeks** | **Medical Board** | Substantial fetal abnormalities (diagnosed by Medical Board consisting of a Gynaecologist, Paediatrician, Radiologist/Sonologist). |

### 4. Consent
*   **Adult Woman (> 18 years):** Only the **written consent of the woman** is required.
    *   **Husband's consent is NOT required.** (This is a frequent MCQ/Viva question).
*   **Minor (< 18 years) or Mentally Ill:** Written consent of the **guardian** is mandatory.

### 5. Documentation and Secrecy
*   **Form I:** Consent form (kept in a sealed envelope).
*   **Form II:** Certification of opinion by the doctor(s).
*   **Form III:** Admission register details.
*   **Admission Register:** A "Secret Document". It is not open to inspection by any person except the DM/CMO/Judge. It is preserved for **5 years**.
*   **Confidentiality:** The name of the woman should not be disclosed to anyone except authorized persons. Violation is punishable.

### 6. Place of Termination
*   A hospital established or maintained by the Government.
*   A place approved for the purpose of this Act by the Government/District Level Committee.

---

# PRE-CONCEPTION AND PRE-NATAL DIAGNOSTIC TECHNIQUES (PCPNDT) ACT, 1994

**Objective:** To prohibit sex selection before or after conception and to regulate prenatal diagnostic techniques to prevent Female Foeticide.

### 1. Regulation of Prenatal Diagnostic Techniques
The Act does not ban ultrasound but regulates it. Prenatal diagnostic techniques (USG, Amniocentesis, Chorionic Villus Sampling) can be conducted **ONLY** for the detection of:
*   Chromosomal abnormalities.
*   Genetic metabolic diseases.
*   Haemoglobinopathies.
*   Sex-linked genetic diseases.
*   Congenital anomalies.

### 2. Indications for Scan (Clause 3)
A doctor can advise prenatal diagnosis *only* if the pregnant woman satisfies one of the following criteria:
1.  Age **> 35 years**.
2.  History of **two or more spontaneous abortions** or fetal loss.
3.  Exposure to potentially **teratogenic agents** (drugs, radiation, infection).
4.  Family history of **mental retardation** or physical deformities.

### 3. Prohibitions under the Act
*   **Ban on Sex Selection:** No person shall conduct any technique for the purpose of sex selection (Pre-conception or Post-conception).
*   **Ban on Communication:** No person (doctor/radiologist) shall communicate the sex of the fetus to the pregnant woman or her relatives by **words, signs, or any other manner**.
*   **Ban on Advertising:** No person shall advertise facilities for sex determination.

### 4. Documentation
*   **Form F:** Mandatory to fill for every pregnant woman undergoing a scan. It details the patient's history and indication for the scan.
*   **Form G:** Consent form.
*   **Record Maintenance:** All records (Forms, USG images, slides) must be preserved for **2 years**. If a legal case is pending, they must be kept until final disposal.

### 5. Offences and Penalties
Offences under this Act are **Cognizable, Non-bailable, and Non-compoundable**.

| Offence | Punishment | Professional Conduct (MCI/SMC) |
| :--- | :--- | :--- |
| **First Offence** | Imprisonment up to **3 years** AND Fine up to **₹ 10,000**. | Name removed from Medical Register for **5 years**. |
| **Subsequent Offence** | Imprisonment up to **5 years** AND Fine up to **₹ 50,000**. | **Permanent erasure** of name (Professional Death Sentence). |

### 6. Implementation Authorities
*   **CSB:** Central Supervisory Board (Policy making).
*   **AA:** Appropriate Authority (Implementation, granting registration, suspending clinics, search and seizure).
*   **AB:** Advisory Board (Technical advice to AA).

---

### Medicolegal Aspects & Comparison

| Feature | MTP Act | [[National Family Welfare Program\|PCPNDT Act]] |
| :--- | :--- | :--- |
| **Primary Goal** | Legalize abortion, reduce maternal mortality. | Prevent sex selection and female foeticide. |
| **Consent** | Patient (Guardian if minor/mentally ill). Spouse not needed. | Patient's written consent mandatory before procedure. |
| **Record Keeping** | Kept for **5 years**. | Kept for **2 years**. |
| **Violation** | Performing illegal abortion (Criminal Abortion) falls under IPC 312-316. | Violation leads to imprisonment, fine, and erasure of medical registration. |
| **Professional Misconduct** | Breach of secrecy is misconduct. | Revealing sex of fetus is misconduct. |

**Important Note for Exams:**
*   **"Decoy Operations":** Authorities often use decoys (pregnant women posing as patients asking for sex determination) to catch doctors violating the PCPNDT Act.
*   Under PCPNDT, the burden of proof lies on the **accused** (doctor) to prove innocence (that they did not determine the sex).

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
