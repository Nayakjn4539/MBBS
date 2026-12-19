---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 333
---

# Medical Termination of Pregnancy Act 1971

# Medical Termination of Pregnancy (MTP) Act, 1971

The Medical Termination of Pregnancy (MTP) Act was passed by the Indian Parliament in 1971 and came into force on April 1, 1972. It is a vital health care measure aimed at reducing maternal morbidity and mortality resulting from unsafe and illegal abortions. 

The Act systematically lays down guidelines regarding three major aspects of abortion:
1. The **conditions** under which a pregnancy can be terminated.
2. The **person(s)** who can perform such terminations.
3. The **place** where such terminations can be performed.

---

### 1. Conditions (Indications) for Termination of Pregnancy
The Act identifies five specific conditions under which a pregnancy can be legally terminated:

*   **Therapeutic:** When the continuation of pregnancy endangers the life of the mother or may cause grave injury to her physical or mental health.
*   **Eugenic:** When there is a substantial risk that the child will be born with serious physical or mental abnormalities (e.g., maternal exposure to teratogenic drugs, radiation, or infections like Rubella in the first trimester).
*   **Humanitarian:** When the pregnancy is caused by rape.
*   **Social/Economic:** When the actual or reasonably foreseeable socio-economic environment could lead to a risk of injury to the mother's health.
*   **Failure of Contraceptive:** When an unwanted pregnancy results from the failure of any contraceptive device or method (specifically in married women), as it is presumed to constitute a grave mental injury to the mother. *Note: This is a unique feature of Indian law that virtually allows abortion on request.*

> **💡 Mnemonic to remember Indications:** 
> **T**he **E**lephant **H**ates **S**tupid **F**rogs
> *   **T**herapeutic
> *   **E**ugenic
> *   **H**umanitarian
> *   **S**ocial
> *   **F**ailure of Contraception

---

### 2. Gestational Limits and Approval Requirements
The original MTP Act of 1971 has been recently updated via the **MTP (Amendment) Act, 2021** to expand the scope of safe abortion services. 

| Period of Gestation (POG) | MTP Act 1971 Guidelines | MTP Amendment Act 2021 Guidelines |
| :--- | :--- | :--- |
| **Up to 12 Weeks** | Opinion of **One** Registered Medical Practitioner (RMP) required. | Opinion of **One** RMP required (now extended up to 20 weeks). |
| **12 to 20 Weeks** | Opinion of **Two** RMPs required. | Opinion of **One** RMP is sufficient. |
| **20 to 24 Weeks** | Not allowed (Except to save the mother's life). | Opinion of **Two** RMPs required. Allowed *only* for special categories of women (rape/incest victims, differently-abled, minors, etc.). |
| **Beyond 24 Weeks** | Not allowed. | Allowed *only* for significant foetal abnormalities, subject to approval by a **State-level Medical Board**. |

> [!warning] Diagram Alert
> A flowchart depicting the gestational age limits (<20 weeks, 20-24 weeks, >24 weeks) branching into the number of doctors required and the specific conditions allowed under the MTP Amendment Act 2021

---

### 3. Qualifications of the Provider
Abortions can only be performed by a Registered Medical Practitioner (RMP) with specialized experience or training in Obstetrics and Gynaecology. A doctor qualifies if they meet *any* of the following criteria:
*   Has completed **6 months of housemanship** in Obstetrics and Gynaecology.
*   Holds a **Postgraduate qualification** (MD/MS/DGO) in Obstetrics and Gynaecology.
*   Has **1 to 3 years of clinical practice** in Obstetrics and Gynaecology (depending on when they were registered).
*   Has independently **assisted an RMP in performing 25 cases** of MTP in an approved institution.

---

### 4. Place of Termination
The procedure must strictly be carried out at:
*   A hospital established or maintained by the Government.
*   A non-government private institution/place specifically approved and licensed for this purpose by the Government (usually certified by the Chief Medical Officer of the district).

---

### 5. Consent and Confidentiality
*   **Adult Women (≥ 18 years):** Only the written consent of the woman herself is required.
*   **Minors (< 18 years) or Mentally Ill (Lunatic) Women:** Written consent of the legal guardian is strictly necessary. (Spousal consent is *not* legally required).
*   **Confidentiality:** Under the 2021 Amendment, the name and other particulars of a woman whose pregnancy has been terminated shall be strictly kept confidential and not revealed to anyone except a person authorized by law. 

---

**🩺 Clinical Relevance:**
Induced abortions performed by untrained quacks in unhygienic settings constitute a major cause of maternal mortality and morbidity (e.g., hemorrhage, sepsis, uterine perforation, and infertility). The MTP Act serves as a vital public health shield by decentralizing safe abortion services, integrating them into the Reproductive and Child Health (RCH) program, and shifting the burden of care from the dangerous unorganized sector to safe, medicalized institutional deliveries and terminations.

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
