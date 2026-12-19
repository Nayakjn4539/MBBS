---
status: pending
tags: []
subject: Community medicine
topic: Health Care Of The Community
up: 358
---

# Define primary health care. What are the principles

### **Primary Health Care (PHC)**

**<u>Definition</u>**
The Alma-Ata International Conference (1978) gave the universally accepted definition of Primary Health Care: 
*"Essential health care based on practical, scientifically sound, and socially acceptable methods and technology made universally accessible to individuals and families in the community through their full participation and at a cost that the community and the country can afford to maintain at every stage of their development in the spirit of self-reliance and self-determination."*

**<u>Principles of Primary Health Care</u>**
Primary Health Care is firmly based on four fundamental pillars:

**Mnemonic:** ***I***ce ***C***ream ***E***ating ***A***liens
*   **I** – **I**ntersectoral Coordination
*   **C** – **C**ommunity Participation
*   **E** – **E**quitable Distribution
*   **A** – **A**ppropriate Technology

1.  **Equitable Distribution**: Health services must be shared equally by all people irrespective of their ability to pay, ensuring that rich, poor, urban, and rural populations have equal access. It aims to redress social injustice by shifting the center of gravity of the healthcare system from cities to rural areas.
2.  **Community Participation**: Involvement of individuals, families, and communities in the promotion of their own health and welfare. The community is empowered to actively participate in planning, implementing, and maintaining health services (e.g., ASHA workers, Village Health Guides, trained local *dais*).
3.  **Intersectoral Coordination**: Health cannot be achieved by the health sector alone. It requires concerted efforts and coordination with other health-related sectors such as agriculture, animal husbandry, food, industry, education, housing, public works, and communication.
4.  **Appropriate Technology**: Technology that is scientifically sound, adaptable to local needs, acceptable to those who apply it, and maintainable by the people themselves in keeping with the principle of self-reliance. It encourages cheaper, scientifically valid procedures over costly equipment (e.g., using Oral Rehydration Solution instead of expensive IV fluids for mild dehydration).

> [!warning] Diagram Alert
> Flowchart showing the 4 pillars (Equitable Distribution, Community Participation, Intersectoral Coordination, Appropriate Technology) acting as foundational columns supporting the roof of "Primary Health Care" leading up to the ultimate goal of "Health For All"

***

### **Functions of the Medical Officer (MO) of a Primary Health Center**

The Medical Officer is the captain of the health team at the PHC. The success of a PHC largely depends on the leadership provided by the MO, who must act as a planner, promoter, director, supervisor, coordinator, as well as an evaluator. 

**1. Clinical Duties**
*   **Outpatient Care**: Devotes morning hours to attending to patients in the out-patient department (OPD) clinics.
*   **Inpatient & Emergency Care**: Organizes the indoor service (4-6 beds) and attends to emergency cases like accidents, dog bites, snake bites, and acute illnesses.
*   **Medicolegal**: Attends to and properly documents medicolegal cases.
*   **Referral Services**: Evaluates and refers complex cases beyond their competence to secondary or tertiary hospitals.

**2. Supervisory & Field Duties**
*   Devotes the afternoon hours to supervising field work and the activities of peripheral health workers.
*   Visits each sub-center regularly on fixed days and hours to provide guidance, supervision, and leadership to the health team (ANMs, MPWs).

**3. Implementation of National Health Programmes**
*   **Universal Immunization Programme (UIP)**: Plans and implements the UIP to ensure maximum coverage. Ensures proper storage of vaccines, maintenance of cold chain equipment, and adequate vaccine logistics.
*   **Maternal & Child Health / Family Welfare**: Organizes and conducts tubectomy and vasectomy camps. Ensures proper implementation of Integrated Management of Neonatal and Childhood Illness (IMNCI) guidelines.
*   **Disease Control**: Ensures that other National Health Programmes (like NTEP/RNTCP, NVBDCP, NLEP) are properly executed in their area.

**4. Administrative & Organizational Duties**
*   Organizes staff meetings at the PHC once a month to discuss field problems and review the progress of health activities.
*   Manages personnel, guides the preparation of staff tour programs, and handles all matters related to indents, receipts, and maintenance of supplies.
*   Coordinates with other health agencies, voluntary organizations, and local government departments (Panchayati Raj Institutions).

**5. Training & Health Education**
*   Organizes training programs for local health personnel such as ASHAs, Anganwadi workers, and *Dais*.
*   Visits schools in the PHC area at regular intervals to arrange medical check-ups and school immunization programs.

**Clinical Relevance:**
As a freshly graduated doctor often posted at a PHC, understanding these duties is critical. A PHC Medical Officer balances being an astute clinician handling acute emergencies in resource-limited settings with being a dynamic public health manager ensuring life-saving preventive services (like the cold chain for vaccines) reach the rural grassroots.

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
