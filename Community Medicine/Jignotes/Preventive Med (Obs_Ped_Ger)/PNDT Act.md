---
status: pending
tags: []
subject: Community Medicine
topic: PREVENTIVE MEDICINE IN OBSTETRICS, PAEDIATRICS AND GERIATRICS
up: 269
---

# PREVENTIVE MEDICINE IN OBSTETRICS, PAEDIATRICS AND GERIATRICS > PNDT Act

### THE PRE-CONCEPTION AND PRE-NATAL DIAGNOSTIC TECHNIQUES (PROHIBITION OF SEX SELECTION) ACT, 1994 (PC-PNDT ACT)

The **PC-PNDT Act** was enacted by the Parliament of India to check the menace of female feticide and arrest the declining sex ratio in the country.

**Key Timeline:**
*   **Enacted:** 1994.
*   **Operation:** 1st January 1996.
*   **Amended:** 2003 (Effective from 14th Feb 2003) to include pre-conception sex selection.

#### 1. Objectives of the Act
*   To prohibit the use of prenatal diagnostic techniques for determination of the sex of the fetus.
*   To prohibit the technique of sex selection before or after conception.
*   To regulate the use of prenatal diagnostic techniques only for specific scientific/medical purposes.
*   To prevent the misuse of such techniques for sex-selective abortions.

#### 2. Scope and Prohibition
The Act imposes a blanket ban on:
*   **Determination** of the sex of the fetus.
*   **Disclosure** of the sex of the fetus to the pregnant woman or her relatives by words, signs, or any other method.
*   **Advertisements** relating to prenatal determination of sex (in any form).

#### 3. Regulated Entities and Persons
The Act regulates the following:
*   **Establishments:**
    *   Genetic Counselling Centre: Institute providing genetic counseling.
    *   Genetic Clinic: Clinic/Hospital/Nursing home conducting procedures (e.g., Ultrasound).
    *   Genetic Laboratory: Place where testing of samples is done.
*   **Professionals:**
    *   Gynecologists, Pediatricians, Medical Geneticists, and Radiologists/Sonologists.

#### 4. Indications for Prenatal Diagnosis
Prenatal diagnostic techniques (like [[Amniotic Fluid|Amniocentesis]], Ultrasonography, Chorionic Villi Biopsy) are **permitted ONLY** for the detection of the following abnormalities:

**Mnemonic: CHAMS**
*   **C**hromosomal abnormalities (e.g., Down's syndrome).
*   **H**emoglobinopathies (e.g., Thalassemia).
*   **A**nomalies (Gross congenital malformations).
*   **M**etabolic disorders (Genetic).
*   **S**ex-linked genetic diseases.

**Conditions for conducting tests:**
*   Age of pregnant woman is above 35 years.
*   History of two or more spontaneous abortions or fetal loss.
*   History of exposure to potentially teratogenic drugs, radiation, or infection.
*   Family history of mental retardation or physical deformities.

#### 5. Documentation and Rules (The "Form F")
*   **Registration:** Every clinic using ultrasound/diagnostic techniques must be registered with the *Appropriate Authority*. The registration certificate must be displayed prominently.
*   **Form F:** It is mandatory to fill Form F for every pregnant woman undergoing an ultrasound/diagnostic procedure. It contains patient details and the *medical indication* for the scan.
*   **Records:** All records must be maintained and preserved for a period of **2 years**.
*   **Consent:** Written informed consent of the pregnant woman is mandatory.

#### 6. Implementing Machinery
To ensure effective implementation, a hierarchy of authorities is established:
*   **Central Level:** Central Supervisory Board (Policy making and monitoring).
*   **State Level:** State Supervisory Board and State Appropriate Authority.
*   **District Level:** District Appropriate Authority (Civil Surgeon/CMO) and Advisory Committee.

**Functions of Appropriate Authority:**
*   Grant, suspend, or cancel registration of clinics.
*   Enforce standards.
*   Investigate complaints and take legal action.
*   **Search and Seize:** Power to raid clinics and seize equipment (e.g., ultrasound machines) if violations are found.

#### 7. Offences and Penalties
The Act is a cognizable, non-bailable, and non-compoundable offense.

*   **For Medical Practitioners/Owners:**
    *   Imprisonment up to **3 years** and fine up to ₹10,000 (First offense).
    *   Imprisonment up to **5 years** and fine up to ₹50,000 (Subsequent offense).
    *   **Professional Conduct:** The name of the registered medical practitioner is reported to the State Medical Council for:
        *   Removal of name for **5 years** (First offense).
        *   **Permanent removal** (Subsequent offense).
*   **For Husband/Relatives seeking sex selection:**
    *   Imprisonment up to 3 years and fine.
*   **For Advertisements:** Imprisonment up to 3 years and fine.

> [!warning] Diagram Alert
> Flowchart showing the hierarchy of authorities: Central Supervisory Board -> State Appropriate Authority -> District Appropriate Authority -> Advisory Committee

---
**Clinical Relevance:**
Strict adherence to the PNDT Act is crucial in clinical practice. A doctor must ensure that no verbal or non-verbal cues regarding the sex of the fetus are communicated during an antenatal ultrasound. Incomplete filling of **Form F** is one of the most common reasons for clinics being sealed by the authorities.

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
