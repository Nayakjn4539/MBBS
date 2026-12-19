---
status: Exam2
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 318
---

# Explain Risk approach in maternal healthcare

### **Concept of Risk Approach in Maternal Healthcare**

The **"Risk Approach"** is a pivotal managerial tool developed and promoted by the WHO for improved Maternal and Child Health (MCH) care. Its central philosophy is elegantly summarized as: 

_**"Something for all, but more for those in need — in proportion to the need"**_.

The primary objective is to detect pregnant women who are at a higher risk of experiencing a complicated pregnancy or delivery as early as possible. By doing so, healthcare providers can arrange skilled care or timely referrals for them, thereby optimizing the use of scarce resources and effectively minimizing maternal and perinatal mortality.

---

### **Identification of High-Risk Pregnancies**

During antenatal care (ANC) visits, identifying these high-risk cases is the fundamental goal. 

**💡 Mnemonic:** _**SMART PAGES**_ 
*(Think: "Pregnant women need **SMART PAGES** in their medical diaries to avoid risks!")*

*   **S** - **<u>S</u>**hort statured primi (Height ≤ 140 cm)
*   **M** - **<u>M</u>**alpresentations (e.g., breech, transverse lie)
*   **A** - **<u>A</u>**ntepartum hemorrhage (APH) / **<u>A</u>**bortions (3 or more consecutive spontaneous abortions)
*   **R** - **<u>R</u>**enal disease & other systemic diseases (CVS, Diabetes, Tuberculosis, Liver disease, HIV)
*   **T** - **<u>T</u>**wins (or hydramnios) / **<u>T</u>**oxaemia (Pre-eclampsia & Eclampsia)
*   **P** - **<u>P</u>**revious Caesarean or instrumental delivery / **<u>P</u>**rolonged pregnancy (>14 days post Expected Date of Delivery)
*   **A** - **<u>A</u>**naemia (Severe)
*   **G** - **<u>G</u>**randmultipara (Elderly women with > 5 parity)
*   **E** - **<u>E</u>**lderly primi (Age ≥ 30 years)
*   **S** - **<u>S</u>**tillbirth / IUD / Manual removal of placenta in previous obstetric history
*(Note: Women undergoing treatment for infertility are also classified as high-risk).*

---

### **Assessment of "Degrees" of Risk Factors**

The risk approach evaluates and prioritizes the "degrees" of each risk factor based on a specific scoring system that looks at four critical aspects:

| Parameter | Description of Assessment |
| :--- | :--- |
| **Magnitude** | The extent and severity of the risk factor in the community. |
| **Treatability** | The responsiveness of the condition to medical control and treatment. |
| **Cost Effect** | Evaluated in terms of alleviating human suffering relative to resource allocation. |
| **Community Attitude** | The degree of social concern and cultural perception regarding the risk. |

---

### **Triage and Referral Strategy (Action Plan)**

Once identified, high-risk mothers must be promptly referred to the appropriate tier of the healthcare delivery system. 

> [!warning] Diagram Alert
> Flowchart demonstrating the step-wise triage and referral pathway of a pregnant female from a Sub-Centre to a Primary Health Center (PHC), and subsequently to a First Referral Unit (FRU) or specialist hospital based on the identified risk categories

**1. Category 1: Referral to Health Center Doctor (Medical Officer)**
*   Severe anemia (Hb 50% or less)
*   Productive cough for >3 weeks / Active Tuberculosis
*   Excessive hunger, thirst, and increased frequency of urination (suspected gestational diabetes)
*   Previous convulsions outside of pregnancy

**2. Category 2: Referral to an Obstetrician**
*   Maternal age over 35 years
*   More than five previous births
*   Malpresentations (breech, transverse lie)
*   Current pre-eclampsia/eclampsia (hypertension or convulsions)
*   Twins or hydramnios
*   Most recent delivery was a stillbirth or recent neonatal death

**3. Category 3: Referral strictly for Hospital Delivery**
*   Primipara aged less than 16 years
*   Primipara with height less than 150 cm
*   Previous birth using forceps or vacuum extractor
*   History of Postpartum Hemorrhage (PPH) or manual removal of placenta during 3 or more previous births

---

### **Clinical Relevance & Current Controversies**

While the risk approach is a globally accepted public health strategy, its blanket application faces heavy practical limitations in developing nations:
*   **The Dilemma:** If classical risk factors like anemia, short stature, and bad obstetric history are strictly applied in India, **over 90% of pregnant women would fall into the "at-risk" category**. When almost everyone is high-risk, the approach fails to effectively focus targeted action.
*   **The Danger:** Maternal death audits reveal that nearly **50% of maternal deaths occur in women who had absolutely no identifiable risk factors** during their antenatal period. Heavy reliance on the risk approach can give frontline health workers a false sense of security, making them believe that "low-risk" women do not require vigilant monitoring.
*   **The Clinical Verdict:** The risk approach must never replace routine care. It is mandatory to provide **essential, high-quality antenatal care for ALL pregnant women**, emphasizing complication readiness and institutional delivery across the board.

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
