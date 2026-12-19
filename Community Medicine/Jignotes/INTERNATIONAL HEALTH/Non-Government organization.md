---
status: pending
tags: []
subject: Community Medicine
topic: INTERNATIONAL HEALTH
up: 459
---

# Non-Government organization

### Non-Governmental Organizations (NGOs) / Voluntary Health Agencies

**Definition**
A Non-Governmental Organization (NGO) or Voluntary Health Agency is defined as an organization that is administered by an autonomous board which holds meetings, collects funds for its support chiefly from private sources, and expends money, whether with or without paid workers, in conducting a program directed primarily to furthering public health by providing health services, health education, or by advancing research or legislation for health.

**Key Characteristics**
*   **Non-political** and non-official.
*   **Autonomous** administration.
*   Relies mainly on **private funds** (donations, subscriptions) but may receive government grants-in-aid.
*   Selfless service and flexibility in operation.

---

### Functions of NGOs
The specific roles played by NGOs in the health sector are broadly classified into the following functions:

1.  **Supplementing Government Work:** They fill the gaps where government services may be inadequate due to financial or statutory restrictions (e.g., [[Indian Red Cross Society]] providing relief during disasters).
2.  **Pioneering:** They explore new ways and methods. They often initiate research or programs (e.g., Family Planning was initiated by NGOs before the government adopted it).
3.  **Education:** They conduct health education campaigns (e.g., regarding hygiene, nutrition, or stigma reduction) which government agencies alone cannot fully cope with.
4.  **Demonstration:** They set up experimental projects to show efficacy. Once successful, the government may adopt them (e.g., Rockefeller Foundation demonstrated bore-hole latrines for hookworm control).
5.  **Guarding the Work of Government:** They act as watchdogs, guiding and criticizing government work to ensure quality and accountability.
6.  **Advancing Health Legislation:** They mobilize public opinion to bring about laws regarding health matters.

**Mnemonic for Functions: PLEDGE-S**
*   **P** - **P**ioneering
*   **L** - Advancing **L**egislation
*   **E** - **E**ducation
*   **D** - **D**emonstration
*   **G** - **G**uarding Government Work
*   **E** - **S**upplementing Government Work

---

### Important International NGOs

| Name of Agency | Headquarters | Key Focus Areas / Contribution in India |
| :--- | :--- | :--- |
| **[[UNICEF and Other Agencies\|International Red Cross]]** | Geneva, Switzerland | Disaster relief, first aid, blood banks, welfare of armed forces, maternal & child welfare services. |
| **CARE** (Cooperative for Assistance and Relief Everywhere) | USA | Emergency aid, nutrition (mid-day meals), Integrated Child Development Services (ICDS) support. |
| **Rockefeller Foundation** | USA | Public health training, environmental sanitation. Established **All India Institute of Hygiene and Public Health**, Kolkata. |
| **Ford Foundation** | USA | Rural health services, family planning, water supply and sanitation, pilot projects in health services. |
| **Bill and Melinda Gates Foundation** | USA | Poverty reduction, access to health technology, vaccines (GAVI), HIV/AIDS prevention. |
| **Oxfam** | UK | Famine relief, poverty alleviation, humanitarian aid. |
| **International Planned Parenthood Federation** (IPPF) | London, UK | Promoting family planning, sexual and reproductive health. |

---

### Advantages and Disadvantages

**Advantages:**
*   **Flexibility:** Can adjust procedures quickly unlike rigid government protocols.
*   **Rapport:** Often have better connection and credibility with local populations.
*   **Innovation:** Can experiment with new strategies (e.g., innovative approaches in HIV prevention).

**Disadvantages/Demerits:**
*   **Dependence:** Often dependent on external funding or government grants.
*   **Overlap:** Activities may overlap with government work or other NGOs.
*   **Sustainability:** Projects may stop if funds dry up.
*   **Regional Imbalance:** May concentrate only in specific areas, ignoring others.

---

### Clinical and Programmatic Relevance in India

The Government of India actively involves NGOs in the implementation of National Health Programs:

*   **[[Ophthalmology/Jignotes/Community Ophthalmology/National Programme for Control of Blindness]] (NPCB):** NGOs (e.g., Lions Club, Rotary) conduct eye camps for cataract surgeries and eye banking.
*   **[[HIV  AIDS\|National AIDS Control Programme]] (NACP):** NGOs are crucial for **Targeted Interventions (TIs)** among high-risk groups (sex workers, IDUs) where government reach is limited due to social stigma.
*   **[[National Leprosy Eradication Programme]] (NLEP):** Under the **SET (Survey, Education, Treatment)** scheme, NGOs assist in case detection and rehabilitation.
*   **[[National Tuberculosis Elimination Program|Revised National Tuberculosis Control Programme]] (RNTCP/NTEP):** NGOs act as DOTS providers and assist in counseling to reduce default rates.
*   **[[Institutional deliveries can reduce maternal mortality to a great extent\|Janani Suraksha Yojana]] (JSY):** NGOs assist in identifying beneficiaries and facilitating institutional deliveries.

> [!warning] Diagram Alert
> Flowchart showing the relationship between Government Health System and NGOs, depicting "Funding/Guidelines" flowing from Govt to NGO, and "Data/Service Delivery" flowing from NGO to Govt.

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
