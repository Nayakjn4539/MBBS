---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 327
---

# Provisions under MTP Act 1971

### **The Medical Termination of Pregnancy (MTP) Act, 1971**

The Medical Termination of Pregnancy (MTP) Act, 1971, was enacted by the Indian Parliament as a healthcare measure to reduce maternal morbidity and mortality resulting from unsafe and illegal abortions. It came into force on April 1, 1972. 

The Act primarily lays down three crucial parameters:
1. The **conditions** under which a pregnancy can be terminated.
2. The **qualifications of the person(s)** who can perform such terminations.
3. The **approved places** where such terminations can be performed.

---

#### **1. Conditions for Termination of Pregnancy (Indications)**
Pregnancy can be legally terminated under specific grounds,,,:

*   **Medical/Therapeutic:** Where the continuation of pregnancy endangers the life of the pregnant woman or poses a grave injury to her physical or mental health. 
*   **Eugenic:** Where there is a substantial risk that the child, if born, would suffer from serious physical or mental abnormalities (e.g., exposure to teratogenic drugs, radiation, or infections like Rubella in the 1st trimester).
*   **Humanitarian:** Where the pregnancy is caused by rape or sexual assault.
*   **Social/Contraceptive Failure:** Where the pregnancy occurs due to the failure of any contraceptive device or method used by a married woman or her husband. The anguish caused by such an unwanted pregnancy is legally presumed to constitute a grave injury to the mental health of the mother.
*   **Environmental/Socio-economic:** Where the actual or reasonably foreseeable social or economic environment could injure the mother's health (e.g., mother having a heart disease with no domestic help, or severe financial constraints).

**Mnemonic to remember MTP Indications:** 
Just remember that women deserve **"MESH-C"** (a safety net) during unwanted pregnancies!
*   **M** – **M**edical / Therapeutic (Risk to mother's life)
*   **E** – **E**ugenic (Fetal anomalies)
*   **S** – **S**ocio-economic environment risk
*   **H** – **H**umanitarian (Rape)
*   **C** – **C**ontraceptive failure

---

#### **2. Gestational Limits and Medical Opinions Required**
The Act stipulates strict gestational time limits and the corresponding number of Registered Medical Practitioners (RMPs) required to authorize the procedure.

| Gestational Age | Number of RMPs Required for Approval |
| :--- | :--- |
| **Up to 12 weeks** | Opinion of **ONE** Registered Medical Practitioner is sufficient. |
| **12 to 20 weeks** | Opinions of **TWO** Registered Medical Practitioners are required. |
| **Emergency cases** | A single doctor can terminate the pregnancy at *any* gestational age to save the life of the mother. |

> [!warning] Diagram Alert
> Flowchart illustrating the decision-making pathway for MTP approval based on gestational age (0-12 weeks, 12-20 weeks, and Emergency cases), highlighting the number of required RMP signatures.

---

#### **3. Consent Rules**
The law provides strict directives on whose consent is required before performing the termination,:
*   **Woman ≥ 18 years of age:** *Only* the written consent of the pregnant woman is required. Spousal consent is strictly **not** required.
*   **Minor (< 18 years of age):** Written consent of her legal guardian is mandatory.
*   **Mentally ill/Lunatic:** Written consent of the legal guardian is mandatory, irrespective of the woman's age.

---

#### **4. Qualifications of the Provider**
An abortion can only be performed by a **Registered Medical Practitioner (RMP)** who has specific training and experience in Gynaecology and Obstetrics. The provider must meet *at least one* of the following criteria,:
*   Holds a postgraduate degree or diploma in Obstetrics and Gynaecology (MD/MS/DGO).
*   Has completed a **6-month housemanship** in Obstetrics and Gynaecology.
*   Has assisted an authorized RMP in performing at least **25 cases of MTP** in an approved institution.
*   Has at least **1 year of practice** in Obstetrics and Gynaecology for those registered after 1971, or 3 years for those registered before 1971.

---

#### **5. Approved Places for MTP**
To ensure hygiene and prevent septic complications, the Act strictly regulates where MTPs can be performed,,:
*   Any hospital established or maintained by the Government.
*   Any private clinic or non-government institution strictly **approved and licensed** for the purpose of the Act by the Government (approval powers are decentralized to the Chief Medical Officer / CMO of the district).

---

#### **Clinical Relevance**
The MTP Act plays a pivotal role in **reducing Maternal Mortality Ratios (MMR)** and maternal morbidity globally linked to unsafe, clandestine, and septic abortions. Beyond saving lives, presenting for an MTP offers healthcare providers a crucial window to provide post-abortion counseling and properly motivate the woman to adopt a reliable form of contraception, thereby breaking the cycle of unregulated fertility. Abortion services under the act must be provided in **strict confidence**, treating the procedure as a highly personal statutory right.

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
