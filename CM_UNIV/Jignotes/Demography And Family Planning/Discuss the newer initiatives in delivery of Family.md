---
status: Exam2
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 253
---

# Discuss the newer initiatives in delivery of Family

### Newer Initiatives in Delivery of Family Planning Services in India

The Government of India has shifted the paradigm of Family Planning from a "Target-Based Approach" to a "Target-Free, Community Needs Assessment Approach", expanding the "Cafeteria Approach" (giving clients a wide basket of choices). 

Here are the newer initiatives launched to improve the delivery and accessibility of Family Planning (FP) services:

**Mnemonic to remember the newer initiatives:**
> 💡 **<u>H</u>ealthy <u>E</u>lephants <u>N</u>ever <u>M</u>ake <u>P</u>eople <u>F</u>eel <u>I</u>ll**
> * **H** - **H**ome Delivery of Contraceptives (HDC)
> * **E** - **E**nsuring Spacing at Birth (ESB)
> * **N** - **N**ewer Contraceptives (Antara, Chhaya)
> * **M** - **M**ission Parivar Vikas (MPV)
> * **P** - **P**regnancy Testing Kits (PTKs - *Nishchay*)
> * **F** - **F**ixed Day Static (FDS) Services
> * **I** - **I**ndemnity Scheme (NFPIS)

---

#### 1. Home Delivery of Contraceptives (HDC)
This scheme utilizes the services of the **ASHA (Accredited Social Health Activist)** to deliver contraceptives directly to the doorsteps of beneficiaries.
*   *Nominal charges collected by ASHA for her efforts:*
    *   **₹ 1** for a pack of 3 Condoms (Nirodh).
    *   **₹ 1** for a cycle of Oral Contraceptive Pills (OCPs).
    *   **₹ 2** for a pack of one tablet of Emergency Contraceptive Pill (ECP).

#### 2. Ensuring Spacing at Birth (ESB)
This scheme utilizes ASHAs to actively counsel newly married couples to adopt spacing methods.

**Table: ASHA Incentives under ESB Scheme**

| Milestone Achieved by the Couple | ASHA Incentive |
| :--- | :--- |
| Delaying the birth of the 1st child by **2 years** after marriage | **₹ 500/-** |
| Ensuring a spacing of **3 years** between the 1st and 2nd child | **₹ 500/-** |
| Adopting a permanent limiting method after 2 children | **₹ 1000/-** |

#### 3. Expansion of Contraceptive Basket (Newer Contraceptives)
To increase the choices available under the National Family Planning Programme, several new methods have been introduced:
*   ***Antara* Programme:** Introduction of **Injectable DMPA** (Depot Medroxyprogesterone Acetate) given intramuscularly every 3 months.
*   ***Chhaya* Programme:** Introduction of **Centchroman** (Ormeloxifene), a non-steroidal, non-hormonal, once-a-week oral pill.
*   **Cu IUCD 375:** A new short-term Intrauterine Contraceptive Device with an effective lifespan of **5 years**.
*   **Post-Partum IUCD (PPIUCD):** Insertion of an IUCD immediately after delivery (within 48 hours) to ensure long-term reversible contraception before the mother is discharged from the hospital.

#### 4. Mission Parivar Vikas (MPV)
Launched specifically in **146 high-focus districts across 7 states** where the Total Fertility Rate (TFR) is > 3.
*   *Key Promotional Schemes under MPV:*
    *   **Nayi Pehl Kits:** A family planning kit given as a gift to newly married couples by the ASHA.
    *   **Saas Bahu Sammellan:** Community meetings to facilitate healthy dialogue between mothers-in-law and daughters-in-law regarding reproductive health and family planning.
    *   **Saarthi:** Special IEC (Information, Education, and Communication) awareness vehicles deployed in rural areas.
    *   **Condom Boxes:** Installed at public health facilities to ensure privacy and unhindered access.

#### 5. Pregnancy Testing Kits (PTKs) - *Nishchay*
*   Home-based rapid pregnancy testing kits branded as ***Nishchay*** have been made available at all sub-centres and distributed via ASHA workers. 
*   This empowers women for early detection of pregnancy, facilitating early ANC registration or timely safe abortion services if the pregnancy is unintended.

#### 6. Fixed Day Static Services (FDS) Approach
To increase access to sterilization (tubectomy and vasectomy), the government ensures that these procedures are performed on **fixed days** at specific health facilities by trained professionals.
*   **District Hospital:** Twice a week.
*   **Sub-district Hospital:** Weekly.
*   **CHC / Block PHC:** Fortnightly.
*   **24x7 PHC:** Monthly.

#### 7. National Family Planning Indemnity Scheme (NFPIS)
To build trust and provide financial security, this scheme provides insurance cover for acceptors of sterilization (and indemnity cover for the doctors performing the procedures). 
*   It provides monetary compensation in the rare event of death, medical complications, or sterilization failure.

---

**Clinical Relevance & Public Health Impact:**
Fulfilling the "unmet need" for family planning can avert thousands of maternal deaths and over a million infant deaths. By providing a wider cafeteria of choices (like *Antara* and *Chhaya*), taking services to the doorstep (HDC), and monetarily incentivizing spacing (ESB), healthcare providers ensure that couples can avoid unintended or mistimed pregnancies, ultimately leading to a stabilized population and improved maternal-child health metrics.

> [!warning] Diagram Alert
> Flowchart depicting the expanded basket of contraceptive choices available under the newer family planning initiatives, categorizing them into Spacing (Oral, Injectable, IUCD) and Limiting methods.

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
