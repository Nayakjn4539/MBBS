---
status: pending
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 360
---

# Write a brief overview of the system of

### **The System of Panchayat Raj in India**

The **Panchayati Raj** is a three-tier structure of rural local self-government in India, serving as the crucial link between the village and the district. It is the practical embodiment of **democratic decentralization**, distributing administrative and financial powers directly to the grassroots level so communities can manage their own developmental affairs.

#### **Constitutional Backbone**
The **73rd Constitutional Amendment Act (1992)** was a watershed moment that conferred legal and constitutional status to Panchayati Raj Institutions (PRIs). Key features of this amendment include:
*   Mandatory devolution of adequate administrative and financial powers to PRIs.
*   Compulsory elections within 6 months in the event of institutional dissolution.
*   Mandatory reservation of seats for Scheduled Castes (SC), Scheduled Tribes (ST), and women to ensure active participation of marginalized sections in rural development.

> [!warning] Diagram Alert
> A vertical flowchart or pyramid depicting the 3-Tier structure of Panchayat Raj. Top tier: Zilla Parishad (District). Middle tier: Panchayat Samiti (Block). Bottom tier: Gram Panchayat (Village).

---

### **The Three-Tier Architecture**

| Tier | Administrative Level | Key Institution | Key Official / Executive Head | Population Covered |
| :--- | :--- | :--- | :--- | :--- |
| **Top** | District | Zilla Parishad | Elected President / District Collector (non-voting) | Entire District |
| **Middle** | Block | Panchayat Samiti | Block Development Officer (BDO) | 80,000 – 1,20,000 |
| **Base** | Village | Gram Panchayat | Sarpanch / Mukhiya | 1,000 – 10,000 |

#### **1. Village Level**
The foundational level of the Panchayat Raj operates within a village (or a group of small villages) and consists of three main bodies:
*   **Gram Sabha:** This is the general assembly comprising all adult residents of the village. It meets at least twice a year to discuss annual programs, consider taxation proposals, and elect the members of the Gram Panchayat.
*   **Gram Panchayat:** The executive organ of the Gram Sabha. It consists of 15 to 30 elected members who hold office for a period of 3 to 4 years. It is headed by an elected President (*Sarpanch* or *Mukhiya*) and assisted by a *Panchayat Secretary*. 
*   **Nyaya Panchayat:** Acts as a village court designed for the speedy dispensation of justice in civil and minor criminal offenses.

#### **2. Block Level**
The intermediate agency is the **Panchayat Samiti** (or Janpada Panchayat), which covers approximately 100 villages. 
*   **Composition:** It includes all the village *Sarpanchas* of the block, local MLAs and MPs residing in the area, and representatives for SC, ST, and women.
*   **Administration:** The **Block Development Officer (BDO)** acts as the ex-officio secretary.
*   **Function:** Its primary role is the execution of community development programs within the block and providing technical guidance/assistance to village panchayats.

#### **3. District Level**
The highest tier is the **Zilla Parishad** (or Zilla Panchayat).
*   **Composition:** Membership varies from 40 to 70 people and includes the heads of all Panchayat Samitis in the district, local MPs and MLAs, and representatives for SC, ST, and women. The District Collector usually sits as a non-voting member.
*   **Function:** It is primarily a supervisory and coordinating body that oversees the functioning of the lower tiers across the entire district.

---

### **Mnemonic to Remember the Tiers**
To easily recall the 3 tiers from the grassroots up to the district level, use this funny phrase:
**"<u>G</u>randmas <u>P</u>lay <u>Z</u>elda"**
*   **G** = **G**ram Panchayat (Village Level)
*   **P** = **P**anchayat Samiti (Block Level)
*   **Z** = **Z**illa Parishad (District Level)

---

### **Public Health & Clinical Relevance**
*   **Core Pillar of Primary Health Care:** Community participation is an absolute prerequisite for successful public health programs. PRIs are the ultimate vehicle for community empowerment and participation, actively deciding how health resources are utilized.
*   **Health Administration at Grassroots:** Gram Panchayats are legally responsible for vital community health indicators, including the maintenance of safe water supplies, environmental sanitation, disposal of waste, and maternal and child health (MCH) services.
*   **Monitoring Health Workers:** Frontline health workers, such as the Accredited Social Health Activist (ASHA) and Village Health Guides (VHG), are selected by the community and report directly to local Village Health Committees under the Gram Panchayat. This local oversight ensures accountability and reduces cultural and communication barriers in delivering medical care.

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
