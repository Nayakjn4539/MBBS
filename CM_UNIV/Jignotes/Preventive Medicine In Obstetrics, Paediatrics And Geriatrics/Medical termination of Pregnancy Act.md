---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 320
---

# Medical termination of Pregnancy Act

# Medical Termination of Pregnancy (MTP) Act

The Medical Termination of Pregnancy (MTP) Act was passed by the Indian Parliament in 1971 and came into force on April 1, 1972. It is a vital reproductive health care measure aimed at reducing maternal morbidity and mortality resulting from unsafe and illegal abortions. 

### Indications for Termination of Pregnancy
The Act lays down specific conditions under which a pregnancy can be legally terminated. 

**Mnemonic to remember indications:** **T.H.E. S.E.** (Think: ***T**o **H**ave **E**very **S**afe **E**xtraction*)
1. **<u>T</u>herapeutic (Medical):** Where continuation of the pregnancy endangers the mother's life or causes grave injury to her physical or mental health.
2. **<u>H</u>umanitarian:** Where the pregnancy is a result of rape or sexual assault.
3. **<u>E</u>ugenic:** Where there is a substantial risk that the child would be born with serious physical or mental abnormalities (e.g., exposure to teratogenic drugs, radiation, or maternal rubella in the first trimester).
4. **<u>S</u>ocial:** Where pregnancy results from the failure of a contraceptive device or method in a married woman, presuming it causes grave mental injury. *(Note: Recent Supreme Court rulings have extended this right to unmarried women as well).*
5. **<u>E</u>nvironmental / Socio-economic:** Where the actual or reasonably foreseeable social or economic environment could lead to a risk of injury to the mother's health.

---

### Gestational Age Limits & Required Approvals
The MTP Act was significantly amended by the **MTP (Amendment) Act, 2021** to expand access to safe abortion services.

| Gestational Age | RMP Approvals Required | Applicable Patient Categories |
| :--- | :--- | :--- |
| **Up to 20 weeks** | **1** Registered Medical Practitioner (RMP) | All eligible women. |
| **20 to 24 weeks** | **2** Registered Medical Practitioners | Special categories (e.g., survivors of rape/incest, differently-abled women, minors). |
| **Beyond 24 weeks** | State-level **Medical Board** | Permissible *only* in cases of significant fetal abnormalities. |

*Note: In an absolute emergency, a pregnancy can be terminated by a **single doctor even after 20 weeks** without consulting a second doctor, provided it is done in good faith to save the mother's life.*

---

### Rules for Consent & Confidentiality
* **Adult Women ($\ge$ 18 years):** Only the written consent of the woman herself is required.
* **Minors (< 18 years) or Mentally Ill (Lunatic):** Written consent of the legal guardian is mandatory.
* **Confidentiality:** The name and other particulars of a woman whose pregnancy has been terminated shall *not* be revealed to anyone except a person authorized by law.

---

### Qualifications of the Provider
An abortion under the MTP Act can only be performed by a Registered Medical Practitioner (RMP) who specializes or has adequate experience in Obstetrics and Gynaecology (OBG). 
To qualify, the RMP must have **at least one** of the following:
* A postgraduate degree or diploma in OBG.
* Completed 6 months of housemanship in OBG.
* Assisted an RMP in the performance of at least **25 cases** of MTP in an approved institution.
* At least 1 year of active practice in OBG (for doctors registered after the commencement of the Act).

---

### Approved Facilities for MTP
No termination of pregnancy shall be made at any place other than:
* A hospital established or maintained by the Government.
* A non-government private institution or clinic that has obtained a specific license/approval from the Government or the Chief Medical Officer (CMO) of the district for this exact purpose.

> [!warning] Diagram Alert
> Flowchart depicting the gestational age limits, required RMP approvals, and criteria for MTP as per the 2021 Amendment Act

---

### Clinical Relevance in Preventive Medicine
* **Maternal Mortality Reduction:** Around 8.9% of maternal deaths in India are attributed to unsafe, clandestine abortions performed by quacks in unhygienic conditions. The MTP Act brings abortion into the legal and medical framework, drastically reducing maternal morbidity (like uterine perforation, sepsis, and infertility) and mortality.
* **Family Planning Integration:** Post-abortion periods offer a critical window for targeted contraceptive counseling. Integrating MTP services with the Family Welfare Programme ensures that patients leave with an effective contraceptive method, preventing future unwanted pregnancies.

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
